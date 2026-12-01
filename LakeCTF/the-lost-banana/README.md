# LakeCTF — `The lost banana` (`the-lost-banana`) Write-Up

## Overview
- **CTF**: LakeCTF (`rev`, `396` pts, author: `razm0`)
- **Challenge**: `The lost banana` (`trials/rev/the-lost-banana/README.md`)
- **Category**: Reverse Engineering / Esoteric Languages (**Befunge-93**)
- **Artifacts in Repo**:
  - [`golden-banana.txt`](./golden-banana.txt) (`1,572` bytes — `25 × 80` Befunge-93 playfield)
  - [`solve.py`](./solve.py) (Standalone algebraic solver + embedded Befunge-93 reference interpreter verifier)
- **Flag**: `EPFL{!>nw0dtL3m@_,n14rB<}`

---

## 1. Identifying the Language & Memory Layout

The challenge description references a **`25*80` Cùn stone tablet** inscribed by **Chris Pressey**—the creator of **Befunge-93**. Inspecting [`golden-banana.txt`](./golden-banana.txt) confirms a `25`-row by `80`-column Befunge-93 grid using `g` (get) and `p` (put) for in-grid state storage and self-modifying code.

Mapping out the `(x, y)` coordinates accessed via `g` and `p`:
- **Row `y = 24` (`3 8 *`) — State Variables**:
  - `(0, 24)`: input length `len` (initialized to `0`)
  - `(1, 24)`: loop index `i`
  - `(2, 24)`: running state `state1` (initialized to `'G' = 71`)
  - `(3, 24)`: mismatch counter `err` (initialized to `0`)
  - `(4, 24)`: running state `state2` (initialized to `'S' = 83`)
- **Row `y = 21` (`3 7 *`) — Input / Working Buffer**: stores user input characters `buf[0..len-1]` as they are read via `~`.
- **Row `y = 20` (`4 5 *`) — Target Ciphertext (`25` bytes)**: `b"+xn./l<Lg$;k>|$8cA?d)J/'U"`.
- **Row `y = 22` (`4 5 * 2 +`) — Multiplier Lookup Table (`8` bytes)**: `b"12346789"`.
- **Cell `(23, 5)` — Self-Modifying Multiplier**: starts as `'7'` (`7`), overwritten at the end of each Pass 1 iteration via `27*9+5p`.

---

## 2. Control Flow & Encryption Logic

Tracing the Befunge-93 instruction pointer across rows `0..16`:

1. **Input Loop (Rows `0`–`3`)**:
   - Reads characters with `~` until `ch <= 10` (`:55+\`! #v_`), writing each character to `grid[21][len]` and incrementing `len = grid[24][0]`.
   - Exits row `0` into row `3`, pops the trailing newline (`$`), and sets `i = 0`.

2. **Pass 1 — Forward Self-Modifying Loop (Rows `5`–`8`, `i = 0 .. len - 1`)**:
   - Reads `buf[i] = grid[21][i]`, multiplies by the digit currently sitting at **`grid[5][23]`** (`d_0 = 7`), and computes:
     $$\text{out1}[i] = ((d_i \cdot \text{buf}[i] + 37 \cdot i + \text{state1}) \bmod 95) + 32$$
     (`'%' = 37`, `'_' = 95`, `4 * 8 = 32`).
   - Updates `state1 = out1[i]` (`grid[24][2]`).
   - Looks up `grid[22][out1[i] % 8]` from `"12346789"` and overwrites **`grid[5][23]`** via `2 7* 9 + 5 p` (`x = 23, y = 5`), changing the multiplier `d_{i+1}` for the next iteration!
   - Overwrites `grid[21][i] = out1[i]`.

3. **Pass 2 — Backward Checksum Loop (Rows `9`–`14`, `i = len - 1` down to `0`)**:
   - Sets `i = len - 1` and iterates downward (`i >= 0`), computing:
     $$\text{out2}[i] = ((11 \cdot \text{out1}[i] + 53 \cdot i + \text{state2}) \bmod 95) + 32$$
     (`2*2 + 7 = 11`, `'5' = 53`).
   - Updates `state2 = out2[i]` (`grid[24][4]`).
   - Compares `out2[i]` against `target[i] = grid[20][i]` (`-!!`) and adds any mismatch into `err = grid[24][3]`.

4. **Final Check (Rows `15`–`16`)**:
   - Checks `err + (len != 25) == 0` (`338*g 038*g55*-!! + #v_`). Prints `Correct! :)` if zero, or `Wrong! :(` otherwise.

---

## 3. Algebraic Inversion & Verification

Because `95 = 5 × 19` is coprime to `11` and to every digit in `{1, 2, 3, 4, 6, 7, 8, 9}`, both passes are **uniquely invertible** over printable ASCII `[32..126]` (a complete residue system mod `95`):
1. **Invert Pass 2 (`i = 24` down to `0`)**: Since `out2[i]` must equal `target[i]`, compute `out1[i] = ((target[i] - 32 - 53*i - state2) * 11^-1) mod 95` (shifted by `+95` if `< 32` to stay in `[32..126]`), updating `state2 = target[i]`.
2. **Invert Pass 1 (`i = 0` up to `24`)**: With `out1[0..24]` known, both `state1` and the self-modified multiplier `d_i` (`d_0 = 7`, `d_{i+1} = int(chr(grid[22][out1[i] % 8]))`) are fully determined at every step, yielding `flag[i] = ((out1[i] - 32 - 37*i - state1) * d_i^-1) mod 95` in `[32..126]`.

Running [`solve.py`](./solve.py):

```bash
python3 solve.py
```

```text
[+] Recovered flag (25 chars): EPFL{!>nw0dtL3m@_,n14rB<}
[+] Befunge-93 verification (valid) : Correct! :)
[+] Befunge-93 verification (wrong) : Wrong! :(
```
