---
name: filament-pc
description: Polycarbonate and its blends - PC, PC Blend, PolyMax, PC-ABS, PC-PBT, PC-FR and PC-CF. Use whenever someone picks, buys, prints or troubleshoots PC, asks for a PC colour or SKU, or needs a strong, impact-resistant, heat-resistant or flame-retardant part.
---

# PC

Very strong and impact-resistant, with a deflection temperature of about 112–117 °C. It warps hard and absorbs water quickly.

## Choose it for

- Load-bearing brackets, tool parts and guards
- Heat above what ABS and ASA can take
- Flame-retardant housings (FR grades)

## Choose something else for

- First-time engineering prints: learn on ASA
- Large flat parts
- Contact with solvents and strong cleaners, which crack it

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Good | Use full chamber heat. Dry thoroughly first |
| X2D auxiliary nozzle | No | Not its job |
| P3C | Limited | Small parts only without chamber heat; prefer blends such as PC-ABS or PC-PBT |
| P1S | Limited | Bambu rates it "capable". The bed stops at 100 °C: small parts, blends such as PC-ABS preferred |
| P2S | Fair | 110 °C bed helps; small to medium parts |
| A1 | No | Open frame, no warm air: parts lift and split. Bambu does not recommend it |
| A1 mini | No | The bed stops at 80 °C and the frame is open. Bambu does not recommend it |
| A2L | No | The bed stops at 80 °C and the frame is open. Not on Bambu's list for this printer |
| X1C | Fair | Bambu rates it "ideal", but without chamber heat keep parts small to medium |
| H2S | Ideal | 60 °C chamber, dry filament, glue |
| H2C | Ideal | 60 °C chamber, dry filament, glue |
| H2D | Ideal | 60 °C chamber, dry filament, glue |
| H3C | Ideal | 60 °C chamber, dry filament, glue |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 260–280 °C (blends 250–270) |
| Bed | 90–110 °C with glue stick |
| Drying | 80 °C for 8 h, required |
| Fan | 0–20% |
| Nozzle size | 0.4 mm or larger |

## Sub-types

| Type | What changes |
|---|---|
| Pure PC | Strongest and clearest; warps most |
| PC Blend / PolyLite | Easier printing for slightly less strength |
| PolyMax PC | Toughened; best for impact |
| PC-ABS | Good compromise between heat and printability |
| PC-PBT | Better chemical and cold resistance |
| PC-FR | Flame-retardant; check the rated wall thickness |
| PC-CF | Stiff and stable; abrasive |

## Design rules

- Minimum wall 1.6 mm; radii of 2 mm or more on inner corners, because PC is notch-sensitive
- Clearance per side: 0.25–0.3 mm
- Print loaded parts flat, so the load runs along the layers
- Anneal only with a fixture; expect size change

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

Same-material supports bond strongly. HIPS-based support for ABS is a workable interface with some strength trade-off at the surface.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Lifts or pops off | Cold chamber, no glue | Glue stick, 100–110 °C bed, soak the chamber |
| Bubbles or cloudy | Wet | Dry at 80 °C for 8 h, print from a dry box |
| Cracks days later | Stress or solvent | Bigger radii, avoid alcohol wipes and thread-lock |

## Finishing

Sands and polishes. Do not use acetone on it.

## Brands, colours and SKUs

Read only the catalogue for the brand in question; the files are long.

- [Bambu Lab](references/catalog-bambu-lab.md)
- [Polymaker](references/catalog-polymaker.md)
- [SUNLU](references/catalog-sunlu.md)
- [Overture](references/catalog-overture.md)
- [Elegoo](references/catalog-elegoo.md)
- [Prusament](references/catalog-prusament.md)

Each catalogue shows its snapshot date. Before someone buys, confirm the colour, SKU and stock on the maker's store. If a brand or product is missing, say so and look it up; never guess a SKU.

## Sources

- P1S and P2S ratings: sources in `p1s-expert` and `p2s-expert`
- [Bambu Lab filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [Bambu filament comparison](https://3dp6.com/materials/bambu-lab-filament-comparison)
- [Bambu ABS/ASA/PC guide](https://wiki.bambulab.com/en/filament/abs_asa_pc)
- [X2D filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- Rows without a source above are general FDM practice: treat them as starting points.
