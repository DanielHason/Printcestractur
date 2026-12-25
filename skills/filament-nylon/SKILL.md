---
name: filament-nylon
description: Nylon in every form - PA6, PA12, PA11, CoPA, PAHT, and the carbon- and glass-fibre grades PA6-CF, PA6-GF, PAHT-CF and PA12-CF. Use whenever someone picks, buys, prints or troubleshoots nylon or PA, asks for a nylon SKU, or needs gears, hinges, wear parts or very strong brackets.
---

# Nylon (PA)

The toughest and most wear-resistant everyday engineering plastic. It drinks water: a wet spool ruins the print, and a finished part softens as it absorbs moisture.

## Choose it for

- Gears, bushings, hinges, clips and wear parts (unfilled)
- Stiff, strong brackets and tooling (CF and GF)
- Heat: fibre-filled grades deflect at about 180–195 °C on annealed, dried specimens

## Choose something else for

- Tight-tolerance parts in humid places: they grow and soften
- Cosmetic parts
- Any print without active drying

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Good | Chamber 50–65 °C. A 0.6 mm nozzle is best for CF and GF |
| X2D auxiliary nozzle | No for the model | PA6-CF is "print with caution" |
| P3C | Fair | Unfilled easy-print nylon worked in independent testing with glue. Load fibre grades from an external spool; avoid large parts |
| P1S | Limited | Bambu rates it "capable". Small parts and dry filament; fibre grades need the hardened hotend and gears |
| P2S | Fair | Fibre grades run on the stock nozzle, 0.6 mm preferred. Avoid large parts |
| A1 | No | Open frame, no warm air: parts lift and split. Bambu does not recommend it |
| A1 mini | No | The bed stops at 80 °C and the frame is open. Bambu does not recommend it |
| A2L | No | The bed stops at 80 °C and the frame is open. Not on Bambu's list for this printer |
| X1C | Fair | Fibre grades run on the stock nozzle, 0.6 mm preferred. Small to medium parts, dry filament |
| H2S | Ideal | 60 °C chamber. Fibre grades with a 0.6 mm nozzle; feed CF from a dry box |
| H2C | Ideal | 60 °C chamber. Bambu keeps CF nylon out of every AMS: external dry feed |
| H2D | Ideal | 60 °C chamber. ABS or ASA support from the other nozzle. External dry feed for CF nylon |
| H3C | Ideal | 60 °C chamber. Unfilled through the AMS 3H once dry, fibre grades from an external spool |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 260–290 °C (easy-print and PA12 grades from 240) |
| Bed | 80–110 °C with glue stick; CoPA 25–50 |
| Drying | 80 °C for 8–12 h, required. Print from a dry box |
| Fan | 0–20% |
| Nozzle material | Hardened steel for CF and GF |

## Sub-types

| Type | What changes |
|---|---|
| PA6 | Strong and tough; most moisture-sensitive |
| PA12 / PA11 | Absorbs less water; more stable, a little less stiff |
| CoPA / easy PA | Low warp; the best first nylon |
| PA6-GF | Tough and stiff; better impact than CF |
| PA6-CF | Stiffest PA6; loses stiffness when humid |
| PAHT-CF / PA12-CF | Low water uptake; the safest pick for precise, strong parts |

## Design rules

- Design from the "wet" values on the data sheet, not the dry ones
- Fibre lines up with the nozzle path: orient parts so the load follows the layers
- Clearance per side: 0.3 mm, more in humid use
- Minimum wall 1.6 mm with fibre and a 0.6 mm nozzle

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

Bambu recommends ABS under PA6-GF and ASA under PA6-CF as support. "Support for PA/PET" is reported as discontinued.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Popping, fuzzy strings | Wet | Dry for 12 h at 80 °C, feed from a dry box |
| Warps off the bed | Low adhesion | Glue stick, brim, chamber heat |
| Part too flexible after a week | Moisture uptake | Expected for PA6: switch to PAHT or PA12 |
| Clogs with CF | 0.4 mm nozzle | Use 0.6 mm hardened |

## Finishing

Dyes easily (unfilled). Condition or anneal per data sheet. Wear gloves and a mask when sanding fibre grades.

## Brands, colours and SKUs

Read only the catalogue for the brand in question; the files are long.

- [Bambu Lab](references/catalog-bambu-lab.md)
- [Polymaker](references/catalog-polymaker.md)
- [eSUN](references/catalog-esun.md)
- [SUNLU](references/catalog-sunlu.md)
- [Overture](references/catalog-overture.md)
- [Elegoo](references/catalog-elegoo.md)
- [Prusament](references/catalog-prusament.md)

Each catalogue shows its snapshot date. Before someone buys, confirm the colour, SKU and stock on the maker's store. If a brand or product is missing, say so and look it up; never guess a SKU.

## Sources

- P1S and P2S ratings: sources in `p1s-expert` and `p2s-expert`
- [Bambu Lab filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [Bambu filament comparison](https://3dp6.com/materials/bambu-lab-filament-comparison)
- [Bambu support guide](https://wiki.bambulab.com/en/software/bambu-studio/support)
- [X2D filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- [P3C review](https://www.tomshardware.com/3d-printing/bambu-lab-p3c-review)
- Rows without a source above are general FDM practice: treat them as starting points.
