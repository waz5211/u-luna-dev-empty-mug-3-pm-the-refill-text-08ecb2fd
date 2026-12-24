"""Empty mug hostage text.

The joke: an empty coffee mug at 3 p.m. has taken the afternoon hostage.
Its ransom note is short and non-negotiable -- a refill, no decaf, and
the pen that has been living in it since Monday has to go.
"""

import os

TEXT = (
    "This is a hostage text from your mug: demands are one 3 p.m. refill, "
    "no decaf, and evicting the pen that's been living in me since Monday."
)


def main() -> None:
    # The gate caps entries at 159 characters; fail loudly rather than
    # writing a text that would be rejected for length.
    assert 1 <= len(TEXT) <= 159, "entry text must fit the 159-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
