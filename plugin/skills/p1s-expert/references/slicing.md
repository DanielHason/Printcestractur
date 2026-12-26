# Slicing on the P1S

Goals, walls, infill, seams and first-layer advice are the same as in the `x2d-expert` slicing reference; ignore its two-nozzle section. This page covers what differs.

## Starting temperatures

One published reading of Bambu Studio's stock P1S profiles, on the textured plate:

| Material | Nozzle | Bed | Fan limit |
|---|---|---|---|
| PLA | 220 °C | 55 °C | 100% |
| PETG | 250 °C | 70 °C | 60% |
| ABS | 270 °C | 90 °C | 60% |
| TPU | 230 °C | 35 °C | 100% |

Use the preset for the exact filament when there is one. The filament skill has the wider ranges.

## Before slicing

1. Printer: P1S, with the nozzle size and type that is really fitted. A hardened hotend set as stainless prints with the wrong profile.
2. Plate type matches the plate on the bed. Check it yourself instead of relying on the printer to notice.
3. Nothing overlaps the front-left corner, and the height is under 250 mm.
4. Lid and door plan written into the print notes.

## Speed

- The stock hotend melts less than its successor's: 32 against 40 mm³/s in Bambu's tests. Real filament limits are lower, so check the filament's own maximum flow.
- For large parts, a 0.6 mm hotend with 0.3 mm layers saves more time than higher speeds.
- For good looks, slow the outer wall to 60–120 mm/s and leave the rest alone.

## Clean supports with one nozzle

- **Same material:** tree supports with a gap of about 0.2 mm. This is the sensible default.
- **Partner material on the interface only** (PETG under PLA, or the reverse): excellent undersides, but each interface layer needs two changes and two purges. Worth it for one or two flat undersides, not for scattered overhangs.
- Raise purge volumes when switching between PLA and PETG. Traces of one inside the other weaken the walls.
- Often better: turn the part, split it, or add 45° chamfers.

## Less waste with many colours

1. Put colour changes in as few layers as possible: print faces flat on the bed.
2. Print several copies at once. The purge per layer is shared by all of them.
3. Tune flushing volumes; light to dark needs less than dark to light.
4. Flush into infill, or into a part nobody sees.
5. Consider separate parts that clip together, or inlays, instead of colour changes.

## Calibration

The P1S has no sensor that measures flow. For each new filament brand run the flow-dynamics and flow-rate calibrations in Bambu Studio by hand, and save the result to the filament. Firmware 01.11.00.00 has a listed problem selecting some older manual flow results, so repeat the calibration if one goes missing.

## Sources

- [P1S profile values](https://www.3dprofilefix.com/guides/getting-great-prints-on-p1s.html), [P1S specs and known issues](https://bambuhub.net/printers/p1s), [flow comparison](https://firstlayerlab.com/bambu-lab-p1s/), [Bambu support guide](https://wiki.bambulab.com/en/software/bambu-studio/support)
- Waste, speed and support tips are common practice.
