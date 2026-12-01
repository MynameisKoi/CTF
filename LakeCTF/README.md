# LakeCTF — Write-Ups & Challenge Artifacts

Reverse Engineering write-ups, challenge artifacts, and standalone solver scripts for **LakeCTF** challenges.

## Solved Challenges

| Challenge | Category | Architecture / Core Mechanics | Flag | Write-Up & Solver |
| :--- | :--- | :--- | :--- | :--- |
| **polygl0tVM** | Reverse Engineering | Java bytecode VM (`chall.jar`) + x86-64 JNI (`polygl0tVM.so`) + CPython 3.13 marshaled bytecode (`f8`–`f12`), 4-round SPN over 32-byte input (`prog.bin`) | `EPFL{polygl0ts_vm_h4h4_g37_i7??}` | [`polygl0tVM/README.md`](./polygl0tVM/README.md) · [`solve.py`](./polygl0tVM/solve.py) |
| **ebukodus** | Reverse Engineering | Custom MT19937 + 64-byte block cipher decrypting `vm_data`, 2-stage microcoded VM (`chall`), `xorshift16` clues, and `9×9×9` Sudoku Cube (`486` groups) | `flag{not_really_a_complex_challenge_right?}` | [`ebukodus/README.md`](./ebukodus/README.md) · [`solve.py`](./ebukodus/solve.py) |
| **The lost banana** | Reverse Engineering | `25 × 80` Befunge-93 playfield (`golden-banana.txt`), self-modifying multiplier in Pass 1 + backward pass mod `95` | `EPFL{!>nw0dtL3m@_,n14rB<}` | [`the-lost-banana/README.md`](./the-lost-banana/README.md) · [`solve.py`](./the-lost-banana/solve.py) |
