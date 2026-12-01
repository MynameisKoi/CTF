#!/usr/bin/env python3
"""
LakeCTF - polygl0tVM
Automated solver: extracts prog.bin from chall.jar, inverts the 4-round SPN
cipher (XOR round key -> 256B S-box -> prefix XOR -> 32B scatter perm),
and optionally verifies the recovered flag against `java -jar chall.jar`.
"""

import os
import subprocess
import sys
import zipfile


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def load_prog_bin(jar_path: str) -> bytes:
    """Read embedded VM program prog.bin directly from chall.jar."""
    with zipfile.ZipFile(jar_path, "r") as zf:
        return zf.read("prog.bin")


def invert_cipher(mem: bytes) -> bytes:
    """Invert the 4-round + final key-whitening cipher implemented in prog.bin."""
    key = mem[0x1D5:0x1DE]       # b"epfl>ethz" (9 bytes)
    target = list(mem[0x1FE:0x21E])  # 32 target ciphertext bytes
    perm = list(mem[0x21E:0x23E])    # 32-byte scatter permutation
    sbox = list(mem[0x23E:0x33E])    # 256-byte substitution box

    assert len(set(perm)) == 32, "Expected 32-byte bijection for perm"
    assert len(set(sbox)) == 256, "Expected 256-byte bijection for sbox"

    inv_sbox = [0] * 256
    for i, val in enumerate(sbox):
        inv_sbox[val] = i

    def add_round_key(buf, round_idx):
        out = buf[:]
        kidx = round_idx % len(key)
        for i in range(32):
            out[i] ^= (key[kidx] + round_idx) & 0xFF
            kidx = (kidx + 1) % len(key)
        return out

    def inv_prefix_xor(buf):
        out = buf[:]
        for i in range(30, -1, -1):
            out[i + 1] ^= out[i]
        return out

    def inv_perm(buf):
        # Forward f8 executes b[perm[i]] = a[i]
        return [buf[perm[i]] for i in range(32)]

    buf = add_round_key(target, 4)
    for round_idx in range(3, -1, -1):
        buf = inv_perm(buf)
        buf = inv_prefix_xor(buf)
        buf = [inv_sbox[b] for b in buf]
        buf = add_round_key(buf, round_idx)

    return bytes(buf)


def main():
    jar_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SCRIPT_DIR, "chall.jar")
    mem = load_prog_bin(jar_path)
    flag_bytes = invert_cipher(mem)
    flag = flag_bytes.decode("ascii")
    print(f"[+] Loaded prog.bin ({len(mem)} bytes) from {os.path.basename(jar_path)}")
    print(f"[+] Recovered flag ({len(flag_bytes)} bytes): {flag}")

    proc = subprocess.run(
        ["java", "-jar", jar_path],
        input=flag_bytes,
        capture_output=True,
        cwd=os.path.dirname(jar_path) or ".",
    )
    stdout = proc.stdout.decode("utf-8", errors="replace").strip()
    print(f"[+] java -jar verification (rc={proc.returncode}): {stdout}")
    assert proc.returncode == 0, f"Unexpected exit code: {proc.returncode}"


if __name__ == "__main__":
    main()
