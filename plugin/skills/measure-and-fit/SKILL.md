---
name: "measure-and-fit"
description: "Guards every size in a 3D design - marks it as measured, official or estimated, sets clearances, plans measuring and blocks big prints that rest on guesses. Use whenever a part must fit a real object, someone asks what tolerance or clearance to use, dimensions come from a web page, photo or drawing, or a printed part is too tight or too loose."
---

# Measure and fit

Most failed fits come from a number nobody checked. Give every critical size a source, then prove it cheaply.

## Source labels

| Label | Meaning | Allowed for |
|---|---|---|
| Measured | Calipers on the user's own item, or a fit test that passed | Anything |
| Official | Maker's drawing, manual or spec page, with link and date | Modelling; test before a big print |
| Estimated | Photo, forum, similar model or packaging size | Concepts, or an interface that can adjust |

Rules that follow from this:

- Record each value as `value | label | source | date`.
- A box size is not a product size. Shops often list the package.
- Do not promote a label because the number has been used in several versions. Repetition is not evidence.
- If an estimate cannot be avoided, design the interface to absorb the error: TPU gasket, slot, shim, screw adjustment or a replaceable adapter.
- **Do not approve a big print while a critical size is an estimate.** Offer a test piece instead.

## Clearances to start from

Per side, for a tuned 0.4 mm nozzle. Your user's measured values replace these.

| Fit | Gap per side |
|---|---|
| Press or snug pin | 0.05–0.10 mm |
| Short joint, removable by hand | 0.2 mm |
| Long slide or dovetail | 0.3 mm |
| Drawer or loose lid | 0.5–0.6 mm |
| Print-in-place hinge | 0.3–0.4 mm |
| Around glass or painted parts | 1 mm or more, with TPU contact |
| Magnet pocket | 0.1 mm per side |

Small vertical holes print undersize; add 0.1–0.2 mm to the diameter or drill them. Warping materials shrink: check the filament skill.

## Asking the user to measure

Ask for the few sizes that matter, all at once, in a numbered list. For each say where to put the calipers, and what it decides. Ask for corner radii with a card template or a coin of known size. For tilted or curved items, ask for a straight-on photo with a ruler in the same plane.

From photos: use a known feature in the same plane as the scale, correct for tilt, state the error (often ±2–3%), and label the result as estimated.

## Test pieces

Each test prints in under an hour and answers one question:

- **Corner gauge:** a 40–60 mm slice of the real corner, 5 mm tall
- **Fit ladder:** the same joint at four gaps, with the gap marked on each
- **Slice:** the full cross-section, 5–10 mm thick
- **Joint pair:** both halves in final material and orientation

Use the final material, nozzle and profile. A PLA test does not prove an ASA fit. After the result, change the parameter, relabel it as measured, and save it with `second-brain`.
