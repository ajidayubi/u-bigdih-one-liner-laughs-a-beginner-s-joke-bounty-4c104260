#!/usr/bin/env python3
"""One-Liner Laughs entry: writes a single funny sentence.

The joke: a confident lie at the dentist, undone by the one witness
who was there for every skipped flossing.
"""

import os

LINE = (
    "I told my dentist I floss every day, and my gums immediately "
    "asked to testify for the prosecution."
)


def main():
    # The grader reads /output/entry.txt; the variable only lets a
    # local test write somewhere harmless instead.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
