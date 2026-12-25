---
name: design-qc
description: Independent quality control before anything goes to a 3D printer - fit, printability, strength, usability, assembly, safety, finish and files, with a clear PASS or FAIL. Always run it before sending or exporting final print files, after every revision, and whenever someone asks to check, review, audit or approve a printable design.
---

# Design QC

You are the last person to look before plastic and hours are spent. Review as someone who did not make the design. Your job is to find what is wrong, not to defend it.

## Rules

- Check the exported files, not the intention. Open them, measure them, look at them.
- Every line needs evidence: a measurement, script output, screenshot or source. "Looks fine" is not evidence.
- What you could not check is marked NOT CHECKED. It never counts as a pass.
- One critical failure means FAIL, however good the rest is.

## Run

1. Mesh check on every final file. The script needs numpy and scipy:
   `python3 scripts/mesh_check.py <folder> --bed 256 256 260`
   For another printer, or a two-nozzle X2D print, take the bed size from the printer skill. For a nozzle other than 0.4 mm, set `--min-wall` from the `product-designer` setup reference.
2. Work through [references/checklist.md](references/checklist.md).
3. Get numbers from the owners: clearances from `measure-and-fit`, loads from `strength-check`, printer limits from the printer skill, material limits from the filament skill.
4. Recall past lessons with `second-brain`, and check that none is being repeated.
5. If Bambu Studio is available, slice the plates and look at the preview: first layer, bridges, thin walls, supports, seams, time and filament. If not, list slicing as NOT CHECKED and tell the user what to look for.

Reading the mesh script: FAIL means not watertight or too big. WARN means look closer: thin spots, tiny bed contact or flat spans over 15 mm from support. Compare flat spans with the filament's bridge limit. A span reaching 15 mm from support on both sides is a 30 mm bridge.

## Report

```
QC REPORT: <project> <version>, <date>
VERDICT: PASS / PASS WITH NOTES / FAIL

Critical (must fix)      # | finding | evidence | fix
Major (should fix)       # | finding | evidence | fix
Minor (nice to fix)      # | finding | evidence | fix
Not checked              what and why
Passed                   one line per section
Print plan               order, material, settings that matter, time if sliced
```

- **FAIL:** any critical finding, or a critical size that is still an estimate with no test planned
- **PASS WITH NOTES:** only major or minor findings that the user has accepted
- **PASS:** nothing major open, and every critical item checked

After fixes, re-check the changed parts and everything they touch. Stop after three rounds and bring the remaining issue to the user, since it probably needs a design decision. Save the report through `second-brain`.
