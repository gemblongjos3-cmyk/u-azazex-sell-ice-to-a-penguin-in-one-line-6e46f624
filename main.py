"""Entry for make.fun's "Sell Ice to a Penguin in One Line" bounty.

The pitch wins by selling the penguin something it already owns, then adding
the one thing an iceberg never had: a warranty.
Artisanal, hand-chilled, guaranteed — ice as a luxury good.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "This ice is artisanal, hand-chilled, and — unlike your iceberg — it comes with a warranty."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
