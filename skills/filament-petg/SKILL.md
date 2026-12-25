---
name: filament-petg
description: PETG in every form - Basic, HF and high-speed, Matte, Translucent, PETG-CF, PETG-GF, V0 flame-retardant, plus PCTG and CPE. Use whenever someone picks, buys, prints or troubleshoots PETG, asks for a PETG colour or SKU, or needs a tough functional part that PLA cannot handle.
---

# PETG

The default for functional parts: tougher and more heat-resistant than PLA, with little warping. Damp spools and an over-squashed first layer cause most failures.

## Choose it for

- Brackets, enclosures, organisers, drawers and parts that flex slightly
- Indoor and sheltered outdoor parts
- Parts in contact with water

## Choose something else for

- Parts that sit above a 65 °C heated chamber: PETG HF deflects at 62–69 °C and Basic at about 71 °C. Use ASA or ABS
- Fine text and very sharp overhangs, where PLA looks better
- Long-term full sun, where ASA is better

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Ideal | Chamber 35–50 °C is plenty. Do not run full chamber heat |
| X2D auxiliary nozzle | Interface only | Printable but not recommended for the model itself; works as the interface under PLA. PETG-CF is "print with caution" |
| P3C | Ideal | Matte PETG supports came off cleanly in independent testing |
| P1S | Ideal | Closed is fine in a cool room. CF and GF need the hardened hotend and gears |
| P2S | Good to ideal | Runs in heating mode, which can weaken overhangs; the P2S skill has the fixes |
| A1 | Ideal | Keep out of draughts; slower than PLA. Dry it, since AMS lite is open |
| A1 mini | Good | Bed at 70–80 °C; clean plate and a brim in a cold room |
| A2L | Good | Large flat parts can lift: brim, approved adhesive, rounded corners. PETG-CF needs a hardened nozzle |
| X1C | Ideal | Closed is fine in a cool room. CF and GF run on the stock nozzle |
| H2S | Ideal | No chamber heat. CF and GF run on the stock nozzle |
| H2C | Ideal | Good partner for PLA as support interface. CF not on a 0.4 mm high-flow hotend |
| H2D | Ideal | No chamber heat. Works as support interface under PLA, and the reverse |
| H3C | Ideal | One tool each for PETG and PLA gives clean supports |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 230–260 °C (CF 240–270) |
| Bed | 65–75 °C on textured PEI. Smooth plates need glue as a release layer |
| Drying | 65 °C for 8 h. Do it before any large or cosmetic print |
| Longest bridge | About 30 mm for PETG HF |
| Nozzle material | Any for plain; hardened steel for CF and GF |

## Sub-types

| Type | What changes |
|---|---|
| Basic | Strong general-purpose grade; Bambu's current default. Its 2026 formula differs from older spools, so retune before reusing an old profile |
| HF / HS / Rapid | Higher flow, best for large parts. Bambu has discontinued PETG HF and names its reformulated PETG Basic as the successor; other brands still sell high-speed PETG |
| Matte | Hides layers; the best-looking PETG |
| Translucent | Print slow, hot and with few walls for clarity; its flow limit is low (about 6 mm³/s) |
| PETG-CF / GF | Stiffer, matte and more stable; less impact-tough. Needs a hardened nozzle |
| PCTG / CPE | Tougher and clearer than PETG with similar printing |
| V0 | Flame-retardant, for electrical housings. Check the certificate thickness on the data sheet |
| Metal-filled (magnetite, tungsten) | Heavy and special-purpose |

## Design rules

- Minimum wall 1.2 mm; 2–3 mm for structure
- Clearance per side: 0.2 mm push fit, 0.3 mm for long slides, 0.5–0.6 mm for drawers
- Snap fits: stay under about 3% strain
- For sag, use 1,000 MPa stiffness for a part with 4 walls and 15–20% infill (solid PETG HF is 1,810 MPa in-layer and 1,540 across layers)
- Creep: expect long-term sag of about three times the instant value

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

PLA makes a clean interface under PETG. Same-material supports need a gap of about 0.2 mm. PVA does not suit PETG; use BVOH for soluble supports.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Strings and blobs | Damp | Dry at 65 °C for 8 h, then reduce temperature |
| Stuck to a smooth plate or chips it | Bond too strong | Use textured PEI or a glue layer; let the plate cool fully |
| Nozzle drags plastic | First layer too squashed | Raise Z slightly and slow the first layer |
| Weak layers | Too much fan | Reduce the fan to 30–50% except on bridges |

## Finishing

Hard to sand; heat-set inserts hold well (about 220–240 °C). Not solvent-smoothable at home.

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
- [Bambu PETG HF data sheet](https://store.bblcdn.com/3a230e260a3a47c2b0db0156e07eef91.pdf)
- [Bambu store notice on PETG HF](https://us.store.bambulab.com/collections/bambu-lab-3d-printer-filament/products/petg-hf?variant=42735939715208)
- [X2D filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- [P3C review](https://www.tomshardware.com/3d-printing/bambu-lab-p3c-review)
- Rows without a source above are general FDM practice: treat them as starting points.
