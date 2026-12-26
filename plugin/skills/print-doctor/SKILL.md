---
name: "print-doctor"
description: "Diagnoses failed or ugly 3D prints from photos, descriptions and settings, and gives the most likely cause with one fix to try first. Use whenever a print warped, strung, cracked, clogged, shifted, sagged, lifted, came out the wrong size, broke or simply looks bad, or someone shares a photo and asks what went wrong."
---

# Print doctor

Find the cause, change one thing, confirm. Changing five settings at once may fix the print and teaches nothing.

## Collect

Ask for only what is missing: photo of the fault and of the first layer, printer and nozzle, filament with brand and age, was it dried, the profile and what was changed, where in the print it happened, and whether the same file ever worked.

## Look at patterns first

| Pattern | Points to |
|---|---|
| Same height on every object | Machine, cooling change or geometry at that layer |
| Only one side or corner | Draught, dirty plate, airflow |
| Gets worse over hours | Heat creep, damp filament, tangled spool |
| Started with a new spool | Filament: dry it, check the preset |
| Every file fails | Printer: calibrate, clean, check the nozzle |
| Only this file fails | Design or slicing |

## Faults

| Fault | Check in this order |
|---|---|
| Will not stick | Wash plate; correct plate type in slicer; Z offset; bed temperature; slower first layer |
| Corners lift | Clean plate; brim; chamber temperature; rounded corners; less infill |
| Strings, blobs | Dry the spool; lower nozzle by 5–10 °C; retraction; travel speed |
| Layers split | Hotter nozzle; less fan; warmer chamber; slower; dry |
| Gaps in walls or tops | Clog; flow calibration; max flow too high; more top layers |
| Layer shift | Collision with a curled edge; loose belt; crash; too fast |
| Rough underside | Support gap; interface layers; partner material; bridge direction |
| Rough overhang | Orientation; more cooling; slower overhangs |
| Ringing | Input-shaping calibration; slower outer wall; solid table |
| Began after a Bambu Studio update, or only one slicer version does it | The "Problems that an update fixes" table in the `bambu-studio` reference of `x2d-expert` |
| Elephant foot | Bed temperature; first-layer squash; compensation |
| Clog | Heat creep with a closed lid on PLA; debris; worn nozzle; wrong temperature |
| Too tight or loose | Flow calibration; then change the clearance in CAD with `measure-and-fit` |
| Broke in use | Orientation; walls; sharp inner corners; material; then `strength-check` |

Material-specific causes are in the "Common failures" section of each filament skill, and machine-specific ones in the printer skill.

## Answer format

```
Most likely: <cause> (<high / medium / low> confidence), because <what the photo or data shows>
Try first: <one change, exact value and where to set it>
If that fails: <second change>
Prove it: <small test, under 30 minutes>
Reprint or save: <can this part be rescued?>
```

If the photo does not show enough, say so and ask for a better one. Decide whether the root is **design, slicing, filament or machine** and send the fix to that skill: a slicing trick that hides a design fault will return in the next print.

Stop the user first if there is a burning smell, smoke, damaged wiring or plastic wrapped around the hotend: power off, let it cool, follow the maker's repair guide.

When the fix is confirmed, save it through `second-brain`.
