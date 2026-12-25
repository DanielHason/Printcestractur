---
name: 3d-filament-refresh
description: Updates the filament catalogues with new colours, SKUs, products and discontinued items for Bambu Lab, Polymaker, eSUN, SUNLU, Overture, Elegoo and Prusament. Use when someone types /3d-filament-refresh, says a colour or SKU is missing or outdated, wants a new brand added, or when a catalogue is more than three months old and someone is about to buy.
---

# Filament refresh

The catalogues in `skills/filament-*/references/` are generated from the [Open Filament Database](https://openfilamentdatabase.org), so do not edit them by hand: the next refresh would erase the change.

## With a copy of the repository

```
git clone --depth 1 https://github.com/OpenFilamentCollective/open-filament-database
python3 scripts/build_catalogs.py path/to/open-filament-database
python3 scripts/check_repo.py
```

1. Compare the old and new files. Summarise new products, new colours, discontinued items and changed temperatures.
2. Spot-check five SKUs against the makers' own stores. If one is wrong, report which, and suggest correcting it in the source database.
3. If a product type is new, update the "Sub-types" table in that filament's `SKILL.md`, with a source.
4. Note the snapshot date in `CHANGELOG.md`.

To add a brand, add its folder name to `BRANDS` in `scripts/build_catalogs.py`.

## Without the repository or shell access

Installed skills are read-only. Look up the product on the maker's store, give the user the current answer with a link and date, and save it with `second-brain` in `lessons/filaments.md` until the next release.

Never fill a gap with a guess. A wrong SKU costs someone money.
