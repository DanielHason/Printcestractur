---
name: strength-check
description: Load, sag, creep and heat checks for 3D-printed parts, by hand formula or with the bundled finite-element script. Use whenever a part holds weight, clips, hinges, hangs, spans a gap, sits near heat, or someone asks "will it hold", "how thick", "how many walls" or "will it sag", and before any load-bearing design goes to QC.
---

# Strength check

Answer three questions: does it break, does it sag too much, does it soften?

## 1. Define the case

Load in kg with a sensible worst case (double the normal weight; someone will lean on it), where it acts, what holds the part, temperature, and whether the load is constant. Take modulus, strength and deflection temperature from the filament skill.

Use reduced values for real prints:

- **Stiffness:** about 55–65% of the solid value for 4 walls and 15–20% infill
- **Strength across layers:** the data sheet's Z value; if missing, half the XY value
- **Constant load:** sag grows to about three times the instant value over months. PLA is the worst.

## 2. Quick formulas

For width b, thickness h, length L (mm), force F (N, 1 kg ≈ 10 N), modulus E (MPa):

| Case | Sag | Peak stress |
|---|---|---|
| Shelf fixed at one end, load at the tip | 4FL³ / (Ebh³) | 6FL / (bh²) |
| Beam on two supports, load in the middle | FL³ / (4Ebh³) | 1.5FL / (bh²) |
| Snap arm, tip moved by y | strain = 1.5hy / L² | – |

Thickness counts cubed: 4 mm to 8 mm makes a floor eight times stiffer. That usually beats adding infill, and beats thickening the wall it hangs from.

## 3. Script for real shapes

```
python3 scripts/fem_check.py part.stl --fix x0 y0 z0 x1 y1 z1 --load x0 y0 z0 x1 y1 z1 \
    --force 0 0 -20 --modulus 1000 --strength 23
```

Boxes use the file's own coordinates. It needs numpy, scipy and the `design-qc` skill from this package. Run it at two voxel sizes. If the sag differs by more than 10%, go finer. Stress is read at element centres, so it can come out 10–20% low at the surface, and peaks at sharp corners are not reliable. If the solver says it did not converge, there is no result to report.

It treats the part as solid, uniform and glued to its supports. It does not see layer splitting, buckling, impact or joints with play.

## 4. Judge

| Check | Pass | Look closer | Fail |
|---|---|---|---|
| Safety factor on layer strength | 4 or more | 2–4 | Under 2 |
| Long-term sag | Under L/200 and nobody notices | L/200–L/100 | Over L/100, or it touches something |
| Temperature | 20 °C or more below deflection temperature | 10–20 °C | Under 10 °C |
| Snap strain | Under the filament's limit | Up to 1.5 times | More |

## 5. Fix, cheapest first

1. Turn the part so that load follows the layers.
2. Make the loaded section taller, or add ribs and a flange. Check that ribs do not ruin the flat bed face.
3. Add a second support point or shorten the reach.
4. Go to 5–6 walls. Walls add more bending strength than infill.
5. Round inner corners by at least half the wall thickness.
6. Change material last.

State which parts were simulated, which used a formula and which were not checked. For anything where failure could injure someone (overhead loads, climbing, child seats, vehicle controls, pressure, mains voltage), say that a printed part is not suitable without proper engineering and testing.
