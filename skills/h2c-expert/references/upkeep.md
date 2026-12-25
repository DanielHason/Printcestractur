# H2C upkeep and known issues

## Maintenance

| When | What |
|---|---|
| Weekly | Wash the plate; check socks, wiper pad and prime waste; wipe hotend heatsinks and contacts |
| Monthly | Clean and **oil** the X rail |
| Every 3 months, monthly with long hot or engineering prints | Clean and **oil** the Y and Z rods, **grease** the Z lead screws; clean fans, filter cover and extruder gears |
| Regularly | Cold pull on the induction hotends, and wipe residue with the supplied sponge. Never take one apart |
| When swaps fail | Clean the rack rods, latch and heatsink magnets with isopropyl alcohol and a lint-free cloth |

Oil goes on smooth rods and rails, grease on threaded screws. Follow the printer's reminders when they differ.

## Known issues

| Issue | First steps |
|---|---|
| Hotend not detected during a swap | Filament film or debris on the heatsink, magnet, latch |
| Hotend authentication failed | Reseat it, clean the contacts, restart; then replace it |
| Nozzle offset calibration fails | Clean all nozzles hot, clean the plate, check the sensor cable |
| Induction hotend clogs | Damp filament first, especially nylon and PETG; then a cold pull |
| Extruder overload with TPU | Current firmware, 0.6 mm, slower, straight dry feed |
| Blob around a hotend | Stop, lower the bed, follow Bambu's guide. Do not start a swap |
| Slicer and firmware versions refuse to match | Update both |
| Chosen hotend ignored, or left and right shown swapped, in Bambu Studio | Update to 2.9.2 or later, which fixes both |
| Colours look offset between sides | Nozzle offset calibration, then a small two-colour test |
| Chamber too hot | Free the vents, nothing on top of them, room below 30 °C |

For anything else use `print-doctor`.

## Before a long multi-hotend print

Every hotend clean and in its slot, every filament dry, offset calibration passed, prime tower with free space, and one short test with the same hotends.

## Sources

- [Bambu H2C filament guide](https://wiki.bambulab.com/en/h2c/h2c-filament-printing-guide), [Bambu Studio 2.9.2](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-9-2)
- [Known issues](https://printer-hub.com/posts/bambu-lab-h2c-known-issues), [issue status](https://printstock.io/printers/bambu-lab-h2c), [maintenance schedule](https://bambuhub.net/tools/maintenance)
