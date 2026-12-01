#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a weird food pairing (pickles in a
vanilla milkshake) to /output/entry.txt. One line, 1-199 characters.
"""

import os

ENTRY = (
    "Pickles in a vanilla milkshake: the cold brine slices straight "
    "through the sugar, and after 47 orders "
    "the cashier writes "
    "'extra pickles' on my receipt before I even open my mouth."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
