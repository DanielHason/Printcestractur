# H3C upkeep and known issues

## Maintenance

| When | What |
|---|---|
| Weekly | Wash the plate; clear the calibration and wiping area behind the bed; check that tubes are not twisted |
| When the printer asks, about monthly | Clean and **oil** the X and Y axes and the smooth Z rods |
| When the printer asks, about every 3 months | **Grease** the Z lead screws; oil the idler pulleys; clean the rack and tool contacts |
| After 1,440 printing hours | Replace the filter |

Bambu gives few fixed intervals for this printer. The monthly and three-month figures are common practice, so the printer's own reminders come first. Never put grease on the X or Y axis.

## Known issues

| Issue | First steps |
|---|---|
| Tool does not return to the rack, or drops | Firmware 01.01.03.00 or later; then free any twisted or tight tube, and clean the dock |
| Tubes tangle in long prints | Route them again without twist, shortest path for the tools used most |
| Offset calibration fails after a hotend change | Clean the nozzle and the sensor behind the bed, seat the hotend, run it by hand |
| Eddy-current sensor errors | Check its cable by Bambu's guide, with the power off |
| Colours do not line up | Nozzle offset calibration, then an alignment test. Swap the tool with a good one to find the cause |
| Clicking near the left motor | Reported by several owners, no confirmed fix: record it and contact Bambu |
| 1.75 mm TPU stops feeding | Free-turning spool, bypass path, dry filament |
| Brittle filament snaps in a tube | Dry it, use the external spool, straightest path |
| Spools hard to change | Lower stand, and load the nine slots before a long job |

For anything else use `print-doctor`.

## Before a long multi-tool print

Every tool seated, tubes free, sizes in the slicer match the tools, damp-sensitive filament dried, prime tower with space around it, and one short test with the same tools.

## Sources

- [Axis lubrication](https://wiki.bambulab.com/en/h3c/maintenance/lubricate-x-y-z-axis), [idler pulleys](https://wiki.bambulab.com/en/h3c/maintenance/idle-gear), [screen guide with maintenance items](https://wiki.bambulab.com/en/h3c/manual/screen-operation-guide), [schedule](https://3dprinterreparatie.nl/maintenance-guides/h3c/)
- [Known bugs and status](https://adriancollier.com/articles/bambu-lab-h3c-every-known-bug-fixed-or-still-open), [owner reports](https://dialedinmaker.com/machines/bambu-lab-h3c), [nozzle cleaning error](https://wiki.bambulab.com/en/h3c/troubleshooting/nozzle-cleaning-failure)
