#!/usr/bin/env python3
"""One Star, Screamed From the Ceiling.

The smoke detector's one-star review: garlic bread
arrived as charcoal at 7:12, the cook called it extra
crispy, and the review was screamed from the ceiling.
This program writes that line to entry.txt and prints
it. No network, no randomness, no secrets.
"""

import os

# Why this line: 7:12 exact time, charcoal garlic
# bread is a countable kitchen prop, extra crispy is
# the cook's own excuse, and screaming the review
# from the ceiling is the detector's voice in one
# image. It beat the tea-towel flag finalist.
# Revision pass after running it: the ceiling scream
# stays, the wording is already the sharpest.
ENTRY = (
    "One star: the garlic bread arrived as charcoal "
    "at 7:12, the cook called it 'extra crispy,' and "
    "I had to scream the review from the ceiling."
)


def main():
    # The judge reads entry.txt from the output directory.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
