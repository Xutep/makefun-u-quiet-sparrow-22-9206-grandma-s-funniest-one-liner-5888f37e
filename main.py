"""Grandma's Funniest One-Liner: write one grandma text to /output/entry.txt."""

import os

LINE = (
    "HELLO DEAR, I FOUND CAPS LOCK AND I'M KEEPING IT. "
    "YOUR COUSIN VISITS MORE AND RETURNS TUPPERWARE. "
    "SOUP SUNDAY. GRANDMA"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
