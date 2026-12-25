# A1 mini upkeep and faults

## Maintenance

| When | What |
|---|---|
| At first setup | Oil the Y rails fully: the factory applies only a little |
| Weekly | Wash the plate with dish soap; clear dust from fans and extruder |
| Monthly | Clean and **oil** the X, Y **and Z** rails; clean around the hotend |
| Every 3 months | **Grease** the single Z lead screw; oil the X idler pulley |
| By use | Inspect the cutter every 3–5 spools, and the tubes for wear |

The mini differs from the A1 in two ways: it has a Z rail that needs oil every month, and only one lead screw. **Never put grease on the X rail.**

## Safety

- The 2024 heatbed cable recall concerned the full-size A1. Published notices state that the mini was not part of it.
- Keep the bed cable free, and never let it rub or bend sharply.
- Stop at once for burning smells, melted plastic or a damaged cable: unplug the printer and contact Bambu.

## Faults typical of this printer

| Fault | Check first |
|---|---|
| Model "outside the plate" | It was made for 256 mm: split it or lay it diagonally |
| PETG lifts in a cold room | Clean plate, bed at 80 °C, brim, no draughts |
| ABS or ASA preset refused, or parts fall off | The bed stops at 80 °C: change material or printer |
| Layer shift on tall parts | Height against base, slower travel, clean and oiled rails |
| Strings from AMS lite | Damp spool: dry it and store it closed |
| Update fails | Versions below 01.08.01.00 need that version installed first |

For anything else use `print-doctor`.

## Sources

- [Bambu A1 mini maintenance](https://wiki.bambulab.com/en/a1-mini/maintenance/period-maintenance), [first setup and intervals](https://3dpen.eu/product/bambu-lab-a1-mini/), [recall scope](https://www.tomshardware.com/3d-printing/bambu-lab-issues-a1-printer-heat-bed-recall-heres-how-to-get-a-free-replacement-part), [firmware notes](https://bambuhub.net/printers/a1-mini)
- The fault table is practice, except the bed limit and firmware note.
