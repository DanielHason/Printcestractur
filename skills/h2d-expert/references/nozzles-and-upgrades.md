# H2D nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the H2D and what it changes.

## Nozzles

| Type | Sizes | Material | Notes |
|---|---|---|---|
| Standard | 0.2 mm | Stainless steel | Fine detail in plain PLA or PETG; no filled filament |
| Standard | 0.4, 0.6, 0.8 mm | Hardened steel | 0.4 is fitted at the factory |
| High flow | 0.4, 0.6, 0.8 mm | Hardened steel | No 0.2 mm version |
| Tungsten carbide | 0.4, 0.6, 0.8 mm, standard and high flow | Tungsten carbide | Longest life; for constant fibre use |

This family is shared with the H2S, the left side of the H2C, the P2S and the X2D. On the H2D it may use its full 350 °C. Hotends from the A, P1 and X1 series do not belong here.

Bambu's figures, in mm³/s:

| Nozzle | PLA Basic | PLA Matte | PETG HF | ABS test |
|---|---|---|---|---|
| 0.4 standard | 24 | 28 | 24 | 40 |
| 0.4 high flow | 40 | 48 | 32 | 65 |
| 0.6 and 0.8 high flow | 40 | 40 | 40 | – |

High flow pays off on large, simple parts, which is what this printer is for. Small or detailed parts gain little.

**Trap:** Bambu does not recommend the 0.4 mm high-flow nozzle for fibre-filled filament, although it is hardened. For fibre use 0.6 mm.

- **Two ways to equip it.** A matching pair suits two materials or colours at the same detail. Two different sizes, for example 0.2 or 0.4 with 0.6 mm, suit fine details on a fast body.
- Mixed sizes need Bambu Studio 2.9.2 or later. Earlier versions slice for one size on both sides. The rules and layer heights are in the `product-designer` setup reference. Keep to a matching pair for tight schedules until it is proven on the user's printer.
- For a matching pair, Bambu's store also asks for the same flow type on both sides.
- With 0.2 mm, Bambu disabled PLA Glow and PVA, because they clog.
- E3D's high-flow hotend is supported, in 0.4 and 0.6 mm only.
- After a change: set both sides, then run nozzle offset and flow calibration.

## TPU options

| Option | Good for | Limits |
|---|---|---|
| Standard 0.6 or 0.8 mm hotend | 85A to 95A | 85A on the right only |
| Standard 0.4 mm hotend | 90A and 95A | Not for 85A |
| TPU Feed Assist Module | Soft TPU from an external source | Mount it on the right to keep two-nozzle printing. Housing is self-printed |
| H2D TPU High-Flow Kit | Frequent soft TPU | **Flexible filament only**, right side only, no cutter, so no automatic filament change there. Fits the H2D and H2D Pro only |

The normal high-flow hotend is a different part. Bambu accepts it for TPU 95A HF, and advises against it for 90A and 85A.

## Upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| Filament Track Switch | Any AMS slot can feed either nozzle | One or two AMS units, mixed jobs |
| AMS HT | Dries up to 85 °C, single spool | Nylon, PC, soluble support |
| Vision Encoder plate | Motion calibration to under 50 µm by Bambu's figure, about every two weeks, at room temperature | Long accurate parts, hole spacing over 200 mm |
| Toolhead Enhanced Cooling Fan | Stronger toolhead cooling, standard on the H2D Pro and H2C | Long hot prints |
| Cutting Upgrade Kit | Knife and pen. Cuts about 300 × 285 mm | Labels, stencils, mixed products |
| Laser, 10 W or 40 W | Needs the laser version or the upgrade kit, fume handling and supervision | Mixed-material products |
| Vortek Upgrade Kit | Turns it into an H2C. Complex and expensive | Compare with buying an H2C |
| Outside venting | Moves fumes out | ABS and ASA indoors, any laser use |

Plates are 350 × 320 mm, textured or smooth PEI from Bambu. Plates for the H2C, A2L and 256 mm printers do not fit.

## Worth it?

1. A 0.6 mm hardened hotend for functional parts: one to pair with the 0.4 mm, two for two-material parts at 0.6 mm
2. AMS HT or a real dryer, if nylon, PC or soluble support is planned
3. Filament Track Switch, if one AMS must serve both sides
4. The TPU kit only for frequent soft TPU, since it blocks the right side for everything else

## Sources

- Bambu Studio [2.8.2](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-8-2-60), [2.2.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-2-0)
- [nozzle guide by printer](https://makerparts3d.com/blogs/resources/bambu-lab-nozzle-guide), [standard and high-flow hotends](https://www.createeducation.com/marketplace/bambu-hotend-h2-p2s-x2d/), [flow figures](https://shop3duniverse.com/products/bambu-lab-high-flow-hotend-h2-p2s-series), [tungsten carbide](https://us.store.bambulab.com/products/tungsten-carbide-nozzle-h2-p2s), [Bambu fibre guide](https://wiki.bambulab.com/en/filament/petcf_ppacf)
- [TPU High-Flow Kit](https://wiki.bambulab.com/en/h2d/manual/tpu-high-flow-hotend), [TPU sides and nozzles](https://wiki.bambulab.com/en/h2/h2d-tpu-printing-guide), [mixed sizes](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-9-2), [H2 series upgrades](https://printer-hub.com/posts/bambu-lab-h2-series-best-mods), [pairing note](https://asia.store.bambulab.com/collections/bambu-hotends/products/bambu-high-flow-hotend-h2d), [parts compatibility](https://makerparts3d.com/blogs/resources/bambu-lab-series-parts-compatibility-guide), [Bambu H2D specification](https://bambulab.com/en-us/h2d/tech-specs)
- Last checked 26 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying. "Worth it" is judgement, not specification.
