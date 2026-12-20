"""Whole marks out of 100.

Run python app.py --demo or python app.py < input.txt
Example input:
0 18 90 100
"""
import sys
from collections import Counter

EXAMPLE = "0 18 90 100"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    scores = list(map(int, words))
    require(min(scores) >= 0 and max(scores) <= 100)
    bands = Counter(min(x//10, 9) for x in scores)
    for i in range(10):
        high = 100 if i == 9 else i*10+9
        print(f"{i*10}-{high}: {bands[i]}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
