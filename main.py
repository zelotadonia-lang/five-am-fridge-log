"""The clock was awake for the fridge visit, and it took notes."""

import os

LINE = (
    "Morning. I logged your 3 A.M. fridge visit "
    "and have decided to use it only if necessary."
)


def main() -> None:
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
