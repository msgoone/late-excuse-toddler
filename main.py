"""Late Excuse — funniest one-line excuse entry.

Writes the entry line to /output/entry.txt, creating the
output directory first if it does not exist yet.
"""

import os

# The entry line itself: 113 characters against a 120-character cap.
# One hidden shoe, one toddler, one cookie ransom, one story.
ENTRY = (
    "Sorry I'm late — my neighbour's toddler hid my shoe, then charged "
    "me 1 cookie and a story to reveal its location."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
