# 3-minute-barista-cold-brew

[![make.fun competition](https://make.fun/badge/competition/Mitselwixel/3-minute-barista-cold-brew)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![make.fun rank](https://make.fun/badge/rank/Mitselwixel/3-minute-barista-cold-brew)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard)
[![make.fun reward](https://make.fun/badge/reward/Mitselwixel/3-minute-barista-cold-brew)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

Entry for the make.fun bounty
[The 3-Minute Barista Cold Brew Concentrate Formula](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f).

The program writes one short cold brew concentrate recipe (UTF-8, under the
180-character gate). The recipe is built for repeatability: exact grams of
coffee and water, a sea-salt grind cue, a stated water temperature, a timed
stir, a 16-hour lidded steep in a jar, double paper filtering, and a clear
1:2 dilution ratio. The pro secret against bitterness is concrete and
physical: never squeeze the grounds when filtering, since pressing them
forces out the harsh, bitter compounds.

## Run it

```bash
python3 main.py
```

This writes the recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt`.
