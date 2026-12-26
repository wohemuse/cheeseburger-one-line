"""One-Line Cheeseburger Recipe.

A program that writes one line (the best McDonald's-style cheeseburger
recipe) to /output/entry.txt (UTF-8, one line, 1-160 characters).
"""

import os

LINE = "Sear a thin salted beef patty 2 minutes a side, melt American cheese over it, tuck into a toasted sesame bun with pickles, diced onion, ketchup and mustard."


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
