# P1S nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the P1S and what it changes.

## Bambu hotends

| Size | Material | Use |
|---|---|---|
| 0.2 mm | Stainless steel only | Fine detail in plain PLA or PETG |
| 0.4 mm | Stainless steel, fitted at the factory | Unfilled filament |
| 0.4 mm | Hardened steel | Also Bambu PLA-CF and PETG-CF |
| 0.6 mm | Hardened steel | Functional parts; other fibre grades |
| 0.8 mm | Hardened steel | Large, rough parts |

The bare hotend swaps between P1P, P1S and X1C; the complete assembly with fan and heater does not. Hotends from the P2S, X2D, H2 and A1 do not fit. The printer limit stays 300 °C, whatever the part is rated for.

**Hardened means two parts:** hotend and extruder gears. Bambu sells them together as a Hardened Steel Upgrade Combo. Ask about both, because owners often change only the nozzle.

## High flow

Bambu does not list its own high-flow hotend for the P1S. The established choice is E3D's High Flow ObXidian, made with Bambu, in 0.4 and 0.6 mm. One published table, in mm³/s:

| Filament | Stock 0.4 | ObXiDian 500 0.4 | Stock 0.6 | ObXiDian 500 0.6 |
|---|---|---|---|---|
| PLA | 18 | 29 | 21 | 36 |
| PETG | 20 | 32 | 26 | 42 |
| ASA | 21 | 35 | 24 | 34 |

- Select the high-flow nozzle in the slicer or raise the filament's maximum flow. Without that, nothing prints faster.
- E3D also offers DiamondBack for heavy abrasive use.
- The BIQU Panda Revo allows cold, tool-free nozzle changes. One comparison test was not impressed with its strength results.

## Other upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| Lid riser or hinge | Vents the chamber for PLA without removing the glass | Long PLA prints; anything mounted on top |
| AMS 2 Pro or AMS HT | Drying. Needs firmware 01.08.00.00 or later | PETG, nylon, soluble support |
| TPU Feed Assist Module | Powered push for TPU 85A and harder. Housing is self-printed. Bypasses the AMS | TPU parts and gaskets |
| Smooth, SuperTack or effect plate | Bottom finish and low-temperature grip | The bottom is a visible face |
| Stronger part cooling | Better PLA overhangs; reports are mixed | Not a reason to design steeper overhangs |
| Add-on chamber heater | Warmer chamber, with risk to electronics, plastics and hotend | Do not recommend. Split the part or use an X2D |

Third-party screens and boards can stop working after a firmware update. Check the current firmware before suggesting one.

## Worth it?

1. Fibre planned: the hardened combo, before the first spool
2. Many large parts: 0.6 mm first, high flow second
3. Mostly PLA: a lid riser, which costs only filament
4. If the list approaches the price gap to a P2S, say so

## Sources

- [Nozzle guide by printer](https://makerparts3d.com/blogs/resources/bambu-lab-nozzle-guide), [hardened and stainless compared](https://nozzlenotes.com/articles/printers/hardened-steel-vs-stainless-steel-nozzle-bambu), [upgrade overview with flow table](https://printer-hub.com/posts/bambu-lab-p1s-best-mods), [E3D range](https://e3d-online.com/collections/p1p-p1s-upgrades), [hotend comparison](https://www.call-3d.com/blogs/in-depth-comparisons-call3d-printlab/bambu-x1-p1-hotend-comparison-biqu-panda-revo-vs-phaetus-conch-vs-e3d-hf-obxidian), [TPU module](https://www.3djake.com/bambu-lab/tpu-feed-assist-module)
- Last checked 25 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying. "Worth it" is judgement, not specification.
