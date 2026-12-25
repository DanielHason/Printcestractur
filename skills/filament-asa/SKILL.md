---
name: filament-asa
description: ASA in every form - standard, matte, foaming Aero, ASA-CF and ASA-GF. Use whenever someone picks, buys, prints or troubleshoots ASA, asks for an ASA colour or SKU, or needs outdoor, UV-exposed, automotive or above-the-heated-chamber parts.
---

# ASA

ABS that survives sunlight, with a little more heat resistance. The right choice for outdoor parts and for anything mounted on or above a heated printer.

## Choose it for

- Outdoor, garden, marine and automotive parts
- Parts sitting on or above a heated chamber (deflects at about 100 °C)
- Support material under nylon and PET-CF

## Choose something else for

- Rooms without extraction
- Large flat parts without a heated chamber
- Parts that need high clarity or gloss

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Ideal | Heat the chamber to 60–65 °C and soak before large parts |
| X2D auxiliary nozzle | Support pairings only | ASA-CF is listed as "print with caution" |
| P3C | Fair | No chamber heat: keep parts small to medium, use a brim, preheat with the bed |
| P1S | Good | As ABS: closed, soaked, small and medium parts. CF needs hardened parts |
| P2S | Good | Heating mode, bed 90–100 °C. Large flat parts can still lift |
| A1 | Not recommended | Open frame, no warm air: parts lift and split. Bambu does not recommend it |
| A1 mini | No | The bed stops at 80 °C and the frame is open. Bambu does not recommend it |
| A2L | No | The bed stops at 80 °C and the frame is open. Not on Bambu's list for this printer |
| X1C | Good | As ABS: closed and soaked. Large flat parts can still lift |
| H2S | Ideal | 60 °C chamber, brim and soak for full-size parts |
| H2C | Ideal | 60 °C chamber, either side. Useful support under nylon and PET-CF |
| H2D | Ideal | 60–65 °C chamber. Useful support under nylon and PET-CF |
| H3C | Ideal | 60 °C chamber. Support interface on its own tool |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 240–270 °C (CF 250–280) |
| Bed | 90–100 °C (some brands ask up to 110) |
| Drying | 80 °C for 8 h if stringy |
| Fan | 0–30% |
| Nozzle material | Hardened steel for CF and GF |

## Sub-types

| Type | What changes |
|---|---|
| Standard | Default for outdoor use |
| Matte | Hides layers |
| ASA Aero | Foaming and light; for RC and drones. Tune flow by temperature |
| ASA-CF | Stiff, dimensionally stable, matte; more brittle |
| ASA+ | Brand blends with less warping |

## Design rules

- Treat shrinkage like ABS: 0.5–0.7%, calibrated per spool
- Round bed-side corners by 3 mm or more
- Clearance per side: 0.2–0.3 mm; 0.3 on long slides
- Add drain paths and avoid water traps on outdoor parts

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

Supports itself with a 0.2 mm gap. HIPS-based "Support for ABS" also works.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Corners lift | Chamber too cold | Heat-soak, brim, clean plate |
| Layer splits | Fan too high | 0–20% fan, hotter nozzle |
| Strong smell | Normal for ASA | Run filtration and ventilate the room |

## Finishing

Acetone smoothing works, slightly less evenly than on ABS.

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
- [Bambu ABS/ASA/PC guide](https://wiki.bambulab.com/en/filament/abs_asa_pc)
- [X2D auxiliary-nozzle cautions](https://3dprinterlab.net/guides/3d-printer-filament-compatibility-chart-by-printer-model/)
- [Bambu support guide](https://wiki.bambulab.com/en/software/bambu-studio/support)
- Rows without a source above are general FDM practice: treat them as starting points.
