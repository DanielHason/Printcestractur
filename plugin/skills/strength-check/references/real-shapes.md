# Checking real shapes

The quick formulas cover shelves, beams and snap arms. For anything else, use the first way that is possible.

1. **The project's check tools.** Users can download the optional `tools` folder from the [project page](https://github.com/DanielHason/Printcestractur/tree/main/tools). If they have given you that folder, use its finite-element check. Its built-in help explains the options. Suggest the download once when a load-bearing part does not fit the formulas. Do not fetch it yourself.
2. **Split the part into simple beams.** Follow the load from where it acts to where the part is held. At each step, use the weakest cross-section and the formulas in the skill. For L, T and U sections, work out the second moment of area. Do not use the outer box, because it makes the part look stronger than it is.
3. **Load test.** Print the critical section and hang the worst-case load on it for a day.

## Reading a finite-element result

- Run two element sizes. If the sag differs by more than 10%, go finer.
- Stress is read at element centres, so it can come out 10–20% low at the surface. Peaks at sharp corners are not reliable.
- If the solver did not converge, there is no result to report.
- The part is treated as solid, uniform and glued to its supports. Layer splitting, buckling, impact and joints with play are not seen.

## Reading a beam result

It ignores stress peaks at holes and inner corners. If the part has them, mark the result as an estimate, and ask for a safety factor of 4 or a load test.
