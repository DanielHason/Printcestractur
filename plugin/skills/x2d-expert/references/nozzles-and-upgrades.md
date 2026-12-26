# X2D nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the X2D and what it changes.

## Nozzles

| Type | Sizes | Material | Notes |
|---|---|---|---|
| Standard | 0.2 mm | Stainless steel | Fine detail in plain PLA or PETG; no filled filament |
| Standard | 0.4, 0.6, 0.8 mm | Hardened steel | 0.4 is fitted at the factory |
| High flow | 0.4, 0.6, 0.8 mm | Hardened steel | No 0.2 mm version |
| Tungsten carbide | 0.4, 0.6, 0.8 mm, standard and high flow | Tungsten carbide | Longest life; for constant fibre use |

They fit both sides of the X2D, and are shared with the P2S, H2D, H2S and the left side of the H2C. Hotends from the P1S, X1C and A1 do not fit.

Bambu's maximum flow figures for this family, in mm³/s:

| Nozzle | PLA Basic | PLA Matte | PETG HF |
|---|---|---|---|
| 0.4 standard | 24 | 28 | 24 |
| 0.4 high flow | 40 | 48 | 32 |
| 0.6 and 0.8 high flow | 40 | 40 | 40 |

E3D's high-flow hotend is supported in 0.4 and 0.6 mm, from Bambu Studio 2.8.2.

High flow pays off on large, simple parts. Small or detailed parts are limited by cooling and corners, so they gain little.

**Trap:** the 0.4 mm high-flow nozzle is hardened, yet Bambu does not recommend it for fibre-filled filament. For fibre use 0.6 or 0.8 mm high flow, or a standard hardened nozzle.

These hotends are rated to 350 °C, but the printer still stops at 300 °C. A better nozzle does not unlock PPS.

## Rules for two nozzles

- **Same size on both sides.** Bambu Studio supports a two-nozzle print only with matching diameters. For the related H2D, Bambu also asks for the same flow type, so plan matching pairs.
- **Changing to 0.6 mm means two hotends** if the job uses both sides. Ask how many the user owns.
- **Mixed sizes are coming, not here.** The H2D got them in Bambu Studio 2.9.2. For the X2D Bambu estimated February 2027, or March 2027 with a Filament Track Switch. OrcaSlicer 2.5 already allows it without Bambu's support, and early users reported wipe-tower and calibration problems. Do not base a design on it unless the user already prints that way.
- **PET-CF and PPA-CF:** main nozzle only.
- After any change: set size and flow type on the printer and in the slicer, then recalibrate flow.

## Upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| Filament Track Switch | Any AMS slot can feed either nozzle, so one AMS serves both. It unloads and reloads to switch | One AMS and a two-material part |
| AMS HT | Dries hot, single spool. Popular for feeding the auxiliary side | Nylon, PC, PET-CF or soluble support |
| TPU Feed Assist Module | Powered push for TPU 85A and harder from a remote dry box. Housing is self-printed. Not for the auxiliary extruder | TPU parts and gaskets |
| Second AMS 2 Pro | More colours, drying | More than four filaments |
| Engineering, smooth, SuperTack or effect plate | Grip and bottom finish | The bottom is a visible face, or nylon and PC |
| External exhaust fan | Moves fumes out. Listed in the X2D box, so ask before suggesting it | ABS and ASA indoors; allow room behind |

A cover, shelf or riser must leave space for whatever is fitted: exhaust hose, extra AMS, spool holder and tubes.

## Worth it?

1. First choice for functional parts: a 0.6 mm pair in hardened steel
2. For many large PLA or PETG parts: a high-flow pair
3. For constant fibre: tungsten carbide on the main side
4. Do not buy: chamber heaters or hardened gears. The X2D has what is needed

## Sources

- [nozzle guide by printer](https://makerparts3d.com/blogs/resources/bambu-lab-nozzle-guide), [standard and high-flow hotends](https://www.createeducation.com/marketplace/bambu-hotend-h2-p2s-x2d/), [flow figures](https://shop3duniverse.com/products/bambu-lab-high-flow-hotend-h2-p2s-series), [tungsten carbide](https://us.store.bambulab.com/products/tungsten-carbide-nozzle-h2-p2s), [fibre limits per nozzle](https://filamentfinders.com/guides/nozzle-sizes-explained/)
- [X2D nozzle rules](https://filamentpicks.com/x2d-nozzle-compatibility/), [mixed-size status](https://3dbite.com/mixed-nozzle-sizes-coming-to-bambu-h2d-h2c-x2d/), [H2D pairing note](https://asia.store.bambulab.com/collections/bambu-hotends/products/bambu-high-flow-hotend-h2d)
- [X2D accessories](https://us.store.bambulab.com/collections/accessories-for-x2d), [box contents](https://wiki.bambulab.com/en/x2d/manual/acc-in-the-box), [Filament Track Switch](https://wiki.bambulab.com/en/general/manual/filament-track-switch), [TPU module limits](https://www.call-3d.com/products/bambu-tpu-feed-assist-module-eliminate-tpu-printing-hassles)
- Last checked 25 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying. "Worth it" is judgement, not specification.
