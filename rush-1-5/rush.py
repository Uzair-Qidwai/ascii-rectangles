import sys


def rush(x, y):
    """
    Assignment 5: Draw a hollow rectangle using A, B, C characters.

    Top-left & bottom-right corners : 'A'   (diagonal pair)
    Top-right & bottom-left corners : 'C'   (diagonal pair)
    All edges                       : 'B'
    Interior fill                   : ' '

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
    top_row    = "A" + "B" * (x - 2) + "C"
    middle_row = "B" + " " * (x - 2) + "B"
    bottom_row = "C" + "B" * (x - 2) + "A"

    print(top_row)
    for _ in range(y - 2):
        print(middle_row)
    print(bottom_row)


if __name__ == "__main__":
    rush(5, 5)
