import sys


def rush(x, y):
    """
    Assignment 2: Draw a hollow rectangle using ASCII characters.

    Top-left corner  : '/'    Top-right corner  : '\\'
    Bottom-left      : '\\'   Bottom-right      : '/'
    Horizontal edges : '*'
    Vertical edges   : '*'
    Interior fill    : ' '

    Special case – when x=1 or y=1 the shape collapses to a line of '*'.

    Args:
        x (int): Width of the rectangle.
        y (int): Height of the rectangle.
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    # ── degenerate cases: single row or single column ────────────────────────
    if y == 1:
        print("*" * x)
        return

    if x == 1:
        for _ in range(y):
            print("*")
        return

    # ── general case: x >= 2, y >= 2 ────────────────────────────────────────
    top_row    = "/" + "*" * (x - 2) + "\\"
    middle_row = "*" + " " * (x - 2) + "*"
    bottom_row = "\\" + "*" * (x - 2) + "/"

    print(top_row)
    for _ in range(y - 2):
        print(middle_row)
    print(bottom_row)


if __name__ == "__main__":
    rush(5, 5)
