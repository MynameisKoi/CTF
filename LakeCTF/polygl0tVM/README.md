# LakeCTF — `polygl0tVM` Write-Up

## Overview
- **CTF**: LakeCTF
- **Challenge**: `polygl0tVM`
- **Category**: Reverse Engineering
- **Artifacts in Repo**:
  - [`chall.jar`](./chall.jar) (`11,576` bytes — Java archive bundling JVM classes, native JNI library `polygl0tVM.so`, and VM program `prog.bin`)
  - [`solve.py`](./solve.py) (Standalone Python solver that extracts `prog.bin` from `chall.jar`, inverts the 4-round cipher, and verifies the flag against `java -jar chall.jar`)
- **Flag**: `EPFL{polygl0ts_vm_h4h4_g37_i7??}`

---

## 1. Archive Triage & Polyglot VM Architecture

Listing the contents of `chall.jar` reveals a three-layer architecture combining **Java**, **x86-64 C/JNI**, and **embedded CPython bytecode**:

```bash
unzip -l chall.jar
```

```text
  Length      Date    Time    Name
---------  ---------- -----   ----
        0  2026-11-14 20:11   META-INF/
       91  2026-11-14 20:11   META-INF/MANIFEST.MF
     1580  2026-11-14 20:11   polygl0tVM$1.class
      356  2026-11-14 20:11   polygl0tVM$VM$instr.class
     3272  2026-11-14 20:11   polygl0tVM$VM.class
     1930  2026-11-14 20:11   polygl0tVM$opcode.class
     3103  2026-11-14 20:11   polygl0tVM.class
    14712  2026-11-14 20:11   polygl0tVM.so
      830  2026-11-14 20:11   prog.bin
```

1. **Java Layer (`polygl0tVM`, `polygl0tVM$VM`, `polygl0tVM$opcode`)**:
   - `polygl0tVM.loadVM` reads `/prog.bin` (`830` bytes) into a `1024`-byte VM memory buffer (`polygl0tVM$VM.mem`), alongside `8` integer registers (`regs[0..7]`) and a `64`-entry call stack (`stack`).
   - `polygl0tVM$VM` executes a `25`-opcode instruction set (`0x00`–`0x18`), delegating arithmetic, bit rotations, memory accesses, and slice/array transformations to JNI native methods `f0`–`f12`.

2. **Native C / x86-64 JNI Layer (`polygl0tVM.so`)**:
   - `JNI_OnLoad` (`0x1b45`) registers `f0` through `f12` via `RegisterNatives`:
     - `f0`–`f5` `(II)I`: integer addition, subtraction, multiplication, XOR, and 32-bit left/right rotations.
     - `f6` `([BI)I` & `f7` `([BII)V`: single-byte load and store on `mem`.
     - `f8`–`f12` `([B[I)[B`: initialize CPython (`Py_InitializeEx`), unmarshal embedded Python 3.13 code objects via `PyMarshal_ReadObjectFromString`, bind arrays `a`, `b`, `c`, and evaluate them with `PyEval_EvalCode`.

3. **Embedded Python 3.13 Bytecode Layer (`f8`–`f12` inside `polygl0tVM.so`)**:
   - Disassembling the marshaled Python 3.13 code objects shows:
     - `f8` (`0x23c0`, VM opcode `0x14` `PERM`): scatter permutation `b[c[i]] = a[i]` for `i in range(len(a))`.
     - `f9` (`0x2540`, VM opcode `0x15` `SBOX`): `bytes.translate` substitution box lookup using `c`.
     - `f10`–`f12` (`0x16`–`0x18`): `pow` (`MODPOW`), big-endian modular multiplication (`MODMUL`), and slice reversal (`a[::-1]`, `REV`).

---

## 2. Disassembling `prog.bin` (`830` Bytes)

Disassembling the `0x0000`–`0x01a4` code section and inspecting the `0x01a4`–`0x033e` data section of `prog.bin` shows a compact `32`-byte block cipher check:

- **Strings & Constants**:
  - `0x1a4..0x1ad`: `"whisper> "` (prompt)
  - `0x1ad..0x1c1`: `"Wukong bows to you.\n"` (success)
  - `0x1c1..0x1d5`: `"No peaches for you.\n"` (failure)
  - `0x1d5..0x1de`: `b"epfl>ethz"` (`9`-byte round key)
  - `0x1de..0x1fe`: `32`-byte input buffer (filled via `READ r0, r1, r2`, exiting if `r2 != 32`)
  - `0x1fe..0x21e`: `32`-byte expected ciphertext (`5c98b6a214da7798b69ffeea4ad5fdb4343b601cabcddb36f769068ef9682607`)
  - `0x21e..0x23e`: `32`-byte permutation table `P`
  - `0x23e..0x33e`: `256`-byte S-box `S`

- **Forward Cipher (`0x0030`–`0x0090`)**:
  - Runs `4` full rounds (`r7 = 0, 1, 2, 3`):
    1. **Key Mixing (`0x0118`)**: For `i = 0..31`, `buf[i] ^= (key[(i + r7) % 9] + r7) & 0xff`.
    2. **S-box (`0x0054`, `f9`)**: `buf[i] = S[buf[i]]`.
    3. **Diffusion / Prefix XOR (`0x0174`)**: For `i = 0..30`, `buf[i + 1] ^= buf[i]`.
    4. **Permutation (`0x0074`, `f8`)**: `new_buf[P[i]] = buf[i]`.
  - Applies a final key-whitening call (`0x008c`: `CALL 0x0118` with `r7 = 4`) and checks byte-by-byte equality against `0x1fe..0x21e`.

---

## 3. Inverting the Cipher & Verification

Every layer in the 4-round SPN is bijective (`S` has `256` unique bytes, `P` has `32` unique indices `0..31`, and the prefix XOR chain is inverted backward from `i = 30` down to `0` via `buf[i + 1] ^= buf[i]`).

Running [`solve.py`](./solve.py):

```bash
python3 solve.py
```

```text
[+] Loaded prog.bin (830 bytes) from chall.jar
[+] Recovered flag (32 bytes): EPFL{polygl0ts_vm_h4h4_g37_i7??}
[+] java -jar verification (rc=0): whisper> Wukong bows to you.
```
