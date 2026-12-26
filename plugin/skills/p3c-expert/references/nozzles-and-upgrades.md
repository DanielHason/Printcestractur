# P3C nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the P3C and what it changes.

## Hotends

| Type | Sizes | Goes on |
|---|---|---|
| Standard, hardened steel | 0.2, 0.4, 0.6, 0.8 mm | Any 1.75 mm PrintTool |
| High flow | 0.4, 0.6, 0.8 mm | Any 1.75 mm PrintTool |
| For 2.85 mm TPU | 0.4 mm on the P3C | Its own 2.85 mm PrintTool |

- The box has five tools with 0.4 mm hardened hotends. Other sizes cost extra.
- To change size, replace the hotend, not the tool: three screws, less than a minute by Bambu's figure. Generic nozzle tips do not fit.
- This family is shared with the H3C only. Hotends from the P1S, P2S, X2D and A1 do not fit.
- Bambu lists 40 mm³/s for the 0.6 and 0.8 mm high-flow hotends with PLA. One European shop listed high-flow stock only from January 2027, so check availability.
- For fibre use 0.6 mm where possible. On Bambu's other hotends the 0.4 mm high-flow version is not recommended for fibre: assume the same here until Bambu's table says otherwise.

## Mixed sizes are a real feature here

Bambu advertises 0.2, 0.4, 0.6 and 0.8 mm in one print. Use it on purpose:

| Tool | Job |
|---|---|
| 0.2 mm | Small text, dials, fine faces |
| 0.4 mm | Visible walls and mating surfaces |
| 0.6 or 0.8 mm | Infill and thick hidden areas |
| 2.85 mm TPU | Soft grips, seals and hinges |

The rules and layer heights are in the `product-designer` setup reference. Each size needs its own calibration for each filament. Run an alignment test before a part that depends on two tools meeting exactly.

## Upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| PrintTools 6 and 7 | Two more materials or sizes without swaps | More than five filaments or sizes |
| 2.85 mm TPU PrintTool | TPU down to 75A, fed by the bypass | Soft parts, or soft and hard in one piece |
| CraftTools | Cut, draw and deboss | Stickers, card, leather, marked surfaces |
| Dryer Module | Dries two AMS slots at up to 75 °C; own power supply | PETG, TPU, nylon |
| Buffer plus an older AMS | More colours through tool 1, with purging | More than seven colours |
| E1 air purifier | Filters fumes | ABS and ASA indoors |

Some bundles include all seven tools or the TPU tool, so ask which bundle it is. Every optional tool occupies one of the seven slots.

No upgrade adds a heated chamber.

## Sources

- [P3C page](https://bambulab.com/en-us/p3c), [what is included](https://www.antonmansson.com/3d-printing-blog/bambu-lab-h3c-p3c-x2d-pro-s1-scanner), [standard hotends](https://us.store.bambulab.com/products/bambu-hotend-h3c-p3c), [high-flow hotends](https://us.store.bambulab.com/products/bambu-high-flow-hotend-h3c-p3c), [swap and sizes](https://tinkeratlas.com/site-posts/bambu-lab-p3c), [hotend rules from the H3C FAQ](https://wiki.bambulab.com/en/h3c/manual/faq), [shop stock](https://www.3djake.com/bambu-lab/high-flow-hotend-h3c-p3c?sai=48807)
- Last checked 25 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying.
