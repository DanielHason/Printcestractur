# H2S upkeep and known issues

## Maintenance

| When | What |
|---|---|
| Weekly | Wash the plate; check nozzle sock, wiper and purge chute |
| Monthly | Clean and **oil** the X rail |
| Every 3 months | Clean and **oil** the Y and Z rods; **grease** the Z lead screws; clean toolhead, fans, extruder gears and filter cover |
| With frequent hot or engineering prints | Shorten the intervals |

Oil goes on smooth rods and rails, grease on threaded screws. Bambu warns against mixing them up. Some general guides put the H2 series among the carbon-rod printers, which must stay dry. Bambu's H2S page says to lubricate.

The printer reminds you when service is due. Follow it when it differs.

## Known issues

| Issue | First steps |
|---|---|
| Extruder overload | Hotend clip, damp or brittle filament, wrong temperature, partial clog |
| Homing or levelling fails, plate scraped | Hotend clip fully closed, nozzle below 140 °C, clean nozzle |
| First layer uneven across the big plate | Full soak, clean plate, levelling calibration, then Bambu's manual levelling guide |
| First layer changed after an update | Recalibrate and read the release notes |
| Corners lift on full-size ABS | Soak, brim, chamber at 60 °C, rounder corners, ABS-GF, smaller part |
| Filament snaps in the tube | Brittle spool: dry or replace it, check the tube bends |
| AMS retract overload | Tight bend in the short tube; debris |
| Purge chute blocked | Clear it, lower purge volumes, split long jobs |
| New features missing | The H2S gets some features later than the H2D and H2C |

Never home the printer with a blob around the hotend. Lower the bed instead, and follow Bambu's guide.

For anything else use `print-doctor`.

## Sources

- [Bambu H2S maintenance](https://wiki.bambulab.com/en/h2s/maintenance/period-maintenance), [maintenance schedule](https://bambuhub.net/guides/routine-maintenance), [known issues](https://printer-hub.com/posts/bambu-lab-h2s-known-issues), [first-layer reports](https://printstock.io/printers/bambu-lab-h2s)
