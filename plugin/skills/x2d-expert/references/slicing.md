# Slicing on the X2D

Values are for a 0.4 mm nozzle. Start from Bambu Studio's own preset for the printer and filament, then change only what the goal needs.

Which Bambu Studio version has which feature, and which problems an update fixes, for **every** printer: [bambu-studio.md](bambu-studio.md).

## By goal

| Setting | Looks | Everyday | Strong | Fast draft |
|---|---|---|---|---|
| Layer height | 0.12–0.16 | 0.20 | 0.20 | 0.28 |
| Walls | 3 | 3 | 5–6 | 2 |
| Top / bottom layers | 6 / 4 | 5 / 3 | 6 / 5 | 4 / 3 |
| Infill | 15% gyroid | 15% gyroid | 25% gyroid or cubic | 10–15% grid or cross hatch |
| Outer wall speed | 60–120 mm/s | Preset | About 60 mm/s | Preset |

- For strength add walls before infill. In one published comparison, going from 2 to 6 walls added about 5 minutes and 10 g, while 40% infill added about 14 minutes and 18 g.
- For ABS and ASA avoid more than 6 walls or 50% infill: shrinkage stress grows and corners lift.
- Large flat parts: a 0.6 mm nozzle with 0.3 mm layers saves more time than any speed setting.
- Speed is limited by melt flow. Check line width × layer height × speed against the filament's maximum flow.

## Quality

- **Seams:** aligned or painted onto a corner. Scarf seams help on round parts.
- **Curved tops:** variable layer height instead of a thin layer everywhere.
- **Small text and thin walls:** Arachne wall generator. For accurate parts, Classic is steadier.
- **Dimensions:** calibrate flow and pressure per filament, then use X-Y hole and contour compensation, or auto circle compensation for round holes, never both. Do not scale the model.
- **Elephant foot:** 0.15 mm compensation; the A1 and A1 mini start lower, plus the CAD chamfer.
- **Wall order:** inner, outer, inner gives accurate outsides; inner then outer handles overhangs best.

## Supports with the second nozzle

1. Model and support body on the main nozzle, interface on the auxiliary.
2. Partner material, top Z distance 0, interface spacing 0, 2–3 interface layers.
3. Independent support layer height off.
4. Both nozzles must reach: keep the part inside the shared 235.5 mm width.

Pairs are listed in `filament-support-materials`. With one material, use tree supports and a gap of about 0.2 mm.

## First layer

- Textured PEI for most jobs. Smooth or engineering plates need glue for PETG, TPU, PC and nylon.
- First layer 0.2–0.25 mm at 30–50 mm/s.
- Brim of 5–8 mm for ABS, ASA, PC, nylon and tall parts. Round corners in CAD instead of relying on the brim.

## Look at the preview before printing

First layer complete; no floating starts; bridges run the short way; thin walls have two lines; seams where planned; supports removable; each filament on the right nozzle.

## Sources

- [Strength settings compared](https://thecoldpull.com/guides/bambu-studio-strength-settings/), [Bambu Studio settings](https://e-leora.com/guides/bambu-studio-settings), [quality and strength tabs](https://nozzlenotes.com/articles/software/bambu-studio-quality-and-strength-settings)
- [Bambu support guide](https://wiki.bambulab.com/en/software/bambu-studio/support), [Bambu ABS, ASA and PC guide](https://wiki.bambulab.com/en/filament/abs_asa_pc)
- Other values are common practice for a tuned 0.4 mm nozzle.
