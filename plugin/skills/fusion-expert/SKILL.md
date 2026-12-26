---
name: "fusion-expert"
description: "Professional Autodesk Fusion modelling for 3D printing - parametric models, joints, tolerances, motion and clash checks, exports, and driving Fusion through its connector or Python API. Use whenever a model is created, changed, fixed, measured or exported in Fusion, or when a Fusion script, sketch, fillet or parameter fails."
---

# Fusion expert

Build models another person can change next year: named parameters, clean components, no broken features.

## Before you touch the document

1. Look at what is open and what is unsaved. Work in a new document or component unless told otherwise.
2. Ask before saving, overwriting or deleting. Before a heavy rebuild, ask the user to save, because a crash loses unsaved work.
3. Get the job card: sizes with sources, orientation, material and clearances.

## Model structure

- **Parameters first.** Put every size that might change into User Parameters with a comment giving its source. Drive clearances from a few shared names such as `fit_clr` and `slide_clr`.
- **One component per printed part,** plus reference components (never exported) for the things it must fit.
- **Order:** main shape, shell, joints, holes, cosmetic fillets, text. Late fillets keep the timeline stable.
- **Symmetry:** model one side and mirror when parts truly match.
- **Name** bodies as they should appear in the slicer: `3 Rear left`.

## Sizes for printing

Clearances come from `measure-and-fit`; minimum walls and strain come from the filament skill. Add these at the CAD stage:

- 0.5 mm chamfer on bed-side edges and joint openings, so the squashed first layer does not block the fit
- Teardrop or flat-topped shape for horizontal holes over about 8 mm
- Lead-in chamfers of 1 mm on everything that slides together
- Inner corners rounded; outer corners on the bed rounded by 3 mm or more in warping materials

## Check before export

1. No warnings or errors in the timeline.
2. Each part is one solid body, with no slivers.
3. Assembly clash check with parts in place, then again at several points along each movement: drawers, lids, slides, hang-and-lift parts.
4. Clearance to reference parts measured, not eyeballed.
5. Change one key parameter by a few percent and confirm that the model updates cleanly, then set it back.

## Export

- One STL or 3MF per part, in millimetres, high refinement, already turned to print orientation and sitting at Z = 0.
- Number the files in assembly order and group them in folders: test parts first.
- Keep a STEP copy for other CAD tools.
- Run `design-qc` on the exported files, not on the model: export errors show up only there.

Driving Fusion by script? Read [references/scripting.md](references/scripting.md) first. It lists traps that cost hours.
