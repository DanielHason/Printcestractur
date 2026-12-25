---
name: filament-pla
description: PLA in every form - Basic, Matte, Silk, Tough, high-speed, high-temperature, translucent, glow, wood, metal, foaming and PLA-CF. Use whenever someone picks, buys, prints or troubleshoots PLA, asks for a PLA colour or SKU, or designs a decorative part, prototype or indoor fixture that could be PLA.
---

# PLA

The easiest filament to print and the stiffest of the common ones, but it softens early and creeps under constant load.

## Choose it for

- Prototypes, display pieces, jigs, organisers and anything that lives indoors at room temperature
- Sharp detail, text and multi-colour work
- Large flat parts, because it warps very little

## Choose something else for

- Anything near a heated chamber, in a car or in direct sun. PLA Basic deflects at about 57 °C, and that figure is from annealed specimens
- Constant load, such as clips held open, shelves and spring latches: it creeps
- Impact parts, unless you use a tough grade

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Ideal | Use cooling mode. The chamber must stay cool: heat softens PLA in the feed path and causes clogs |
| X2D auxiliary nozzle | Good | Best as a second colour or as the support interface under PETG. Silk is listed as "print with caution" |
| P3C | Ideal | The printer's home ground: many colours with very little purge |
| P1S | Ideal | Remove the lid or open the door; a warm chamber causes clogs. CF, glow and metal grades need hardened parts |
| P2S | Ideal | Cooling mode, door shut below 30 °C room temperature. CF works on the stock nozzle |
| A1 | Ideal | Open air keeps it cool. Bambu PLA-CF needs a hardened nozzle, nothing else |
| A1 mini | Ideal | The best match. Bambu PLA-CF needs a hardened nozzle |
| A2L | Ideal | Safest choice for very large parts. PLA-CF needs a hardened nozzle |
| X1C | Ideal | Remove the lid or open the door; a warm chamber causes clogs. CF, glow and metal grades run on the stock nozzle |
| H2S | Ideal | Cooling mode, door shut. More printer than PLA needs |
| H2C | Ideal | Up to seven colours without nozzle purging. Cooling mode, door shut |
| H2D | Ideal | Cooling mode, door shut. Two colours without purge |
| H3C | Ideal | Eight or nine colours with very little purge. No chamber heat, let warm air out |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 190–230 °C (Silk and CF 210–240) |
| Bed | 45–65 °C on PEI, 35–45 on a cool plate |
| Drying | 50–55 °C for 8 h; optional unless it strings or pops |
| Chamber | Cool and ventilated |
| Nozzle material | Any for plain PLA; hardened steel for CF, glow and metal-filled |

## Sub-types

| Type | What changes |
|---|---|
| Basic / standard | Default choice; widest colour range |
| Matte | Hides layer lines and seams; weaker and more brittle, so keep it for looks |
| Silk / Silk+ | Glossy; weaker layer bonding. Print slower and hotter; poor for loaded parts |
| Tough / PLA+ / PLA Pro | Bends before it breaks; the PLA to choose for snap fits and handles |
| High-speed (HS, Rapid) | Flows faster for the same look; pays off only on large, simple parts |
| High-temperature (HT-PLA) | Gains heat resistance, often after annealing. Check the data sheet for the annealing step and shrinkage |
| PLA-CF / GF | Stiff and matte with a good surface, not tougher. Abrasive |
| Wood, marble, sparkle, glow, metal | Cosmetic. Use a 0.4 mm nozzle or larger; glow and metal wear brass quickly |
| Aero / LW (foaming) | Very light. Foams with temperature, so tune flow per spool; no retraction-heavy models |

## Design rules

- Minimum wall 1.2 mm; 0.8 mm only for non-structural skins
- Clearance per side: 0.15 mm snug, 0.2 mm sliding, 0.3 mm loose
- Snap fits: keep strain under about 2% for standard PLA, 3% for tough grades
- Holes for heat-set inserts work well: set at about 200 °C, slowly

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

PETG makes a clean interface under PLA, and the reverse also works. Dedicated "Support for PLA" and "Support for PLA/PETG" also allow a zero gap.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Clogs or grinding mid-print | Chamber too warm | Open the lid or door, use cooling mode |
| Stringing | Damp filament or too hot | Dry it, then lower the nozzle by 5–10 °C |
| Corners lift | Dirty plate | Wash the plate with dish soap; add a brim |
| Silk splits between layers | Too fast or too cool | Slow the outer wall, raise the nozzle 5–10 °C |

## Finishing

Sands and paints well. Does not acetone-smooth.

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
- [X2D filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- [X2D auxiliary-nozzle cautions](https://3dprinterlab.net/guides/3d-printer-filament-compatibility-chart-by-printer-model/)
- [P3C buyer's guide](https://eolasprints.com/en-us/blogs/advanced-3d-printing/bambu-lab-p3c-buyers-guide)
- Rows without a source above are general FDM practice: treat them as starting points.
