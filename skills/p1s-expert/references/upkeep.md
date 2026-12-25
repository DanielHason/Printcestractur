# P1S upkeep, upgrades and faults

## Maintenance

| When | What |
|---|---|
| Weekly | Wash the plate with dish soap; empty the waste; check the nozzle wiper, fans and tubes |
| Monthly | Wipe the X carbon rods with isopropyl alcohol; check Y and Z rods, belts and connectors; calibrate |
| Every 3 months | Clean and thinly grease the three Z lead screws; thin oil film on the steel Y and Z rods |
| Filter | Every 3 months, or about 1,440 print hours; sooner with a lot of ABS or ASA |
| By use | Inspect the cutter blade every 3–5 spools, after 1–2 with fibre; inspect tubes after about 10 spools, 5 with abrasives |

**Never oil or grease the carbon rods.** They run dry. Oil causes drag and is hard to remove. Do not over-clean them either: the film they leave is part of how they slide.

This differs from the P2S and X2D, which have steel rods that do need oil. Do not mix up the instructions.

## Upgrades worth their price

1. Hardened hotend and extruder gears, if filled filament is planned
2. A second plate: smooth PEI for glossy undersides
3. A dry box or AMS 2 Pro, if PETG, TPU or nylon is common
4. A lid riser that lets PLA print without removing the glass

Riser and lid accessories: the P1S uses the same top glass as the X1C, not the one from the P2S or X2D. Check with `measure-and-fit` before reusing a design.

P2S belts, screen and mainboard do not fit, and a P1S cannot be converted into a P2S.

## Faults typical of this printer

| Fault | Check first |
|---|---|
| PLA clogs after an hour or more | Lid closed; open it and clear the hotend |
| ABS or ASA corner lifts | Soak time, clean plate, brim, auxiliary fan off, then part size |
| Only one side warps | Auxiliary fan or a draught from the door |
| "Outside the plate" on a part that seems to fit | The front-left corner or the 250 mm height |
| Rough or thin walls after using fibre | Worn stainless nozzle or gears |
| Grinding, weak feeding | Dirty gears, worn cutter, tube wear, damp spool |
| Ripples on walls | Dirty carbon rods, belt tension, wobbly table |
| Firmware will not update | Versions below 01.09.01.00 need that version installed offline first |

For anything else use `print-doctor`.

## Watching prints

The camera records 1280 × 720 at about one frame every two seconds. It shows whether a print is still on the bed, not fine detail. Watch the first layers in person.

## Sources

- [Maintenance schedule](https://bambuhub.net/tools/maintenance), [maintenance steps](https://3dprinterreparatie.nl/maintenance-guides/p1s/), [P1S specs and known issues](https://bambuhub.net/printers/p1s), [Bambu P1 FAQ](https://wiki.bambulab.com/en/p1/manual/faq), [Bambu P2S FAQ](https://wiki.bambulab.com/en/p2s/manual/p2s-faq)
- The fault table is practice, except the plate limits and firmware note.
