# A1 safety, upkeep and faults

## Safety checks

Ask when and where the printer was bought, especially if it is second-hand.

1. **Heatbed cable recall, 2024.** Early units could have a damaged cable, with a risk of shock and fire. In the US recall they were sold before 30 January 2024 and have the letter A as the sixth character of the serial number. Do not use an unrepaired one. The remedy comes from Bambu, not from a home repair or a printed cable guard. Check [Bambu's recall page](https://bambulab.com/en-us/support/A1recall).
2. **Power board, reported January 2026.** Bambu said a damaged part on the power board could melt nearby plastic, and that newer units, from the third quarter of 2025, no longer have it. Repairs or replacements were offered.
3. Never pinch, stretch or sharply bend the bed cable, and do not stand the printer on it. Keep the back clear.

Stop at once for burning smells, melted plastic, sparks or a damaged cable: unplug the printer and contact Bambu.

## Maintenance

| When | What |
|---|---|
| Weekly | Wash the plate with dish soap; clear dust from fans and extruder |
| Monthly | Clean and **oil** the X rail and the Y rails; clean around the hotend |
| Every 3 months | **Grease** the two Z lead screws; oil the X and Y idler pulleys |
| By use | Inspect the cutter every 3–5 spools, and the tubes for wear |

**No grease on the X rail:** Bambu forbids it. Bambu also moved the Y rails from grease to oil, because grease collected dust. Follow the prompts on the screen when they differ.

## Faults typical of this printer

| Fault | Check first |
|---|---|
| Ripples or wobble high up | Height against base, acceleration, table stiffness, Y rail |
| Tall part knocked over | Brim, clean plate, curled overhangs, slower travel |
| PETG strings | Damp spool, especially from an open AMS lite |
| PETG weak or thin at speed | Maximum flow set too high |
| ABS corners lift | Expected on an open printer: change material or printer |
| AMS lite will not feed | Distance to the printer, tube length and bends, spool width |
| Temperature errors | Hotend contacts and seating; then the safety list above |
| Update fails | Versions below 01.08.01.00 need that version installed first |

For anything else use `print-doctor`.

## Sources

- [Recall and power-board summary](https://bambureviews.com/posts/bambu-lab-a1-review-2026/), [Bambu A1 maintenance](https://wiki.bambulab.com/en/a1/maintenance/basic-maintenance), [maintenance schedule](https://www.3dprinteros.com/articles/bambu-lab-printer-maintenance), [workshop faults](https://harktech.co.uk/help/bambu-a1-printer-what-to-know-and-common-issues), [firmware notes](https://bambuhub.net/printers/a1)
- The fault table is practice, except the firmware note.
