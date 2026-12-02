#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — writes the pitch to /output/entry.txt."""

import os

# The entry is the whole pitch: one short write-up for the 1 kg high-protein
# pizza recipe — convincing and specific (forty grams a slice, twenty minutes,
# feeds four), and honest about the one thing it is not: a salad.
ENTRY = "One kilo of pizza, forty grams of protein a slice, and none of the guilt you expect from a pizza this size. A crisp whole-grain base, lean chicken, light mozzarella, and a sauce that tastes like it simmered all afternoon. Twenty minutes, feeds four, and the leftovers — if there are any — reheat like they were just made. This is the pizza you eat after the gym without pretending it was a salad."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
