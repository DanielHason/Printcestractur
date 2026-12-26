# H3C nozzles and upgrades

What each nozzle size means for the design is in the `product-designer` setup reference. This page covers what fits the H3C and what it changes.

## Hotends

| Type | Sizes | Goes on |
|---|---|---|
| Standard, hardened steel | 0.2, 0.4, 0.6, 0.8 mm | Any 1.75 mm PrintTool |
| High flow, hardened steel | 0.4, 0.6, 0.8 mm | Any 1.75 mm PrintTool |
| TPU285 | 0.4, 0.6, 0.8 mm | The 2.85 mm PrintTool only |

- Rated to 350 °C. Shared with the P3C, which limits them to 300 °C. No other printer uses this family.
- The nozzle is part of the hotend. Replace the hotend: three screws, tool cold.
- 1.75 mm and 2.85 mm hotends and tools cannot be mixed. To change filament diameter, change the whole tool.
- Tungsten carbide hotends for this printer were in beta firmware in December 2026. Check their status before buying.
- Today's hotends are all hardened steel, so fibre is safe for the nozzle itself. Use 0.6 mm where possible. On Bambu's other hotends 0.4 mm high flow is not recommended for fibre: assume the same here until Bambu's table says otherwise.

Bambu's maximum flow:

| Hotend | PLA Basic | PETG HF |
|---|---|---|
| Standard 0.4 mm | 24 mm³/s | 24 mm³/s |
| High flow 0.4 mm | 40 mm³/s | 32 mm³/s |
| High flow 0.6 and 0.8 mm | 40 mm³/s | 40 mm³/s |

For 1.75 mm TPU use a standard 0.4 mm or larger hotend. High flow is not recommended for 90A and 85A.

## Mixed sizes in one print

Sizes, and standard with high flow, can be mixed in one print. Two useful starting sets:

| Goal | Tools |
|---|---|
| Fast functional part with a clean face | 0.4 mm for outer walls, 0.6 or 0.8 mm for infill, one tool for support interface |
| Detailed model with lettering | 0.2 mm for text and dials, 0.4 mm for the rest |

- The rules and layer heights are in the `product-designer` setup reference.
- Each size needs its own calibration for each filament.

## Upgrades

| Upgrade | What it changes | Matters for the design when |
|---|---|---|
| Extra 1.75 mm PrintTool | Nine rigid filaments instead of eight | Nine colours |
| Extra 2.85 mm PrintTool | A second soft filament | Two hardnesses or colours of soft TPU |
| Buffer for External AMS | Up to four more AMS units through tool 1, 24 filaments, with purging | More than nine colours |
| CraftTools | Cutting, drawing, debossing and foil | Stickers, card, leather, marked surfaces |
| AMS HT or a separate dryer | Drying beyond the two built-in slots. An AMS 2 Pro needs its own power adapter here | Several damp-sensitive filaments |
| Vision Encoder plate, the same one as the H2C | Motion calibration | Long accurate parts |
| Outside venting or air purifier | Fewer fumes | ABS and ASA indoors |
| Low stand | Reach the spools on top | The printer would stand on a normal table |

**No laser:** the H3C supports cutting and drawing only. The TPU Feed Assist Module is not needed here.

**Plates:** use H3C plates. Bambu does not recommend H2C or A2L plates, which leave about 2 mm to the tool rack.

## Worth it?

1. Two or three 0.6 mm hotends, for functional parts with fibre or thick infill
2. One 0.2 mm hotend, for lettering
3. An extra 1.75 mm tool, only if nine rigid filaments are really needed
4. Do not buy: extra AMS units expecting the same low waste as the tools

## Sources

- [Firmware status by printer](https://bambuhub.net/bambu-firmware-tracker)
- [High-flow hotends and flow](https://us.store.bambulab.com/products/bambu-high-flow-hotend-h3c-p3c), [standard hotends](https://us.store.bambulab.com/products/bambu-hotend-h3c-p3c), [H3C FAQ](https://wiki.bambulab.com/en/h3c/manual/faq), [Bambu H3C specification](https://bambulab.com/en-us/h3c/specs), [plates, buffer and tools](https://bambuhub.net/printers/h3c), [CraftTools](https://www.matterhackers.com/store/l/bambu-lab-h3c-tool-changer-3d-printer/sk/M3DCK08X), [P3C temperature limit](https://3dprintscout.com/product/bambu-lab-bambu-high-flow-hotend-h3c)
- Last checked 26 December 2026. Accessories change often: confirm fit and stock on the maker's store before buying. "Worth it" is judgement, not specification.
