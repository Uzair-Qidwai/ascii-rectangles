#!/usr/bin/env python3
"""
demo.py — Interactive preview for all 5 ASCII rectangle variants
================================================================
Usage:
  python demo.py                   # all variants, all standard sizes
  python demo.py 1                 # variant 1 only
  python demo.py 1 5 3             # variant 1, rush(5, 3)
  python demo.py all 8 6           # all variants at rush(8, 6)
  python demo.py compare 5 3       # side-by-side comparison at rush(5, 3)
"""

import sys
import io
from rush_all import rush_1, rush_2, rush_3, rush_4, rush_5

_FNS    = [rush_1, rush_2, rush_3, rush_4, rush_5]
_SIZES  = [(5, 3), (5, 1), (1, 1), (1, 5), (4, 4)]

CYAN  = "\033[96m"
GREEN = "\033[92m"
RESET = "\033[0m"
BOLD  = "\033[1m"
DIM   = "\033[2m"
YELL  = "\033[93m"


def capture(fn, x, y) -> list[str]:
    buf = io.StringIO()
    old, sys.stdout = sys.stdout, buf
    fn(x, y)
    sys.stdout = old
    return buf.getvalue().rstrip("\n").split("\n")


def show_variant(v: int):
    fn = _FNS[v - 1]
    print(f"\n{BOLD}{CYAN}{'═'*50}{RESET}")
    print(f"{BOLD}{CYAN}  Variant {v}  ·  rush-1-{v}/rush.py{RESET}")
    print(f"{BOLD}{CYAN}{'═'*50}{RESET}\n")
    for x, y in _SIZES:
        print(f"    {DIM}rush({x}, {y}):{RESET}")
        for row in capture(fn, x, y):
            print(f"      {GREEN}{row}{RESET}")
        print()
    print(f"    {DIM}rush(0, 5) → stderr:{RESET}")
    buf = io.StringIO()
    old, sys.stderr = sys.stderr, buf
    fn(0, 5)
    sys.stderr = old
    print(f"    {YELL}{buf.getvalue().strip()}{RESET}\n")


def show_custom(v: int, x: int, y: int):
    print(f"\n{BOLD}Variant {v}  ·  rush({x}, {y}){RESET}\n")
    for row in capture(_FNS[v - 1], x, y):
        print(f"  {GREEN}{row}{RESET}")
    print()


def show_all_custom(x: int, y: int):
    for v in range(1, 6):
        print(f"\n{BOLD}{CYAN}Variant {v}{RESET}  rush({x}, {y}):")
        for row in capture(_FNS[v - 1], x, y):
            print(f"  {GREEN}{row}{RESET}")
    print()


def show_compare(x: int, y: int):
    all_rows = [capture(fn, x, y) for fn in _FNS]
    height   = max(len(r) for r in all_rows)
    col_w    = max(max(len(row) for row in rows) for rows in all_rows) + 4
    print(f"\n{BOLD}Side-by-side  ·  rush({x}, {y}){RESET}\n")
    print(CYAN + "".join(f"  V{v}".ljust(col_w) for v in range(1, 6)) + RESET)
    print(DIM + "─" * (col_w * 5) + RESET)
    for i in range(height):
        print("".join(
            f"  {GREEN}{(rows[i] if i < len(rows) else ''):<{col_w-2}}{RESET}"
            for rows in all_rows
        ))
    print()


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        for v in range(1, 6):
            show_variant(v)
    elif args[0] == "compare" and len(args) == 3:
        show_compare(int(args[1]), int(args[2]))
    elif args[0] == "all" and len(args) == 3:
        show_all_custom(int(args[1]), int(args[2]))
    elif len(args) == 1:
        show_variant(int(args[0]))
    elif len(args) == 3:
        show_custom(int(args[0]), int(args[1]), int(args[2]))
    else:
        print(__doc__)
        sys.exit(1)
