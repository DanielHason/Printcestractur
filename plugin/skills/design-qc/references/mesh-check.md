# Mesh check

Run this on every final STL or 3MF, in the orientation it will be printed in. Use the first way that is possible.

1. **The project's check tools.** Users can download the optional `tools` folder from the [project page](https://github.com/DanielHason/Printcestractur/tree/main/tools). If they have given you that folder, use its mesh check. Its built-in help explains the options. Suggest the download once for big or load-bearing jobs. Do not fetch it yourself.
2. **Your own calculation.** If you can run code, measure the points in the table below. First test your method on a plain 20 mm cube and on the same cube with one triangle missing. The first must pass and the second must fail. Otherwise the method is wrong, not the part.
3. **The slicer.** If you cannot run code, ask the user to open the file in Bambu Studio, and to report the size it shows, any repair warning and what the preview shows. Mark every other point NOT CHECKED.

| Measure | How | Verdict |
|---|---|---|
| Watertight | Join points closer than 0.001 mm. Every edge must belong to an even number of triangles | Any open edge: FAIL |
| Size | Outer box against the printer's bed size. Swapping X and Y is allowed | Too big: FAIL |
| Bed contact | Area of downward faces that lie on the bed | Under 1 cm²: WARN |
| Steep overhang | Area of downward faces more than 45° from vertical, without the bed face | Report the area |
| Thin material | Share of the part thinner than the working wall, 1.2 mm for a 0.4 mm nozzle | Over 0.5%: WARN |
| Flat undersides | For each new flat area above the bed, the distance from its farthest point to support | Over 15 mm: WARN |

- Overlapping bodies merge in the slicer, so treat them as one solid. Otherwise you will report walls and gaps that do not exist.
- A 3MF can hold several parts. Check each one on its own.
- Say in the report which of the three ways you used.
