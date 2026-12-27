"""Entry for the monday-alarm make.fun bounty.

Prints the one-line excuse and, when /output exists, also writes it
to /output/entry.txt for the bounty harness.
"""

import os

ENTRY = "My alarm quit, my keys eloped with the couch, and my patience called in sick — so Monday, I'm officially running on vibes and spite."


def main() -> None:
    # One line only: the whole excuse, nothing else.
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
