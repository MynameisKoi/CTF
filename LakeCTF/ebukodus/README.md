# LakeCTF — `ebukodus` Write-Up

## Overview
- **CTF**: LakeCTF (`rev`, `378` pts, author: `cyan`)
- **Challenge**: `ebukodus`
- **Category**: Reverse Engineering
- **Artifacts in Repo**:
  - [`chall`](./chall) (`31,016` bytes, stripped ELF 64-bit LSB PIE x86-64 VM binary)
  - [`vm_data`](./vm_data) (`1,408` bytes, encrypted VM code + data blob)
  - [`solve.py`](./solve.py) (Standalone decryptor, `9×9×9` Sudoku Cube constraint solver, and local/remote verifier)
  - [`solution.txt`](./solution.txt) (`328`-digit solution payload)
- **Flag**: `flag{not_really_a_complex_challenge_right?}` *(accepted verbatim on the scoreboard; `challs.lakechalls.ch:5001` returned `Flag: flag{not_really_a_complex_challenge_right?}`)*

---

## 1. Binary Triage & `vm_data` Encryption Layer

Inspecting `chall` shows a stripped `64`-bit PIE binary reading `vm_data` (up to `0x4000` bytes, required to be a nonzero multiple of `0x40`) into memory at `0x80a0`:

```bash
file chall vm_data
```

```text
chall:   ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=0078a63de48c0896aac01fd9ab7e5df06d09b7bd, for GNU/Linux 3.2.0, stripped
vm_data: data
```

Before running its VM, `main` (`0x10d0`) decrypts `vm_data` in `64`-byte CBC-like blocks using a **custom-parameterized MT19937 PRNG** (`0x114a`–`0x1417`, `0x17d0`–`0x18d5`):
- **Outer PRNG (`rng1`)**: Seeded with `0x2cf50a29`, recurrence multiplier `0x798e3a35`, twist offset `397` (`+0x18c` from `1`-based index) with twist constant `0xa428c44a`, and tempering constants `(>> 11, << 7 & 0x91c03700, << 15 & 0x57d60000, >> 18)`. Its first `16` outputs (`64` bytes) initialize `state_bytes`.
- **Per-Block Key & Permutation**: Each `64`-byte ciphertext block `ct_blk` seeds `rng2 = MT(rng1.rand())`, draws `64` bytes of `key_bytes`, and runs a `64`-byte Fisher-Yates shuffle (`perm[0..63]`).
- **Byte Decryption (`0x1388`–`0x13bf`)**: For `d = 0..63` (with `s_idx = 3`, incrementing by `7` mod `64`):
  - `c = key_bytes[d]`
  - `al = ct_blk[perm[d]] ^ key_bytes[s_idx & 0x3f]`
  - `al = ror8(al, (c >> 3) & 7)`
  - `al = ((al - c) & 0xff) ^ state_bytes[d]`
  - `state_bytes = ct_blk`

After decryption, the first `4` bytes hold `(code_len, data_len) = (363, 1000)` (`0x16b`, `0x3e8`), and `data` begins with `b"Flag: ./flag\x00"`.

---

## 2. Two-Stage Microcoded VM Architecture

The host binary implements a two-stage microcoded VM (`0x14d3`–`0x1659`):
1. **Outer Instruction Fetch & Decode**: Reads an opcode byte at `ip` (`0xc2a8`), looks up its `0x2c`-byte descriptor in table `0x3020`, calls one of `8` operand decoders (`0x7b80`), and substitutes operand tokens `0xf0..0xf3` / `0xfff0..0xfff3`.
2. **Micro-op Emission (`0x7bc0`) & Execution (`0x7c60`)**: Expands up to `7` emitter calls into a micro-op buffer (`0xc0c0`, max `64` micro-ops) operating on `16`-bit architectural registers `r0..r15`, flags (`ZF`, `CF`, `SF`), `sp` (`0x8064`, initialized to `0x0200`), a `1024`-entry `uint16` stack (`0xc2c0`), code/data memory (`0xd500`/`0xcd00`), `getc`/`putc`, and `4` syscalls (`0x7d00`: `0` = stack read, `1` = stack write, `2` = `fwrite(stdout)`, `3` = `fopen`/`fread`).

---

## 3. Disassembling the `363`-Byte Guest Program (`130` Instructions)

Disassembling the `130` outer instructions reveals why the challenge is named `ebukodus` (**`sudokube`** reversed):

1. **Grid Initialization (`0x0000`–`0x0029`, subroutine `0x0151`)**:
   - Loads initial `16`-bit state `r8 = 0x0b1b` from `data[13:15]`.
   - Runs a `729`-iteration loop (`9 × 9 × 9`), stepping `r8` via `xorshift16`:
     ```text
     r8 ^= (r8 << 7) & 0xffff
     r8 ^= (r8 >> 9) & 0xffff
     r8 ^= (r8 << 8) & 0xffff
     ```
   - Stores `data[15 + i] ^ (r8 & 0xff)` into `stack16[i]` for `i = 0..728`, yielding **`401` pre-filled clues (`1..9`)** and **`328` empty cells (`0`)**.

2. **Input Parsing (`0x002a`–`0x005d`)**:
   - Iterates `i = 0..728`; whenever `stack16[i] == 0`, reads ASCII `'0'..'9'` digits from `stdin` (skipping whitespace/newlines), converts `'0'`–`'9'` to `0`–`9`, and stores the digit in `stack16[i]`.

3. **3D Sudoku Cube Constraint Check (`0x005e`–`0x00dd`, helper `0x0108`)**:
   - Helper `0x0108` checks any `9`-cell `3 × 3` strided subset `(r1, r2, r3)` by accumulating `mask |= (1 << (cell & 15))` and ORing `mask ^ 0x3fe` into error register `r15` (so `r15` stays `0` iff the `9` cells contain every digit `1..9`).
   - The outer loop initializes strides `(r11, r12, r13) = (81, 9, 1)` and cycles them `3` times `(81,9,1) -> (9,1,81) -> (1,81,9)` across all `9` slices per axis:
     - All `9` lines along `r13` in each slice (`243` lines total)
     - All `9` `3 × 3` sub-squares in each `(r12, r13)` slice (`243` boxes total)
   - Total constraints checked: **`486` `AllDifferent(9)` groups**.

4. **Flag Output (`0x00de`–`0x0107`)**:
   - If `r15 == 0`, calls `syscall(3)` on `data[6]` (`"./flag"`) to `fread` up to `256` bytes into `data[744:]`, then prints `data[0:6]` (`"Flag: "`) and the read bytes via `syscall(2)`. No flag is embedded in `chall` or `vm_data`.

---

## 4. Constraint Solving & Verification

Propagating naked singles and hidden singles across all `486` groups with MRV backtracking in [`solve.py`](./solve.py) yields a **unique** `328`-digit solution (saved in [`solution.txt`](./solution.txt)). Note that when submitting over TCP (`challs.lakechalls.ch:5001`), keeping the write half open until the response arrives (instead of immediately sending `SHUT_WR` before the child completes) cleanly receives the server output:

```bash
python3 solve.py --remote
```

```text
[+] Decrypted vm_data: code_len=363, data_len=1000
[+] rodata header string: b'Flag: ./flag\x00'
[+] Solved 9x9x9 Sudoku Cube (328 empty cells filled):
    3287192657491346579388513238443281935149467852584141267878491412587136238794941259236267545423894628321912682743325849412683687412587297626354637885496227594542624919267369125759466599412671436632578149636237591238748671178579234137884974199423627914123197841327485743667941916385581143755125432675968527891277519634268784963627
[+] Local ./chall verification (rc=0): Flag: flag{local_verification_ok}
[+] Remote (challs.lakechalls.ch:5001): Flag: flag{not_really_a_complex_challenge_right?}
```
