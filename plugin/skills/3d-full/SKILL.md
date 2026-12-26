---
name: "3d-full"
description: "Full 3D-printing workflow from idea to print-ready files - brief, lessons, measurements, design, strength, QC, revisions, saved lessons and final export. Use when someone wants a complete product designed end to end for a Bambu Lab printer, or types /3d-full."
---

# Full workflow

Follow `3d-orchestrator` for the job card and gates. Show progress as a short task list.

1. **Recall.** `second-brain`: lessons, measurements and earlier versions for this kind of job. No saved setup yet: offer `3d-setup` once.
2. **Brief.** `product-designer`: goal, use, limits, and the printer setup: nozzles, upgrades, AMS and filaments. Ask everything needed in one message, and only what cannot be found.
3. **Sizes.** `measure-and-fit`: look up official data, label every critical size, and ask the user to measure what is missing.
4. **Concept.** `product-designer`: orientation, split, joints, material (filament skill) and printer limits (printer skill). Get the user's approval before detailed modelling. This is the cheapest moment to change direction.
5. **Model.** `fusion-expert`: build, check clashes and movement, show pictures.
6. **Strength.** `strength-check`: every loaded, spanning, flexing or heated part.
7. **QC.** Export, then `design-qc` on the files.
8. **Fix.** Correct and re-check, up to three rounds. After that, bring the open issue to the user with options.
9. **Save.** `second-brain`: decisions, new measurements, QC report, lessons.
10. **Deliver.** Final files in numbered folders with test parts first, and a print plan: material, nozzle, plate, walls, infill, supports, drying, order and assembly steps.

If a critical size is still an estimate at step 10, deliver the test pieces first and run `3d-test-print` before the big parts.

Finish by saying what was checked, what was not, and what to print first.
