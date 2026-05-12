import sys


def rush(x, y):
    """
    Assignment 4: Draw a hollow rectangle using A, B, C characters.

    Top-left & bottom-left corners  : 'A'
    Top-right & bottom-right corners: 'C'
    All edges                       : 'B'
    Interior fill                   : ' '

    Top row and bottom row are identical (A...C).
    Special case – when x=1 or y=1 the shape collapses to a line of 'B'.

    Args:
        x (int): Width of the rectangle.
        y (int): Height of the rectangle.
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    # ── degenerate cases ─────────────────────────────────────────────────────
    if y == 1:
        print("B" * x)
        return

    if x == 1:
        for _ in range(y):
            print("B")
        return

    # ── general case: x >= 2, y >= 2 ────────────────────────────────────────
    h_edge     = "A" + "B" * (x - 2) + "C"   # same for top and bottom
    middle_row = "B" + " " * (x - 2) + "B"

    print(h_edge)
    for _ in range(y - 2):
        print(middle_row)
    print(h_edge)


if __name__ == "__main__":
    rush(5, 5)
