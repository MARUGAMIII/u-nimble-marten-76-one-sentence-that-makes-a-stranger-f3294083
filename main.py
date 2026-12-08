"""Write one sentence that makes a stranger smile to /output/entry.txt.

Choice of text: instead of a generic compliment, the sentence tells the
reader something they cannot argue with and probably never noticed --
that a small, forgotten kindness of theirs was once the best part of a
stranger's day. The concrete examples (holding a door, letting someone
merge) make it feel true rather than flattering, and the closing image
of not keeping the receipt gives the warmth a small, memorable twist:
their decency was real precisely because they never tallied it.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "Without knowing it, you've already been the best part of a "
    "stranger's day, probably for something as small as holding a door "
    "or letting them merge, and you were too busy being decent to "
    "keep the receipt."
)


def write_entry() -> None:
    """Write the single-sentence entry, newline-terminated, to /output."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
