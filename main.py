"""Empty Mug, 3 PM: The Refill Text.

The mug has gone full hostage-negotiator: one refill, no decaf, and the
pen squatting inside it since Monday gets evicted. Writes the text to
/output/entry.txt for the judge.
"""

import os

TEXT = "This is a hostage text from your mug: demands are one 3 p.m. refill, no decaf, and evicting the pen that's been living in me since Monday."


def main():
    assert 1 <= len(TEXT) <= 159, "entry text must fit the 159-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
