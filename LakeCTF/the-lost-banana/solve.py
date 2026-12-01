#!/usr/bin/env python3
"""
LakeCTF - The lost banana (golden-banana.txt)
Automated Befunge-93 reverse-engineering solver and embedded interpreter verifier.
"""

import os
import sys


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def load_grid(path: str) -> list[list[int]]:
    lines = open(path, "r", encoding="latin1").read().splitlines()
    grid = [[32] * 80 for _ in range(25)]
    for y, line in enumerate(lines[:25]):
        for x, ch in enumerate(line[:80]):
            grid[y][x] = ord(ch)
    return grid


def invert_banana(grid: list[list[int]]) -> str:
    """Invert Pass 2 (backward) then Pass 1 (forward self-modifying multiplier)."""
    target = grid[20][:25]          # b"+xn./l<Lg$;k>|$8cA?d)J/'U"
    mult_lut = grid[22][:8]         # b"12346789"

    # Pass 2: i = 24 down to 0
    # out2[i] = (11 * out1[i] + 53 * i + state2) % 95 + 32
    inv11 = pow(11, -1, 95)
    out1 = [0] * 25
    state2 = ord("S")  # 83
    for i in range(24, -1, -1):
        out2 = target[i]
        rhs = (out2 - 32 - 53 * i - state2) % 95
        x = (rhs * inv11) % 95
        out1[i] = x + 95 if x < 32 else x  # map residue mod 95 into printable [32..126]
        state2 = out2

    # Pass 1: i = 0 up to 24 (self-modifying multiplier at grid[5][23])
    # out1[i] = (d_i * flag[i] + 37 * i + state1) % 95 + 32
    flag_chars = []
    state1 = ord("G")  # 71
    d = grid[5][23] - ord("0")  # initial '7'
    for i in range(25):
        inv_d = pow(d, -1, 95)
        rhs = (out1[i] - 32 - 37 * i - state1) % 95
        c = (rhs * inv_d) % 95
        ch = c + 95 if c < 32 else c
        assert 32 <= ch <= 126
        flag_chars.append(chr(ch))
        state1 = out1[i]
        d = mult_lut[state1 % 8] - ord("0")

    return "".join(flag_chars)


def run_befunge(grid: list[list[int]], stdin_data: bytes) -> str:
    """Reference Befunge-93 interpreter to verify golden-banana.txt output."""
    g = [row[:] for row in grid]
    stack: list[int] = []

    def pop() -> int:
        return stack.pop() if stack else 0

    inp = list(stdin_data)
    out = []
    x = y = 0
    dx, dy = 1, 0
    strmode = False

    while True:
        ch = chr(g[y][x])
        if strmode:
            if ch == '"':
                strmode = False
            else:
                stack.append(ord(ch))
        else:
            if "0" <= ch <= "9":
                stack.append(int(ch))
            elif ch == "+":
                b, a = pop(), pop(); stack.append(a + b)
            elif ch == "-":
                b, a = pop(), pop(); stack.append(a - b)
            elif ch == "*":
                b, a = pop(), pop(); stack.append(a * b)
            elif ch == "/":
                b, a = pop(), pop(); stack.append(a // b if b else 0)
            elif ch == "%":
                b, a = pop(), pop(); stack.append(a % b if b else 0)
            elif ch == "!":
                stack.append(0 if pop() else 1)
            elif ch == "`":
                b, a = pop(), pop(); stack.append(1 if a > b else 0)
            elif ch == ">":
                dx, dy = 1, 0
            elif ch == "<":
                dx, dy = -1, 0
            elif ch == "^":
                dx, dy = 0, -1
            elif ch == "v":
                dx, dy = 0, 1
            elif ch == "_":
                dx, dy = (1, 0) if pop() == 0 else (-1, 0)
            elif ch == "|":
                dx, dy = (0, 1) if pop() == 0 else (0, -1)
            elif ch == '"':
                strmode = True
            elif ch == ":":
                a = pop(); stack.extend([a, a])
            elif ch == "\\":
                b, a = pop(), pop(); stack.extend([b, a])
            elif ch == "$":
                pop()
            elif ch == ".":
                out.append(str(pop()) + " ")
            elif ch == ",":
                out.append(chr(pop() & 0xFF))
            elif ch == "#":
                x = (x + dx) % 80
                y = (y + dy) % 25
            elif ch == "p":
                yy, xx, v = pop(), pop(), pop()
                g[yy % 25][xx % 80] = v
            elif ch == "g":
                yy, xx = pop(), pop()
                stack.append(g[yy % 25][xx % 80])
            elif ch == "~":
                stack.append(inp.pop(0) if inp else -1)
            elif ch == "@":
                break

        x = (x + dx) % 80
        y = (y + dy) % 25

    return "".join(out)


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SCRIPT_DIR, "golden-banana.txt")
    grid = load_grid(path)
    flag = invert_banana(grid)
    print(f"[+] Recovered flag ({len(flag)} chars): {flag}")

    ok_out = run_befunge(grid, (flag + "\n").encode("ascii")).strip()
    bad_out = run_befunge(grid, b"EPFL{wrong_banana_123456}\n").strip()
    print(f"[+] Befunge-93 verification (valid) : {ok_out}")
    print(f"[+] Befunge-93 verification (wrong) : {bad_out}")
    assert ok_out == "Correct! :)"


if __name__ == "__main__":
    main()
