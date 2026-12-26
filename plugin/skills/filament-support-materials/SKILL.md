---
name: "filament-support-materials"
description: "Support and interface filaments - PVA, BVOH, HIPS, Support for PLA, Support for PLA/PETG, Support for ABS, PolyDissolve, PolySupport, and PLA-PETG pairs. Use whenever someone needs clean overhangs, breakaway or soluble supports, asks what to load in the second nozzle, or has supports fused to the part."
---

# Support materials

The right partner material lets supports touch the part with no gap, so undersides come out nearly as smooth as tops.

## Choose it for

- Flat undersides that will be seen or must fit
- Internal channels that you cannot reach (soluble)
- Any dual-nozzle or tool-changer print with overhangs

## Choose something else for

- Whole supports in expensive material: use it for the interface layers only
- Soluble supports in humid rooms without a dry box

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Works | Better kept for the model |
| X2D auxiliary nozzle | Ideal | This is the main purpose of the second nozzle |
| P3C | Ideal | Give the interface its own tool: almost no purge |
| P1S | Works | One nozzle: every interface layer costs two purges. Use it for a few flat undersides |
| P2S | Works | Same single-nozzle purging. PLA and PETG in one job share one airflow mode |
| A1 | Works | Single nozzle: each interface layer purges twice. Dry PVA from a dry box, not the AMS lite |
| A1 mini | Works | Single nozzle: each interface layer purges twice. Keep PVA dry and out of the AMS lite |
| A2L | Works | Single nozzle: each interface layer purges twice. Bambu lists supports for PLA and PETG, and PVA |
| X1C | Works | One nozzle: every interface layer costs two purges. Use it for a few flat undersides |
| H2S | Works | One nozzle: every interface layer costs two purges |
| H2C | Ideal | Interface on one side, model on the other: almost no purge |
| H2D | Ideal | One nozzle for the interface: almost no purge |
| H3C | Ideal | A tool of its own for the interface. PVA and BVOH must stay dry: use a drying slot |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Top Z distance | 0 mm with a true partner material; about 0.2 mm with the same material |
| Top interface spacing | 0 mm |
| Interface layers | 2–3 |
| PVA | 55 °C drying for 8 h, required; feed dry. Bottom Z distance 0 under PLA |
| Support style | Accept Bambu Studio's offer for support materials: hybrid tree, interlaced rectilinear, no bottom interface |
| Interface pattern | Concentric or rectilinear; follow the slicer prompt |

## Sub-types

| Type | What changes |
|---|---|
| PETG under PLA, PLA under PETG | Cheapest good interface; snaps off |
| Support for PLA/PETG | Works with both; store dry |
| Support for PLA | PLA only; not for PLA Aero |
| PVA | Dissolves in water; for PLA. Not for PETG |
| BVOH | Dissolves faster; also suits PETG |
| Support for ABS (HIPS) | Breaks away or dissolves in limonene |
| ASA or ABS under nylon and PET-CF | Bambu's current recommendation; "Support for PA/PET" is reported as discontinued |

## Design rules

- First try to remove the need: 45° chamfers, teardrop holes, bridges under 30 mm, split parts
- Leave a way out for soluble supports: at least two openings
- On the X2D, a two-nozzle print must fit 235.5 × 256 × 256 mm

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

Never pair materials whose temperatures clash. Bambu's H2C guide rules out high-temperature filament (ABS, ASA, PC, nylon, PET, PPA, PPS) together with low-temperature filament (PLA, PETG, TPU, PVA, BVOH). Since version 2.9.1 Bambu Studio only warns. Follow the same rule on every printer with chamber heat. Bambu warns that Support for PLA under ABS, ASA, PC or nylon can clog the nozzle.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Interface peels during print | Damp or poor bond to the base | Dry it, 3 interface layers, slow the first interface layer |
| Rough underside | Gap too large | Set Z to 0 with a partner material |
| Fused to part | Same material at 0 gap | 0.2 mm gap or change material |
| PVA jams | Damp, softened filament | Dry, purge the nozzle, never leave it loaded |

## Finishing

Soak PVA in warm water, changing it often. Handle limonene with gloves and ventilation.

## Brands, colours and SKUs

Read only the catalogue for the brand in question; the files are long.

- [Bambu Lab](references/catalog-bambu-lab.md)
- [Polymaker](references/catalog-polymaker.md)
- [eSUN](references/catalog-esun.md)
- [SUNLU](references/catalog-sunlu.md)

Each catalogue shows its snapshot date. Before someone buys, confirm the colour, SKU and stock on the maker's store. If a brand or product is missing, say so and look it up; never guess a SKU.

## Sources

- Bambu Studio [2.9.1](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-9-1), [2.8.2](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-8-2-60), [2.0.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-0-0)
- [Bambu H2C filament guide](https://wiki.bambulab.com/en/h2c/h2c-filament-printing-guide)
- Printer ratings: sources in each printer skill
- [Bambu Lab filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [Bambu support guide](https://wiki.bambulab.com/en/software/bambu-studio/support)
- [Support pairings](https://bambuhub.net/articles/bambu-studio-supports)
- [PETG interface for PLA](https://omnitechs.nl/en/knowledge-base/support-interface-with-a-second-material)
- [X2D filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- Rows without a source above are general FDM practice: treat them as starting points.
