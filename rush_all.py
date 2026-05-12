"""
rush_all.py — All 5 rectangle variants in one file
===================================================
Each variant draws a hollow rectangle of width x and height y using
different ASCII characters. All share the same edge-case rules:

  - x <= 0 or y <= 0  →  print "Invalid size" to stderr, return
  - y == 1            →  single horizontal row only
  - x == 1            →  single vertical column only
  - x >= 2, y >= 2    →  full hollow rectangle

Character map
─────────────────────────────────────────────────────────────────
         top-left  top-right  h-edge  v-edge  bot-left  bot-right
V1  :       o         o         -       |        o         o
V2  :       /         \\        *       *        \\        /
V3  :       A         A         B       B        C         C
V4  :       A         C         B       B        A         C
V5  :       A         C         B       B        C         A
─────────────────────────────────────────────────────────────────

Usage (standalone):
    python rush_all.py              # runs built-in demo
    python rush_all.py 2 5 3        # variant 2, rush(5, 3)

Dispatcher:
    from rush_all import rush
    rush(5, 3, variant=1)
"""

import sys
import io


# ── shared validation ─────────────────────────────────────────────────────────

def _validate(x, y) -> bool:
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return False
    return True


# ── Variant 1: o - | ─────────────────────────────────────────────────────────

def rush_1(x, y):
    """
    Variant 1  (rush-1-1/rush.py)

    rush(5, 3):     rush(4, 4):     rush(1, 5):
      o---o           o--o            o
      |   |           |  |            |
      o---o           |  |            |
                      o--o            o
    """
    if not _validate(x, y):
        return
    if y == 1:
        print("o") if x == 1 else print("o" + "-" * (x - 2) + "o")
        return
    if x == 1:
        print("o")
        for _ in range(y - 2):
            print("|")
        print("o")
        return
    top = "o" + "-" * (x - 2) + "o"
    mid = "|" + " " * (x - 2) + "|"
    print(top)
    for _ in range(y - 2):
        print(mid)
    print(top)


# ── Variant 2: / \ * ─────────────────────────────────────────────────────────

def rush_2(x, y):
    """
    Variant 2  (rush-1-2/rush.py)

    rush(5, 3):     rush(4, 4):     rush(5, 1):
      /***\\          /**\\           *****
      *   *           *  *
      \\***/          *  *
                      \\**/

    Collapses to all '*' when x=1 or y=1.
    """
    if not _validate(x, y):
        return
    if y == 1:
        print("*" * x)
        return
    if x == 1:
        for _ in range(y):
            print("*")
        return
    print("/"  + "*" * (x - 2) + "\\")
    for _ in range(y - 2):
        print("*" + " " * (x - 2) + "*")
    print("\\" + "*" * (x - 2) + "/")


# ── Variant 3: A (top corners) B (edges) C (bottom corners) ──────────────────

def rush_3(x, y):
    """
    Variant 3  (rush-1-3/rush.py)

    rush(5, 3):     rush(4, 4):
      ABBBA           ABBA
      B   B           B  B
      CBBBC           B  B
                      CBBC

    Collapses to all 'B' when x=1 or y=1.
    """
    if not _validate(x, y):
        return
    if y == 1:
        print("B" * x)
        return
    if x == 1:
        for _ in range(y):
            print("B")
        return
    print("A" + "B" * (x - 2) + "A")
    for _ in range(y - 2):
        print("B" + " " * (x - 2) + "B")
    print("C" + "B" * (x - 2) + "C")


# ── Variant 4: A (left) C (right) — identical top and bottom ─────────────────

def rush_4(x, y):
    """
    Variant 4  (rush-1-4/rush.py)

    rush(5, 3):     rush(4, 4):
      ABBBC           ABBC
      B   B           B  B
      ABBBC           B  B
                      ABBC

    Top row == bottom row.  Collapses to all 'B' when x=1 or y=1.
    """
    if not _validate(x, y):
        return
    if y == 1:
        print("B" * x)
        return
    if x == 1:
        for _ in range(y):
            print("B")
        return
    edge = "A" + "B" * (x - 2) + "C"
    mid  = "B" + " " * (x - 2) + "B"
    print(edge)
    for _ in range(y - 2):
        print(mid)
    print(edge)


# ── Variant 5: diagonal A/C corners ──────────────────────────────────────────

def rush_5(x, y):
    """
    Variant 5  (rush-1-5/rush.py)

    rush(5, 3):     rush(4, 4):
      ABBBC           ABBC
      B   B           B  B
      CBBBA           B  B
                      CBBA

    A = top-left & bottom-right (diagonal pair).
    C = top-right & bottom-left (diagonal pair).
    Collapses to all 'B' when x=1 or y=1.
    """
    if not _validate(x, y):
        return
    if y == 1:
        print("B" * x)
        return
    if x == 1:
        for _ in range(y):
            print("B")
        return
    print("A" + "B" * (x - 2) + "C")
    for _ in range(y - 2):
        print("B" + " " * (x - 2) + "B")
    print("C" + "B" * (x - 2) + "A")


# ── dispatcher ────────────────────────────────────────────────────────────────

_VARIANTS = {1: rush_1, 2: rush_2, 3: rush_3, 4: rush_4, 5: rush_5}


def rush(x, y, variant: int = 1):
    """
    Dispatch to the correct variant.

    Args:
        x       : width of the rectangle
        y       : height of the rectangle
        variant : which style to use (1–5, default 1)

    Raises:
        ValueError if variant is not in 1–5.
    """
    if variant not in _VARIANTS:
        raise ValueError(f"variant must be 1–5, got {variant}")
    _VARIANTS[variant](x, y)


# ── built-in demo ─────────────────────────────────────────────────────────────

def _demo():
    cases = [(5, 3), (5, 1), (1, 1), (1, 5), (4, 4)]
    for v in range(1, 6):
        print(f"\n{'═' * 40}")
        print(f"  Variant {v}  (rush-1-{v}/rush.py)")
        print(f"{'═' * 40}")
        for x, y in cases:
            print(f"\n  rush({x}, {y}):")
            buf = io.StringIO()
            old, sys.stdout = sys.stdout, buf
            _VARIANTS[v](x, y)
            sys.stdout = old
            for line in buf.getvalue().splitlines():
                print(f"    {line}")
    print(f"\n{'═' * 40}\n  Invalid size test\n{'═' * 40}")
    print("\n  rush(0, 5) → stderr:")
    rush_1(0, 5)


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 3:
        rush(int(args[1]), int(args[2]), variant=int(args[0]))
    else:
        _demo()
