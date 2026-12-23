#!/usr/bin/env python3
"""Write the elevator's one-line excuse to /output/entry.txt."""
import os

LINE = (
    "I parked between 7 and 8 because 8B rings my alarm like a doorbell "
    "every morning; today he can wait outside and wonder if I'm home."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
