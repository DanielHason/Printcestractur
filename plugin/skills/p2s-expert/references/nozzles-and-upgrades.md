# P2S nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the P2S and what it changes.

## Nozzles

| Type | Sizes | Material | Notes |
|---|---|---|---|
| Standard | 0.2 mm | Stainless steel | Fine detail in plain PLA or PETG; no filled filament |
| Standard | 0.4, 0.6, 0.8 mm | Hardened steel | 0.4 is fitted at the factory |
| High flow | 0.4, 0.6, 0.8 mm | Hardened steel | No 0.2 mm version |
| Tungsten carbide | 0.4, 0.6, 0.8 mm, standard and high flow | Tungsten carbide | Longest life; for constant fibre use |

The P2S shares this family with the X2D, H2D, H2S and the left side of the H2C. Hotends from the P1S, X1C and A1 do not fit. The clip-in hotend makes size changes quick, so a second size is practical here.

Bambu's maximum flow figures for this family, in mm³/s:

| Nozzle | PLA Basic | PLA Matte | PETG HF |
|---|---|---|---|
| 0.4 standard | 24 | 28 | 24 |
| 0.4 high flow | 40 | 48 | 32 |
| 0.6 and 0.8 high flow | 40 | 40 | 40 |

High flow pays off on large, simple parts. Small or detailed parts are limited by cooling and corners, so they gain little.

**Trap:** the 0.4 mm high-flow nozzle is hardened, yet Bambu does not recommend it for fibre-filled filament. For fibre use 0.6 or 0.8 mm high flow, or a standard hardened nozzle.

These hotends are rated to 350 °C, but the printer still stops at 300 °C. A better nozzle does not unlock PPS.

E3D's ObXiDian 500 is sold by third parties for this family. P2S firmware 01.03.00.00 added support for E3D's high-flow hotend. Bambu Studio 2.8.2 or later has the profile, for 0.4 and 0.6 mm only. Confirm the P2S version before buying.

After a change: set size and flow type on the printer and in the slicer, then run flow calibration.

## Upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| P2S filament buffer | Required for any AMS. Included only in the Combo | Any AMS job on a standalone P2S |
| AMS 2 Pro | Four slots and drying | Multi-colour, PETG |
| AMS HT | Hot drying, single spool | Nylon, PC, PET-CF |
| TPU Feed Assist Module | Powered push for TPU 85A and harder. Housing is self-printed. Bypasses the AMS | TPU parts and gaskets |
| Left auxiliary fan | Cooling from the second side | Fast PLA, or overhangs that differ from side to side |
| External exhaust fan kit | Moves fumes out through the back. Older units do best with the updated rear panel | ABS and ASA indoors; allow room behind |
| Smooth, SuperTack or effect plate | Bottom finish and low-temperature grip | The bottom is a visible face |

## Worth it?

1. First choice: a 0.6 mm hardened hotend for functional and fibre parts
2. For many large parts: a high-flow hotend, 0.6 mm if fibre is also used
3. The buffer, if an AMS is planned for a standalone printer
4. Do not buy: hardened gears or a hardened 0.4 mm nozzle. Both are fitted already

No upgrade adds a heated chamber. For large ABS, PC or nylon parts, split the design or use an X2D.

## Sources

- [Firmware status by printer](https://bambuhub.net/bambu-firmware-tracker)
- [nozzle guide by printer](https://makerparts3d.com/blogs/resources/bambu-lab-nozzle-guide), [standard and high-flow hotends](https://www.createeducation.com/marketplace/bambu-hotend-h2-p2s-x2d/), [flow figures](https://shop3duniverse.com/products/bambu-lab-high-flow-hotend-h2-p2s-series), [tungsten carbide](https://us.store.bambulab.com/products/tungsten-carbide-nozzle-h2-p2s), [fibre limits per nozzle](https://filamentfinders.com/guides/nozzle-sizes-explained/)
- [P2S hotend options](https://bambureviews.com/posts/bambu-lab-p2s-specs/), [third-party hotend](https://www.dekoelectronics.com/en/blogs/inspirations/best-nozzle-for-bambu-lab-p2s-and-x2d), [P2S accessories](https://us.store.bambulab.com/collections/accessories-for-p2s), [fans](https://wiki.bambulab.com/en/filament-acc/acc/fans), [exhaust kit](https://us.store.bambulab.com/products/external-exhaust-fan-kit-p2s), [TPU module](https://www.3djake.com/bambu-lab/tpu-feed-assist-module)
- Last checked 25 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying. "Worth it" is judgement, not specification.
