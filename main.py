"""Entrypoint: write the one-star review of Planet Earth to /output/entry.txt.

Stdlib only. The review is a fixed text composed for this competition; the
program enforces the 1-159 character gate before writing.
"""

import os

# The review's angle, in one breath: Earth as a badly run rental.
# Three concrete, recognisable gripes in a row — an ocean you cannot drink,
# heating that gives up every winter, and a checkout nobody survives —
# so the line reads as a review first and lands its turn last.
REVIEW = (
    "One star: 70% of the place is ocean you can't drink, "
    "the heating breaks every winter, and checkout is death."
)


def main():
    text = REVIEW
    if not (1 <= len(text) <= 159):
        raise SystemExit(f"entry is {len(text)} characters; gate is 1-159")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    if text != text.strip():
        raise SystemExit("entry must not start or end with whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} characters")


if __name__ == "__main__":
    main()
