#!/usr/bin/env python3
"""
LakeCTF - ebukodus
Automated solver: decrypts vm_data using the custom MT19937 + 64-byte CBC-like
block cipher in chall, extracts the 9x9x9 Sudoku Cube clues via xorshift16,
solves all 486 AllDifferent(9) groups, and optionally submits remotely (--remote).
"""

import os
import socket
import struct
import subprocess
import sys
import tempfile


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


class CustomMT:
    """MT19937 variant used by chall with customized multiplier, twist, and tempering."""

    def __init__(self, seed: int):
        self.mt = [0] * 624
        self.mt[0] = seed & 0xFFFFFFFF
        for i in range(1, 624):
            x = self.mt[i - 1] ^ (self.mt[i - 1] >> 30)
            self.mt[i] = ((x * 0x798E3A35) + i) & 0xFFFFFFFF
        self.idx = 624

    def rand(self) -> int:
        if self.idx == 624:
            for k in range(624):
                y = (self.mt[k] & 0x80000000) | (self.mt[(k + 1) % 624] & 0x7FFFFFFF)
                self.mt[k] = self.mt[(k + 397) % 624] ^ (y >> 1)
                if y & 1:
                    self.mt[k] ^= 0xA428C44A
            self.idx = 0
        y = self.mt[self.idx]
        self.idx += 1
        y ^= y >> 11
        y ^= (y << 7) & 0x91C03700
        y ^= (y << 15) & 0x57D60000
        y ^= y >> 18
        return y & 0xFFFFFFFF


def decrypt_vm_data(ct: bytes) -> tuple[bytes, bytes]:
    """Decrypt vm_data into (vm_code, vm_rodata)."""
    assert len(ct) % 64 == 0
    rng1 = CustomMT(0x2CF50A29)
    state_bytes = bytearray(b"".join(struct.pack("<I", rng1.rand()) for _ in range(16)))
    dec = bytearray(len(ct))

    for blk in range(0, len(ct), 64):
        rng2 = CustomMT(rng1.rand())
        key_bytes = b"".join(struct.pack("<I", rng2.rand()) for _ in range(16))

        perm = list(range(64))
        for i in range(63, 0, -1):
            j = rng2.rand() % (i + 1)
            perm[i], perm[j] = perm[j], perm[i]

        ct_blk = ct[blk : blk + 64]
        s_idx = 3
        for d in range(64):
            c = key_bytes[d]
            p = ct_blk[perm[d]]
            k = key_bytes[s_idx & 0x3F]
            s_idx += 7
            al = p ^ k
            rot = (c >> 3) & 7
            if rot:
                al = ((al >> rot) | (al << (8 - rot))) & 0xFF
            al = (al - c) & 0xFF
            al ^= state_bytes[d]
            dec[blk + d] = al
        state_bytes = bytearray(ct_blk)

    code_len, data_len = struct.unpack("<HH", dec[:4])
    assert code_len <= 0x1000 and data_len <= 0x800
    vm_code = bytes(dec[4 : 4 + code_len])
    vm_rodata = bytes(dec[4 + code_len : 4 + code_len + data_len])
    return vm_code, vm_rodata


def extract_cube_clues(vm_rodata: bytes) -> list[int]:
    """Unmask the 729 initial 9x9x9 Sudoku Cube cells from vm_rodata."""
    r8 = struct.unpack("<H", vm_rodata[13:15])[0]
    grid = []
    for i in range(729):
        r8 ^= (r8 << 7) & 0xFFFF
        r8 ^= (r8 >> 9) & 0xFFFF
        r8 ^= (r8 << 8) & 0xFFFF
        grid.append(vm_rodata[15 + i] ^ (r8 & 0xFF))
    return grid


def build_groups() -> tuple[list[list[int]], list[set[int]]]:
    """Build the 486 AllDifferent(9) groups checked by the VM bytecode."""
    groups = []
    r11, r12, r13 = 81, 9, 1
    for _ in range(3):
        for k in range(9):
            base = k * r11
            for y in range(9):
                groups.append([base + y * r12 + x * r13 for x in range(9)])
            for by in range(3):
                for bx in range(3):
                    groups.append([
                        base + (by * 3 + dy) * r12 + (bx * 3 + dx) * r13
                        for dy in range(3)
                        for dx in range(3)
                    ])
        r11, r12, r13 = r12, r13, r11

    peers = [set() for _ in range(729)]
    for g in groups:
        for c in g:
            peers[c].update(g)
    for c in range(729):
        peers[c].remove(c)
    return groups, peers


ALL_MASK = 0x3FE


def solve_cube(grid: list[int]) -> list[int]:
    """Solve the 9x9x9 Sudoku Cube using naked/hidden singles + MRV backtracking."""
    groups, peers = build_groups()

    def search(cands):
        cands = list(cands)
        changed = True
        while changed:
            changed = False
            for c in range(729):
                m = cands[c]
                if m == 0:
                    return None
                if m & (m - 1) == 0:
                    for p in peers[c]:
                        if cands[p] & m:
                            cands[p] &= ~m
                            if cands[p] == 0:
                                return None
                            changed = True
            for g in groups:
                seen_once = 0
                seen_twice = 0
                for c in g:
                    m = cands[c]
                    seen_twice |= seen_once & m
                    seen_once |= m
                if seen_once != ALL_MASK:
                    return None
                unique = seen_once & ~seen_twice
                if unique:
                    for c in g:
                        u = cands[c] & unique
                        if u:
                            if u & (u - 1):
                                return None
                            if cands[c] != u:
                                cands[c] = u
                                changed = True

        best_c, best_cnt = -1, 10
        for c in range(729):
            cnt = cands[c].bit_count()
            if 1 < cnt < best_cnt:
                best_cnt = cnt
                best_c = c
        if best_c == -1:
            return cands

        m = cands[best_c]
        for d in range(1, 10):
            bit = 1 << d
            if m & bit:
                nxt = list(cands)
                nxt[best_c] = bit
                res = search(nxt)
                if res is not None:
                    return res
        return None

    init_cands = [1 << v if v else ALL_MASK for v in grid]
    solved = search(init_cands)
    assert solved is not None, "Puzzle has no solution"
    sol = [m.bit_length() - 1 for m in solved]
    for g in groups:
        mask = 0
        for c in g:
            mask |= 1 << sol[c]
        assert mask == ALL_MASK
    return sol


def verify_local(chall_path: str, vm_data_path: str, ans: bytes):
    """Verify the 328-digit answer against ./chall in an isolated temp dir."""
    with tempfile.TemporaryDirectory() as tmp:
        os.symlink(os.path.abspath(chall_path), os.path.join(tmp, "chall"))
        os.symlink(os.path.abspath(vm_data_path), os.path.join(tmp, "vm_data"))
        with open(os.path.join(tmp, "flag"), "w", encoding="utf-8") as f:
            f.write("flag{local_verification_ok}\n")
        proc = subprocess.run([os.path.join(tmp, "chall")], cwd=tmp, input=ans, capture_output=True)
        out = proc.stdout.decode("utf-8", errors="replace").strip()
        assert out == "Flag: flag{local_verification_ok}", f"Local verification failed: {out!r}"
        print(f"[+] Local ./chall verification (rc={proc.returncode}): {out}")


def submit_remote(ans: bytes, host: str = "challs.lakechalls.ch", port: int = 5001):
    with socket.create_connection((host, port), timeout=15) as s:
        s.sendall(ans)
        chunks = []
        while True:
            d = s.recv(4096)
            if not d:
                break
            chunks.append(d)
    print(f"[+] Remote ({host}:{port}): {b''.join(chunks).decode('utf-8', errors='replace').strip()}")


def main():
    vm_data_path = os.path.join(SCRIPT_DIR, "vm_data")
    chall_path = os.path.join(SCRIPT_DIR, "chall")
    vm_code, vm_rodata = decrypt_vm_data(open(vm_data_path, "rb").read())
    print(f"[+] Decrypted vm_data: code_len={len(vm_code)}, data_len={len(vm_rodata)}")
    print(f"[+] rodata header string: {vm_rodata[:13]!r}")

    grid = extract_cube_clues(vm_rodata)
    sol = solve_cube(grid)
    digits = "".join(str(sol[i]) for i in range(729) if grid[i] == 0)
    print(f"[+] Solved 9x9x9 Sudoku Cube ({len(digits)} empty cells filled):")
    print(f"    {digits}")

    ans_bytes = (digits + "\n").encode("ascii")
    if os.path.isfile(chall_path):
        verify_local(chall_path, vm_data_path, ans_bytes)
    if "--remote" in sys.argv:
        submit_remote(ans_bytes)


if __name__ == "__main__":
    main()
