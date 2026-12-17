"""Grandma's Funniest One-Liner: writes one grandma text to /output/entry.txt."""

import os

LINE = (
    "Darling, I accidentally liked your ex's photo from 2019, "
    "so now you simply have to marry him. Sorry! Love, Grandma x"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        target = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
