#!/usr/bin/env python3
"""Write one short cold brew concentrate recipe to the output file.

The recipe is a single ordered, beginner-repeatable formula: exact grams,
a sea-salt grind cue, water temperature, a timed stir, a 16-hour steep,
double paper filtering, the anti-bitterness secret (never squeeze the
grounds), and a 1:2 dilution ratio -- all within the 180-character gate.
Re-checked locally: the recipe prints at 176 characters, under the cap.
"""

import os

RECIPE = (
    "100g coarse coffee (sea-salt grind) + 800g 20°C water in jar. "
    "Stir 30s, lid, steep 16h. Paper-filter twice; never squeeze "
    "grounds—that's bitterness. Dilute 1:2 with water/milk."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
