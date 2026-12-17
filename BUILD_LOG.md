# Build log — 3-minute-barista-cold-brew

Bounty: u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f
("The 3-Minute Barista Cold Brew Concentrate Formula")

## Gate

- Output: one cold brew concentrate recipe, UTF-8, 1–180 characters.
- Recipe as written: 176 characters (counted by hand, then verified by
  running `main.py` locally and measuring the output file).

## Design choices

- Completeness first: exact grams (100g coffee, 800g water, a sensible
  1:8 concentrate ratio), sea-salt grind cue, 20°C water, 30s stir,
  lidded 16h steep, paper filtering, 1:2 dilution with water or milk.
- Repeatability: a scale and a jar are all a beginner needs; every step
  carries a number instead of an adjective, and steps are in brew order.
- Bitterness secret: never squeeze the grounds while filtering (twice
  through paper), because pressing them releases harsh bitter compounds.
  It is a concrete physical action, not a vague tip.
- Plain, friendly English; abbreviations (g, s, h, °C) keep the whole
  formula inside the character gate with room to spare.

## Verification

- `main.py` is stdlib-only, deterministic, no network.
- Writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` if set, else
  `/output/entry.txt`; creates the parent directory and chmods the
  output file to 0644 (never the output folder).
- Local run with a temp `MAKEFUN_OUTPUT_DIR` confirmed the exact recipe
  text and character count.
