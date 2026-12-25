---
name: filament-pet-cf
description: PET-CF, PET-GF and plain PET filament. Use whenever someone picks, buys, prints or troubleshoots PET-CF, compares it with PETG-CF or PA-CF, asks for its SKU, or needs a stiff, precise, heat-resistant part that must not change with humidity.
---

# PET and PET-CF

Very stiff, very heat-resistant (deflects at about 205 °C on annealed specimens) and barely affected by humidity. Brittle on impact.

## Choose it for

- Precise jigs, fixtures, camera and drone mounts
- Stiff parts in humid places, where nylon would soften
- Hot environments

## Choose something else for

- Impact, clips and anything that must bend
- Cheap prototypes: use PETG-CF
- A standard AMS: Bambu lists it as not AMS-compatible

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Good | External spool. 0.6 mm hardened nozzle preferred |
| X2D auxiliary nozzle | No | Keep fibre grades off it |
| P3C | Fair | External spool recommended. Small and medium parts |
| P1S | Not on stock parts | Only with the hardened hotend and gears; 0.6 mm, external spool |
| P2S | Fair | On Bambu's supported list. 0.6 mm nozzle, external spool, small and medium parts |
| A1 | Not recommended | Bambu's printer specification excludes it, although its fibre guide allows PET-CF on any printer. Small parts only, 0.6 mm hardened, glue |
| A1 mini | Not recommended | Bambu's printer specification excludes it, although its fibre guide allows PET-CF on any printer. Small parts only, 0.6 mm hardened, glue |
| A2L | Not recommended | Bambu's printer specification excludes it, although its fibre guide allows PET-CF on any printer. Small parts only, 0.6 mm hardened, glue |
| X1C | Fair | 0.6 mm nozzle, external spool, small and medium parts |
| H2S | Ideal | 0.6 mm nozzle, glue, external dry feed |
| H2C | Good | **Left hotend only**, 0.6 mm preferred, external dry feed |
| H2D | Ideal | **Left nozzle**, 0.6 mm, about 50 °C chamber, external dry feed |
| H3C | Good | External spool, 0.6 mm preferred |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 260–290 °C |
| Bed | 80–100 °C with glue; up to 120 on PEI |
| Drying | 80 °C for 8–12 h, required |
| Fan | Low |
| Nozzle material | Hardened steel, 0.6 mm recommended |

## Sub-types

| Type | What changes |
|---|---|
| PET-CF | The common engineering grade |
| PET-GF | Slightly tougher and cheaper, less stiff |
| Plain PET | Not the same as PETG: needs more heat and can turn cloudy as it crystallises. Entry-level "PET" products vary widely, so read the data sheet |

## Design rules

- Avoid thin snap features; bolt or use inserts
- Minimum wall 1.6 mm
- Low shrinkage makes 0.2 mm per side workable
- Anneal only when the data sheet asks, in a fixture

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

Bambu recommends ASA as the support interface under PET-CF.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Weak layers | Too cool or fan too high | Hotter nozzle, less fan, chamber heat |
| Clogs | Small nozzle | 0.6 mm hardened |
| Snaps on a drop | Material limit | Use PA-CF or PC instead |

## Finishing

Drills and taps well. Wear a mask when sanding.

## Brands, colours and SKUs

Read only the catalogue for the brand in question; the files are long.

- [Bambu Lab](references/catalog-bambu-lab.md)
- [Polymaker](references/catalog-polymaker.md)
- [eSUN](references/catalog-esun.md)
- [Elegoo](references/catalog-elegoo.md)

Each catalogue shows its snapshot date. Before someone buys, confirm the colour, SKU and stock on the maker's store. If a brand or product is missing, say so and look it up; never guess a SKU.

## Sources

- [Bambu fibre guide](https://wiki.bambulab.com/en/filament/petcf_ppacf)
- P1S and P2S ratings: sources in `p1s-expert` and `p2s-expert`
- [Bambu Lab filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [Bambu filament comparison](https://3dp6.com/materials/bambu-lab-filament-comparison)
- [Bambu support guide](https://wiki.bambulab.com/en/software/bambu-studio/support)
- [X2D filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- Rows without a source above are general FDM practice: treat them as starting points.
