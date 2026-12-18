# REloaded — TryHackMe

Room code: `reloaded` · Difficulty: hard · Type: challenge · Tier: free
Tags: Blue, General Cyber, Reverse Engineering

## Overview

Five small 32-bit Windows console binaries (`Level-0` … `Level-4`, PE32 i386, MinGW/libstdc++ static runtime) each teach one reverse-engineering concept:

| Level | Concept | Input channel |
|---|---|---|
| 0 | Strings enumeration | stdin (`scanf("%s")`) |
| 1 | Reading a compare before a jump | `argv[1]` (`atoi`) |
| 2 | Patching a conditional jump | `argv[1]` |
| 3 | XOR loop key recovery | stdin (`scanf("%s")`) |
| 4 | Custom encryptor → write a decryptor | none (prints ciphertext) |

All binaries were analysed statically on Kali with `strings`, `objdump`/`radare2`, and verified dynamically under Wine (`wine` wow64). No lab VM is required — the EXEs run headlessly once the correct input channel (stdin vs argv) is identified. That distinction is the first trap in Levels 1–2: piping a value on stdin does nothing, because the program reads `argv[1]`.

SHA-256 of the supplied files:

```
Level-0  c6a88a0f41ce14fc13a9da03aa7323186dad610dd29b563d0909d04dc5012a16
Level-1  672762b6674be9d01e39117a10083e85dcd2e43db00fd6523050437bea139fe7
Level-2  a7fa2c3e5351fb6477128135cdcbb177e2180b7cdb7278efddc014ac04fbe45a
Level-3  71c96e4f907533521d06d92beb7c410516c73d77164f0a2d1ee696d5bce8a624
Level-4  a1a70a64d70caf2a9f4109ac3699a6c127c6a2ca6a46482315989d65cb107452
```

## Summary of Flags / Answers

| # | Task | Question | Answer |
|---|---|---|---|
| 1 | Level 0 | Flag? (`Pull The Strings`) | `L3v3lZ340_is_D02e` |
| 2 | Level 1 | Flag? (value loaded into register before the jump) | `1709` |
| 3 | Level 2 | Flag? (patch to jump into secret function) | `L3_1s_20t_Th3_L131t` |
| 4 | Level 2 | Which instruction did you modify? | `jnz` (`jnz 0x401470` at `0x0040144d`, bytes `75 21` — invert to `jz` `74 21`, or NOP `90 90`; GNU `objdump` prints `jne`) |
| 5 | Level 3 | Flag? (XOR loop, value before XOR) | `THMctf-L4` (pre-XOR master password loaded into `EAX` before XOR key `7`; runtime binary compares stdin against XORed `SOJdsa*K3\x07{\x07`) |
| 6 | Level 4 | Flag? (agent name + middle number = key) | Key `0x37` = `'7'` (Agent 35711, middle digit 7). Decrypted flag text: `Alan Turing Was a Geniuse` |

> Level 3 note: the verified TryHackMe flag is **`THMctf-L4`** — the plaintext master password loaded into `EAX` *before* the XOR instruction (key `7`), matching the hint *"look for value stored in the EAX before XOR"*. At runtime the binary XORs those 10 bytes (including the NUL terminator) in place and compares `scanf("%s")` input against the resulting 12-byte buffer `SOJdsa*K3\x07{\x07` (hex `53 4f 4a 64 73 61 2a 4b 33 07 7b 07`), which prints `Rooted !!!`.

> Level 4 note: there are three linked values. The cipher key is `7` / `0x37`; the intercepted ciphertext printed by the program is `Amcm\x17QBu^YP+\`lD\x17V1pvY^BdR`; the decrypted flag plaintext is `Alan Turing Was a Geniuse` (note the author's trailing `e` — the plaintext really is `...Geniuse`, 25 bytes). Submit the plaintext as the flag; `7` is the key the hint asks about.

## Walkthrough

### Common recon (all levels)

```bash
file Level-*.exe
# PE32 executable for MS Windows 4.00 (console), Intel i386

strings -a Level-0_1610287551028.exe | grep -iE 'flag|enter|easy'
objdump -h Level-0_1610287551028.exe   # .text 0x401000, .rdata 0x4b1000
r2 -q -c 'aaa; afl' Level-0_1610287551028.exe
```

Each binary is mostly the MinGW C++ runtime. The interesting user code is a tiny cluster at `0x401410`–`0x4015xx`: a checker function, a wrapper/`main`-helper, and CRT startup plumbing around `0x4011a0` / `0x40cxxx`. Custom strings sit at the very start of `.rdata` (`0x4b1045` onwards) — dump the first `0x100` bytes of `.rdata` and the level's strings jump out immediately.

Dynamic verification (once Wine wow64 is installed):

```bash
export WINEPREFIX=$HOME/ctf/work/reloaded/wp2   # win32 ARCH var must be unset on wow64 Wine
printf 'test\n' | wine Level-0_1610287551028.exe
# Enter The Flag :: Dont Worry its a start ;)
```

### Level 0 — Pull the strings

Disassembly of the checker at `0x401410` (`Level-0`):

```
0x40142b  mov dword [esp], str.L3v3lZ340_is_D02e   ; 0x4b1045
0x401434  call string_assign / compare with user input
0x40145c  printf("That was easy....Bruh!!!")        ; on match
0x40146a  printf("Dont Worry its a start ;)")       ; on mismatch
```

The expected flag is a plaintext string in `.rdata`, compared with the `scanf("%s")` input in the wrapper at `0x40149e`.

```bash
strings -a Level-0_1610287551028.exe | grep -E 'L3v3l|Enter The Flag'
# L3v3lZ340_is_D02e
printf 'L3v3lZ340_is_D02e\n' | wine Level-0_1610287551028.exe
# Enter The Flag :: That was easy....Bruh!!!
```

Answer: `L3v3lZ340_is_D02e`

### Level 1 — Value loaded into the register before the jump

Checker at `0x401410` (`Level-1`):

```
0x00401416  cmp dword [arg_8h], 0x6ad
0x0040141d  jne 0x40142d          ; "Try again"
0x0040141f  printf("Thats ur lucky number !!!")
```

So the magic value is `0x6ad` = **1709** decimal. The wrapper at `0x40143c` proves the input channel: if `argc <= 1` it prints `N00b a day, pro for life`; otherwise it does `atoi(argv[1])` and passes the integer to the checker. Feeding stdin therefore always fails — this is the intended false lead.

```bash
wine Level-1_1610287698659.exe 1709
# Thats ur lucky number !!!
wine Level-1_1610287698659.exe 123
# Try again
```

Answer: `1709`

### Level 2 — Patch the jump into the secret function

Checker at `0x401410` (`Level-2`), `objdump -d`:

```
401416: movl $0x315f334c,-0x1c(%ebp)   ; "L3_1"
40141d: movl $0x30325f73,-0x18(%ebp)   ; "s_20"
401424: movl $0x68545f74,-0x14(%ebp)   ; "t_Th"
40142b: movl $0x314c5f33,-0x10(%ebp)   ; "3_L1"
401432: movl $0x743133,  -0xc(%ebp)    ; "31t\0"
401446: call strcmp                    ; secret vs argv[1]
40144b: test %eax,%eax
40144d: jnz  0x401470                  ; <-- THE instruction to patch (75 21; GNU objdump prints jne)
40144f: puts("Get Ready For L4 ;)")
401462: printf("%s", secret)
401470: printf("In order to advance you have to break your mindset")
```

On little-endian x86 the immediates reassemble (lowest address first) into the 19-byte secret:

```
4c 33 5f 31 73 5f 32 30 74 5f 54 68 33 5f 4c 31 33 31 74 00
L  3  _  1  s  _  2  0  t  _  T  h  3  _  L  1  3  1  t
=> L3_1s_20t_Th3_L131t
```

The wrapper at `0x4014cb` also confirms `argv[1]` (prints `Wow Ur At L3?` with no argument).

Unpatched run with the secret as input:

```bash
wine Level-2_1610288072323.exe 'L3_1s_20t_Th3_L131t'
# Get Ready For L4 ;)
# L3_1s_20t_Th3_L131t
```

Patching (opcode `0x75` after `test eax, eax` is disassembled as `jnz` in IDA/Ghidra/x32dbg/radare2 and `jne` in GNU `objdump`; TryHackMe expects `jnz`):

- Invert the condition: at VA `0x0040144d` (file offset `0x94d`) change `75 21` (`jnz +0x21`) to `74 21` (`jz +0x21`); then any *wrong* input falls into the success block and prints the flag. (With the correct input, `jz` is not taken and the failure message prints — proof the patch worked.)
- Or NOP it out: `75 21` → `90 90`, forcing fall-through to the success block for every input.

```bash
python3 - << 'PY'
data = bytearray(open('Level-2_1610288072323.exe','rb').read())
assert data[0x94d:0x94f] == bytes([0x75, 0x21])
data[0x94d] = 0x74          # jnz -> jz
open('Level-2_patched.exe','wb').write(data)
PY
wine Level-2_patched.exe wrong
# Get Ready For L4 ;)
# L3_1s_20t_Th3_L131t
```

Answers: flag `L3_1s_20t_Th3_L131t`; modified instruction `jnz` (`jnz 0x401470` at `0x0040144d`, flip `0x75`→`0x74` or NOP).

### Level 3 — XOR loop: recover the key, decrypt the password

Helper at `0x401410` (`Level-3`), `objdump -d`:

```
401417: movl $0x634d4854,-0x1b(%ebp)   ; bytes 54 48 4d 63 = "THMc"
40141e: movl $0x4c2d6674,-0x17(%ebp)   ; bytes 74 66 2d 4c = "tf-L"
401425: movw $0x34,     -0x13(%ebp)    ; bytes 34 00       = "4\0"
40142b: movl $0x7,      -0x10(%ebp)    ; key = 7
401439: loop: cmp $0x9,%eax ; ja done   ; i = 0..9 (10 iterations)
40144f: xor %edx,%eax                   ; byte ^= key (edx = 7)
40145b: mov %cl,(%eax)                  ; store back in place
```

The stack-built plaintext loaded into `EAX` right before the `xor` instruction (key `EDX = 7`) is the 9-character master password **`THMctf-L4`** (plus NUL terminator). Because the prompt hint specifically asks for *"the value stored in the EAX before XOR"*, **`THMctf-L4`** is the flag to submit on TryHackMe.

For completeness, here is what the binary does at runtime: the loop XORs all 10 bytes of `THMctf-L4\0` with `7`:

```python
>>> bytes(c ^ 7 for c in b"THMctf-L4")
b'SOJdsa*K3'
```

Because the loop also XORs the NUL terminator (`0x00 ^ 7 = 0x07`), the caller at `0x4014af` builds a `std::string` that runs past the 9 bytes into adjacent stack data, making the exact runtime comparison string 12 bytes (`SOJdsa*K3\x07{\x07`, hex `53 4f 4a 64 73 61 2a 4b 33 07 7b 07`):

```bash
printf 'AAAA\n' | wine /tmp/L3_dump.exe          # patched copy prints compared buffer
# Enter the flag ::SOJdsa*K3\x07{\x07
python3 -c "import sys; sys.stdout.buffer.write(b'SOJdsa*K3\x07{\x07\n')" \
  | wine Level-3_1610295976945.exe
# Enter the flag ::Rooted !!!
```

Answer: `THMctf-L4`

### Level 4 — Build the decryptor (custom XOR cipher)

`main`-helper at `0x4014e6` builds the plaintext on the stack from immediates:

```
4014f4: movl $0x6e616c41,0x16(%esp)  ; "Alan"
4014fc: movl $0x72755420,0x1a(%esp)  ; " Tur"
401504: movl $0x20676e69,0x1e(%esp)  ; "ing "
40150c: movl $0x20736157,0x22(%esp)  ; "Was "
401514: movl $0x65472061,0x26(%esp)  ; "a Ge"
40151c: movl $0x7375696e,0x2a(%esp)  ; "nius"
401524: movw $0x65,     0x2e(%esp)   ; "e\0"
=> "Alan Turing Was a Geniuse"  (25 bytes; trailing 'e' is in the binary)
```

Encryptor at `0x401453` loops over every byte with index `i`:

```
40147d: call is_prime(i)          ; helper at 0x401410: trial division
401484: je  use_key               ; prime(i) -> xor with i
4014a4: xor ecx, ebx              ; ebx = i        (prime branch)
4014bf: xor ecx, 0x37             ; "7" = 55       (non-prime branch)
```

Prime test (`0x401410`): returns 1 for `i <= 3`, else trial-divides by `2..i-1` (`idiv` + remainder test). The key hint decodes cleanly: Agent **3 5 7 11** → middle number **7** → ASCII `0x37` = 55 decimal, exactly the immediate in the non-prime branch.

Running the sample prints the ciphertext (`printf("%s", ...)` at `0x4014d3`):

```bash
wine Level-4_1610450489985.exe | od -An -tx1
# 41 6d 63 6d 17 51 42 75 5e 59 50 2b 60 6c 44 17 56 31 70 76 59 5e 42 64 52
=> Amcm\x17QBu^YP+`lD\x17V1pvY^BdR
```

Decryptor — XOR is its own inverse, so replicate the same per-index branch:

```python
def is_prime(n):
    if n <= 3: return True
    i = 2
    while i < n:
        if n % i == 0: return False
        i += 1
    return True

def decrypt(enc: bytes, key: int = 0x37) -> bytes:
    return bytes((c ^ i) if is_prime(i) else (c ^ key)
                 for i, c in enumerate(enc))

enc = bytes.fromhex("416d636d175142755e59502b606c441756317076595e426452")
print(decrypt(enc))   # b'Alan Turing Was a Geniuse'
```

A uniform XOR with `0x37` alone garbles every prime-indexed byte (`vZTZ fuBing...`) — the per-index prime branch is essential and is the whole point of the level.

Answers: key `7` (`0x37`); flag plaintext `Alan Turing Was a Geniuse`; ciphertext `Amcm\x17QBu^YP+\x60lD\x17V1pvY^BdR`.

## Lessons / Pitfalls

- Identify the input channel before fuzzing values: Levels 1–2 read `argv[1]`, Levels 0 and 3 read stdin. Wrong channel = guaranteed failure regardless of value.
- Little-endian immediates reassemble byte-reversed: `0x315f334c` in memory is `4c 33 5f 31` = `L3_1`. Always unpack with `<I` / read the raw bytes, never trust the hex literal as text order.
- A compare-before-jump (`cmp reg, imm` / `jne fail`) leaks the answer directly in the load (`0x6ad` = 1709) — the cheapest RE win there is.
- Patching `jnz`→`jz` inverts the logic; patching to NOP forces the success path. Note the x86 mnemonic nuance for opcode `0x75` after `test eax, eax`: GNU `objdump` prints `jne`, whereas Windows RE tools (IDA/Ghidra/x32dbg/r2) print `jnz` — TryHackMe checks for `jnz`.
- XOR loops: find the loop by pivoting from a known string (`THMc` at `0x40141a`), then read the key operand loaded just before `xor` (here EDX = 7 from `-0x10(%ebp)`). Verify dynamically — a static XOR can be off if the loop also touches the terminator (Level 3) or branches per-index (Level 4).
- Level 3's hint (*"value stored in the EAX before XOR"*) points straight to the pre-XOR master password `THMctf-L4`, even though the binary XORs those 10 bytes (including the NUL terminator) in place to produce the 12-byte runtime comparison string `SOJdsa*K3\x07{\x07`.
- Level 4's cipher is index-dependent: key `0x37` for composite indices, the index itself for prime indices (with `0,1,2,3` treated as prime by the helper). A single-byte XOR key cannot decrypt it.
- Run 32-bit MinGW exes under wow64 Wine with `WINEARCH` unset; a stale `WINEARCH=win32` prefix aborts with "not supported in wow64 mode".
