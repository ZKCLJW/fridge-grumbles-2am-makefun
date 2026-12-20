"""Emit one refrigerator complaint for the 2 AM one-line contest."""

import os


COMPLAINT = (
    "2 AM again: you came for water, ate my cheese in my own light, "
    "then left the milk out and blamed me for remembering."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(COMPLAINT + "\n")


if __name__ == "__main__":
    main()
