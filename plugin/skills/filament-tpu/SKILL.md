---
name: "filament-tpu"
description: "TPU and TPE flexible filaments from 75A to 68D - 95A, 95A HF, TPU for AMS, 90A, 85A, foaming and silk grades. Use whenever someone needs a gasket, seal, bumper, grip, foot, strap or phone case, asks which TPU hardness to buy, or has trouble feeding or printing flexible filament."
---

# TPU

Rubber-like, almost unbreakable and excellent at layer bonding. Moisture and feeding are the two things that go wrong.

## Choose it for

- Gaskets, seals, feet, bumpers, grips, belts and living hinges
- Protecting glass or painted surfaces
- Vibration damping

## Choose something else for

- Dimensional parts, because it compresses
- Fine bridges and tall thin towers
- An ordinary AMS, unless the spool is made for it

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Good | Feed standard 95A and softer from an external spool. Only "TPU for AMS" is approved for the AMS |
| X2D auxiliary nozzle | No | Soft filament buckles in the long tube |
| P3C | Excellent | Standard tools take 95A, 90A and 85A. The optional 2.85 mm tool takes down to 75A. Avoid the slot 4 bypass for multi-colour TPU |
| P1S | Good | External spool, keep the chamber cool. Only "TPU for AMS" may use the AMS |
| P2S | Good | External spool that bypasses the buffer. Only "TPU for AMS" may use the AMS |
| A1 | Good | 90A–95A from the external spool. 85A is listed as not compatible |
| A1 mini | Good | 95A from the external spool, slowly |
| A2L | Good | External spool. Dry 90A printed well in an independent test |
| X1C | Good | External spool, keep the chamber cool. Only "TPU for AMS" may use the AMS |
| H2S | Good | External feed, chamber heat off. Only "TPU for AMS" may use the AMS |
| H2C | Fair | Known trouble spot: current firmware, 0.6 mm, slow. 85A on the right only; with a rigid partner, TPU right and partner left |
| H2D | Good | On the right with a rigid partner; 85A on the right only. 0.6 mm preferred, external feed |
| H3C | Ideal | 75A on the 2.85 mm tool, 1.75 mm grades through the bypass. No hot chamber |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 220–240 °C for 95A; 200–250 °C for 90A and 85A |
| Bed | 30–45 °C |
| Drying | 70 °C for 8 h, required every time |
| Speed | Limit by flow: about 2–4 mm³/s for 85A, 90A and plain 95A; 12–18 for HF and AMS grades |
| Nozzle size | 0.4 mm or larger; 0.6 is easier |

## Sub-types

| Type | What changes |
|---|---|
| 68D / TPU for AMS | Stiffest; feels like a tough plastic. The only type for AMS feeding |
| 95A | General purpose: gaskets, feet, cases |
| 95A HF / high-speed | Same feel, several times faster |
| 90A | Softer grip and better sealing |
| 85A and softer | Real rubber feel; slow, external spool only |
| LW / foaming | Lighter and softer; tune flow with temperature |

## Design rules

- Gasket compression: design for 15–25% squash
- Minimum wall 0.8 mm (two lines); hardness feel depends on walls and infill as much as on Shore value
- Undersize stretch-over parts by 2–4%
- Split large frames into quarters with butt joints: they are easier to print and replace

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

Avoid supports by design. If you need them, use PLA or PETG interfaces; TPU sticks hard to itself.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Popping, strings, rough skin | Damp | Dry at 70 °C for 8 h and print from a dry box |
| Extruder slips or jams | Too fast or a tight path | Lower max flow, use an external spool, shorten the tube |
| Cannot remove from plate | Bond too strong on PEI | Glue layer as release |
| Blobs at seams | Pressure | Lower speed, reduce retraction |

## Finishing

Trim with a sharp blade. Does not sand. CA glue with primer bonds it.

## Brands, colours and SKUs

Read only the catalogue for the brand in question; the files are long.

- [Bambu Lab](references/catalog-bambu-lab.md)
- [eSUN](references/catalog-esun.md)
- [SUNLU](references/catalog-sunlu.md)
- [Overture](references/catalog-overture.md)
- [Elegoo](references/catalog-elegoo.md)
- [Prusament](references/catalog-prusament.md)

Each catalogue shows its snapshot date. Before someone buys, confirm the colour, SKU and stock on the maker's store. If a brand or product is missing, say so and look it up; never guess a SKU.

## Sources

- Printer ratings: sources in each printer skill
- [Bambu Lab filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [X2D filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- [P3C buyer's guide](https://eolasprints.com/en-us/blogs/advanced-3d-printing/bambu-lab-p3c-buyers-guide)
- [P3C review](https://www.tomshardware.com/3d-printing/bambu-lab-p3c-review)
- Rows without a source above are general FDM practice: treat them as starting points.
