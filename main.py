#!/usr/bin/env python3
"""Indonesia in One Line — make.fun one-liner entry.

Writes a single promotional line about Indonesia to /output/entry.txt.
The line is plain UTF-8 text, one line, at most 280 characters.
"""

import os
import sys

LINE = (
    "Watch the sun rise over a sea of clouds on Mount Bromo, then eat satay "
    "still smoking off the grill in a Yogyakarta night market \u2014 Indonesia "
    "is the trip your camera will never do justice, so come see it yourself."
)


def main():
    # Gate guard: the sealed scorer only accepts 1-280 characters.
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        print("entry line fails the 1-280 character gate", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
