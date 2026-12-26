# H2C nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the H2C and what it changes.

## Two different hotend families

**Left side:** the normal H2, P2S and X2D family.

| Type | Sizes | Material | Notes |
|---|---|---|---|
| Standard | 0.2 mm | Stainless steel | Fine detail in plain PLA or PETG; no filled filament |
| Standard | 0.4, 0.6, 0.8 mm | Hardened steel | 0.4 is fitted at the factory |
| High flow | 0.4, 0.6, 0.8 mm | Hardened steel | No 0.2 mm version |
| Tungsten carbide | 0.4, 0.6, 0.8 mm, standard and high flow | Tungsten carbide | Longest life; for constant fibre use |

**Right side:** induction hotends made only for this printer. Normal hotends do not fit there, and induction hotends fit nowhere else.

| Induction hotend | Maximum flow (Bambu) |
|---|---|
| 0.2 mm stainless | 2 mm³/s |
| 0.4 mm hardened | 25 mm³/s |
| 0.6 and 0.8 mm hardened | 30 mm³/s |
| 0.4, 0.6 and 0.8 mm high flow, hardened | 40 mm³/s |

- Each induction hotend has a chip that stores its filament. Third-party copies may be refused.
- 0.4 mm high flow is not recommended for fibre-filled filament. Keep a standard hardened one for PLA-CF and PETG-CF.
- Tungsten carbide hotends work on the left side only.
- The sides and all active hotends must match in size for one print, until Bambu's update planned for early 2027.

## Upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| More 0.4 mm induction hotends | Up to seven materials without nozzle purging. The box allows five at 0.4 mm | Six or seven colours |
| Set of 0.6 mm hotends | A whole multi-material print at 0.6 mm | Large functional parts, TPU 85A |
| Filament Track Switch | Any AMS slot can feed either side | Few AMS units, mixed jobs |
| AMS HT | Dries up to 85 °C; good for feeding the left side | Nylon, PC, soluble support |
| TPU Feed Assist Module | Powered push from an external source. Housing is self-printed | TPU parts |
| Vision Encoder plate | Motion calibration to under 50 µm by Bambu's figure, about every two weeks | Long accurate parts |
| Cutting module | Knife and pen | Labels, stencils, mixed products |
| Laser, 10 W or 40 W | Needs the laser version or the upgrade kit, fume handling and supervision | Mixed-material products |
| Outside venting | Moves fumes out | ABS and ASA indoors, any laser use |

**Plates:** 330 × 320 mm, the same as the A2L. Plates for the H2D and H2S do not fit.

## Worth it?

1. Two more 0.4 mm induction hotends, if six or seven colours are the reason for buying the printer
2. 0.6 mm for functional multi-material parts: count how many are needed, because sizes cannot be mixed yet
3. AMS HT for the left side, if engineering filament is planned
4. Do not buy a mixed set of sizes for one print before that update is out

## Sources

- [nozzle guide by printer](https://makerparts3d.com/blogs/resources/bambu-lab-nozzle-guide), [standard and high-flow hotends](https://www.createeducation.com/marketplace/bambu-hotend-h2-p2s-x2d/), [flow figures](https://shop3duniverse.com/products/bambu-lab-high-flow-hotend-h2-p2s-series), [tungsten carbide](https://us.store.bambulab.com/products/tungsten-carbide-nozzle-h2-p2s), [Bambu fibre guide](https://wiki.bambulab.com/en/filament/petcf_ppacf)
- [Induction hotend flow and limits](https://ultimate3dprintingstore.com/products/bambu-lab-induction-hotend-h2c), [box contents](https://bambulab.com/en-us/support/buying-guide?page=3), [plates and hotends](https://bambuhub.net/printers/h2c), [H2 series upgrades](https://printer-hub.com/posts/bambu-lab-h2-series-best-mods), [parts compatibility](https://makerparts3d.com/blogs/resources/bambu-lab-series-parts-compatibility-guide)
- Last checked 26 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying. "Worth it" is judgement, not specification.
