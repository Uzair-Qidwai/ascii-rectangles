"""
main.py — Entry point template
================================
Copy into a variant directory to run rush(x, y) from the command line:

    cp main.py rush-1-1/
    cd rush-1-1 && python main.py 5 3
"""

import sys
from rush import rush

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: python {sys.argv[0]} x y", file=sys.stderr)
        sys.exit(1)
    rush(int(sys.argv[1]), int(sys.argv[2]))
