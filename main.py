"""Entry for make.fun's "Sell Ice to a Penguin in One Line" bounty.

The program writes a single line — a sales pitch for ice,
aimed at a penguin who already owns an iceberg — to /output/entry.txt.
"""

import os

ENTRY = "This ice is artisanal, hand-chilled, and — unlike your iceberg — it comes with a warranty."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
