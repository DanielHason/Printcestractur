# H2D upkeep and known issues

## Maintenance

| When | What |
|---|---|
| Weekly | Wash the plate; check both socks, the wiper and the flow blocker |
| Monthly | Clean and **oil** the X rail and the Y and Z rods; **grease** the Z lead screws |
| Every 3 months | Clean the inner side linings, fans and filter cover |
| With frequent hot or engineering prints | Bambu advises monthly instead of quarterly, and every two weeks instead of monthly |
| After laser use | Clean lens, rails and bed each time |

Oil goes on smooth rods and rails, grease on threaded screws. Bambu warns against mixing them up. The H2D needs service more often than the H2S and H2C.

## Known issues

| Issue | First steps |
|---|---|
| Colours or supports misaligned between nozzles | Nozzle offset calibration with clean nozzles and plate; hotends seated; sensor cable |
| Offset calibration fails | Remove residue, reseat both hotends; then Bambu's guide |
| Soft TPU wraps in the extruder or oozes | 0.6 mm, slightly cooler, lower flow, straight dry feed; Bambu's extruder guide |
| Large first-layer differences, metallic noise from the back | Possible rear lead screw fault on early units: stop and contact Bambu |
| Wiper missed or nozzle scrapes after an update | Full calibration, plate on the rear tabs, wiper pad pressed in; read the release notes |
| Chamber warning at a 50 °C target | A hot bed warms the chamber beyond a low target: raise the target by about 5 °C |
| Vision Encoder result drifts | Clean plate without film, cold bed |
| Too much purge | Current Bambu Studio, tuned purge volumes, better colour order |

Never home the printer with a blob around a hotend. Lower the bed instead, and follow Bambu's guide.

For anything else use `print-doctor`.

## Sources

- [Bambu H2D maintenance](https://wiki.bambulab.com/en/h2/maintenance/period-maintenance), [maintenance schedule](https://bambuhub.net/tools/maintenance), [known issues](https://printer-hub.com/posts/bambu-lab-h2d-known-issues), [issue status](https://printstock.io/printers/bambu-lab-h2d)
