"""Write a one-line excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — I got stuck behind a dad teaching his toddler "
    "to parallel park a shopping cart, badly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
