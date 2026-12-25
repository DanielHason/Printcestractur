---
name: filament-abs
description: ABS in every form - standard, ABS+, high-speed, silk, flame-retardant, ABS-GF and ABS-CF. Use whenever someone picks, buys, prints or troubleshoots ABS, asks for an ABS colour or SKU, wants acetone smoothing, or needs a heat-resistant indoor part.
---

# ABS

Tough, heat-resistant and easy to finish. It shrinks as it cools, so it needs a warm enclosure and good ventilation.

## Choose it for

- Parts near heat, well below its deflection point (87 °C on annealed specimens)
- Automotive interior, tool housings and printer parts
- Parts you want to smooth with acetone or glue into one piece

## Choose something else for

- Outdoor sun, where ASA is better
- Living spaces without extraction: it gives off styrene fumes
- Large flat parts without a heated chamber

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Ideal | Heat the chamber to 60–65 °C and let it soak 10–15 min before large parts |
| X2D auxiliary nozzle | Support pairings only | Useful as support for nylon and PET-CF |
| P3C | Fair | Enclosed but not heated: fine for small and medium parts. Preheat with the bed, add a brim and avoid large flat parts |
| P1S | Good | Small and medium parts. Closed, 100 °C bed, 15–20 min soak, auxiliary fan off. GF and CF need hardened parts |
| P2S | Good | As the P1S, with a 110 °C bed and better heat keeping. Large flat parts can still lift |
| A1 | Not recommended | Open frame, no warm air: parts lift and split. Bambu does not recommend it |
| A1 mini | No | The bed stops at 80 °C and the frame is open. Bambu does not recommend it |
| A2L | No | The bed stops at 80 °C and the frame is open. Not on Bambu's list for this printer |
| X1C | Good | Small and medium parts. Closed, bed at 100–110 °C, 15–20 min soak, auxiliary fan off |
| H2S | Ideal | 60 °C chamber. The first choice for ABS over 256 mm; brim and soak for full-size parts |
| H2C | Ideal | 60 °C chamber, either side |
| H2D | Ideal | 60–65 °C chamber, brim and soak for large parts |
| H3C | Ideal | 60 °C chamber, soak large parts |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 240–270 °C (GF up to 280) |
| Bed | 90–100 °C on textured PEI or an engineering plate |
| Drying | 80 °C for 8 h if stringy |
| Fan | Low, 0–30%; more only on bridges |
| Nozzle material | Hardened steel for GF and CF |

## Sub-types

| Type | What changes |
|---|---|
| Standard | Balanced and smooths best with acetone |
| ABS+ | Less warping and tougher; may smooth less evenly |
| High-speed | Higher flow for large parts |
| ABS-GF | Stiffer, less warping, matte. Abrasive |
| ABS-CF | Stiffest and most stable; more brittle |
| ABS-FR | Flame-retardant for electrical parts |
| PC-ABS | See the PC skill |

## Design rules

- Shrinkage is about 0.6–0.8%: calibrate on the real spool for tight fits
- Round every outside corner that touches the bed, 3 mm or more, to fight lifting
- Keep walls even; thick-to-thin jumps crack
- Clearance per side: 0.2–0.3 mm

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

"Support for ABS" is based on HIPS and dissolves in limonene. Same-material supports work with a 0.2 mm gap.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Corners lift | Chamber too cold | Heat-soak, brim, no draughts, clean plate |
| Cracks between layers | Cooling too fast | Lower the fan, raise the chamber, print hotter |
| Warped after removal | Removed hot | Let the closed chamber cool below 50 °C first |

## Finishing

Acetone vapour smoothing and acetone welding work. Ventilate and keep away from flames.

## Brands, colours and SKUs

Read only the catalogue for the brand in question; the files are long.

- [Bambu Lab](references/catalog-bambu-lab.md)
- [Polymaker](references/catalog-polymaker.md)
- [eSUN](references/catalog-esun.md)
- [SUNLU](references/catalog-sunlu.md)
- [Overture](references/catalog-overture.md)
- [Elegoo](references/catalog-elegoo.md)

Each catalogue shows its snapshot date. Before someone buys, confirm the colour, SKU and stock on the maker's store. If a brand or product is missing, say so and look it up; never guess a SKU.

## Sources

- P1S and P2S ratings: sources in `p1s-expert` and `p2s-expert`
- [Bambu Lab filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [Bambu filament comparison](https://3dp6.com/materials/bambu-lab-filament-comparison)
- [Bambu ABS/ASA/PC guide](https://wiki.bambulab.com/en/filament/abs_asa_pc)
- [P3C buyer's guide](https://eolasprints.com/en-us/blogs/advanced-3d-printing/bambu-lab-p3c-buyers-guide)
- Rows without a source above are general FDM practice: treat them as starting points.
