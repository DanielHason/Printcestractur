# P2S upkeep and known issues

## Maintenance

| When | What |
|---|---|
| Weekly with ABS or ASA | Remove residue at both ends of the X axis and re-oil the shafts |
| X and Y shafts | Clean and oil monthly at 5 or more hours a day, every 2 months at 1–5 hours, every 3 months below that |
| Belts | Check monthly |
| Z axis | Clean and grease the three lead screws, oil the shafts: every 3, 4 or 5 months for the same three levels of use |
| Idler pulleys | Every 3–6 months, or at once if the axes get noisy |
| Cutter blade | Every 8–12 spools, 4–10 with abrasives |
| Air filter | When heavily soiled |

**The P2S has hollow steel X rods, not carbon rods, so they need oil:** one or two drops per 5 cm, spread by moving the head slowly, then wipe off the excess. Some guides list the P2S with the carbon-rod printers. Bambu's FAQ says steel.

Follow the maintenance prompts on the screen when they differ from this table.

## Known issues

Mostly reported by owners in the first months after the October 2025 launch. Newer machines or firmware may not have them, so confirm the symptom before suggesting a fix.

| Issue | First steps |
|---|---|
| Extruder overload message | Lower the flow limit, dry the filament, check the tube path, clear a partial clog |
| **Nozzle stays hot after the print** | File sliced with Bambu Studio 2.5.3. Cool it by hand, update to 2.6.0 or later and slice again |
| Weak PETG cooling | See [airflow.md](airflow.md) |
| New problem right after an update | Check the release notes and owner reports; go back to the previous firmware if Bambu offers it |
| First layer too high or too low on every print | Clean the nozzle, level again, then a small Z offset; contact support if it returns |
| False camera alarms | Better light, lower sensitivity; dark filament is a common trigger |
| Purge hits the wiper or misses the bin | Reseat the bin and wiper, then recalibrate |
| Bed visibly bowed, or side panel warped with ABS | Take photos and contact Bambu; do not hide it with slicer tricks |
| Nozzle will not release | Warm it, move it gently, clean the contacts afterwards |
| Shaking at high speed | Solid table, vibration calibration, lower travel acceleration |

Update habit: do not update in the middle of an important job, and read the notes first.

## Plate detection

The camera reads a code on newer plates and checks marks on the bed. Older 256 mm plates still work, but choose "Ignore" or switch the check off. Clean the marks if calibration fails.

## Accessories

- Bambu says the X2D and P2S share the same top glass, so a lid riser designed for one is a good start for the other. The X2D's chamber runs hotter, so check the material.
- P1S and P2S parts rarely swap: belts, screen, mainboard and hotend differ. The cutter blade fits both.

## Sources

- [Bambu Studio 2.6.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-6-0)
- [Bambu P2S FAQ](https://wiki.bambulab.com/en/p2s/manual/p2s-faq), [Bambu X2D FAQ](https://wiki.bambulab.com/en/x2d/manual/x2d-faq), [maintenance schedule](https://bambuhub.net/tools/maintenance), [known issues](https://printer-hub.com/posts/bambu-lab-p2s-known-issues)
