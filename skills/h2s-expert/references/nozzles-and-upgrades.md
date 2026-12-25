# H2S nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the H2S and what it changes.

## Nozzles

| Type | Sizes | Material | Notes |
|---|---|---|---|
| Standard | 0.2 mm | Stainless steel | Fine detail in plain PLA or PETG; no filled filament |
| Standard | 0.4, 0.6, 0.8 mm | Hardened steel | 0.4 is fitted at the factory |
| High flow | 0.4, 0.6, 0.8 mm | Hardened steel | No 0.2 mm version |
| Tungsten carbide | 0.4, 0.6, 0.8 mm, standard and high flow | Tungsten carbide | Longest life; for constant fibre use |

This family is shared with the H2D, the left side of the H2C, the P2S and the X2D. On the H2S it may use its full 350 °C. Hotends from the A, P1 and X1 series do not belong here.

Bambu's figures, in mm³/s:

| Nozzle | PLA Basic | PLA Matte | PETG HF | ABS test |
|---|---|---|---|---|
| 0.4 standard | 24 | 28 | 24 | 40 |
| 0.4 high flow | 40 | 48 | 32 | 65 |
| 0.6 and 0.8 high flow | 40 | 40 | 40 | – |

High flow pays off on large, simple parts, which is what this printer is for. Small or detailed parts gain little.

**Trap:** Bambu does not recommend the 0.4 mm high-flow nozzle for fibre-filled filament, although it is hardened. For fibre use 0.6 mm.

Firmware 01.03.00.00 also added support for E3D's high-flow hotend. Confirm the H2S version on the store page before buying.

After a change: seat the clip fully, set size and flow type, and recalibrate. A clip that is not closed causes homing faults and scraping.

## Upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| Vision Encoder plate | Camera-based motion calibration, to under 50 µm by Bambu's figure. Repeat it about every two weeks | Long accurate parts, hole spacing over 200 mm |
| AMS HT | Dries up to 85 °C, single spool | Nylon, PC, soluble support |
| TPU Feed Assist Module | Powered push for soft TPU from an external source. Housing is self-printed | TPU parts and gaskets |
| Cutting Upgrade Kit | Knife and pen for paper, vinyl and card | Labels, stencils, mixed products |
| Laser Upgrade Kit, 10 W | Engraves and cuts thin material. Needs safety windows, air pump and fume handling | Mixed-material products. **40 W is not supported on the H2S** |
| Vortek Upgrade Kit | Turns it into an H2C. Complex and expensive; not advised for laser models | Rarely: compare with buying an H2C |
| Outside venting | Moves fumes out. Tight bends reduce the airflow | ABS and ASA indoors, and any laser use |
| Riser or shelf for AMS units | Space | Must not cover the top vent; nothing in PLA near the chamber |

Plates are 350 × 320 mm, textured or smooth PEI from Bambu. Plates for 256 mm printers do not fit.

**Laser safety:** never design a workflow that leaves a running laser unattended, and do not suggest PVC or unknown plastics for laser cutting.

## Worth it?

1. 0.6 mm hardened, standard or high flow, for most functional parts
2. AMS HT or a real dryer, if nylon, PC or fibre is planned
3. Vision Encoder for long accurate parts
4. Tungsten carbide for constant fibre use

## Sources

- [Firmware status by printer](https://bambuhub.net/bambu-firmware-tracker)
- [nozzle guide by printer](https://makerparts3d.com/blogs/resources/bambu-lab-nozzle-guide), [standard and high-flow hotends](https://www.createeducation.com/marketplace/bambu-hotend-h2-p2s-x2d/), [flow figures](https://shop3duniverse.com/products/bambu-lab-high-flow-hotend-h2-p2s-series), [tungsten carbide](https://us.store.bambulab.com/products/tungsten-carbide-nozzle-h2-p2s), [Bambu fibre guide](https://wiki.bambulab.com/en/filament/petcf_ppacf)
- [H2 series upgrades](https://printer-hub.com/posts/bambu-lab-h2-series-best-mods), [Bambu H2S FAQ](https://wiki.bambulab.com/en/h2/manual/h2s-faq), [H2S laser upgrade](https://wiki.bambulab.com/en/h2s/manual/laser-upgrade-kit), [Vortek kit limits](https://us.store.bambulab.com/products/vortek-upgrade-kit), [parts compatibility](https://makerparts3d.com/blogs/resources/bambu-lab-series-parts-compatibility-guide)
- Last checked 26 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying. "Worth it" is judgement, not specification.
