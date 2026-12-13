"""Your game character's one-line Yelp review of how you play.

Writes the entry line to /output/entry.txt when that directory exists,
otherwise prints it. Pure standard library.
"""

import os

ENTRY = (
    "★★☆☆☆ He hoards 214 healing potions, refuses to drink one, and has "
    "died to the same skeleton eleven times 'saving them for the boss.' "
    "Sir, I am the boss fight now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
