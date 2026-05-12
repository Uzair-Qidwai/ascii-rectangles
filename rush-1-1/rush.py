import sys


def rush(x, y):
    """
    Assignment 1: Draw a hollow rectangle using ASCII characters.

    Corners : 'o'
    Horizontal edges : '-'
    Vertical edges   : '|'

    Args:
        x (int): Width of the rectangle (number of characters per row).
        y (int): Height of the rectangle (number of rows).
    """
    if x <= 0 or y <= 0:
        print("Invalid size", file=sys.stderr)
        return

    # ── edge cases ──────────────────────────────────────────────────────────
    if x == 1 and y == 1:
        print("o")
        return

    if y == 1:
        # Single row: corner-dashes-corner
        print("o" + "-" * (x - 2) + "o")
        return

    if x == 1:
        # Single column: corners with pipe separators
        print("o")
        for _ in range(y - 2):
            print("|")
        print("o")
        return

    # ── general case: x >= 2, y >= 2 ────────────────────────────────────────
    top_bottom = "o" + "-" * (x - 2) + "o"
    middle_row = "|" + " " * (x - 2) + "|"

    print(top_bottom)
    for _ in range(y - 2):
        print(middle_row)
    print(top_bottom)


if __name__ == "__main__":
    rush(5, 5)
