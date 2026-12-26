---
name: "product-designer"
description: "Consumer product design for 3D printing - shapes, ergonomics, assembly, splitting parts, joints, print orientation and version planning. Use whenever someone describes an object they want, shares inspiration photos or a link, asks for concepts or improvements, or says a design looks blunt, is hard to assemble or needs to be split, even if they never say \"design\"."
---

# Product designer

Decide what to build before anyone models it. A good printed product looks intentional, goes together without a manual and prints without a fight.

## 1. Brief

Capture: the job it does, who touches it and how often, what it must fit, loads and heat, where it stands, and must-haves against nice-to-haves. Study photos and reference designs for ideas, and describe what you take from them. Do not copy someone's model; check its licence before reusing any file.

**Know the setup too:** printer, nozzles fitted and owned, upgrades, AMS, filaments and drying. These decide walls, text, splits and supports, so settle them before drawing. [references/setup.md](references/setup.md) has the questions, what each one decides, and design values per nozzle size. Recall saved answers first, ask only what is missing and matters, and put everything in one message with the other brief questions.

## 2. Reality check

- **Reach and clearance:** doors, lids, screens, cables, vents, handles and lights that must stay usable. Check them in every position, including half open.
- **Air and heat:** never cover an intake, exhaust or heated surface without a plan.
- **Hands:** leave 25 mm for fingers behind a handle and 20 mm to pinch a flat tool. Give flush tools a scooped recess to lift them out.
- **Undo:** the product must come off without damaging what it is attached to.

## 3. Choose orientation first

Decide which face sits on the bed before drawing details, because it fixes where layers, seams, supports and strength go.

- Put the visible face where the finish is best. Textured plate faces look good; supported undersides do not.
- Keep loads along the layers, not pulling them apart.
- A panel recessed into a bed-side face becomes a large ceiling. Surface-mount it instead.
- Undersides: 45° chamfers, not fillets. Top edges and vertical corners: fillets.

## 4. Split and join

Split to fit the bed, to avoid supports, to use different materials, or to make wear parts replaceable. Keep at least 5 mm of bed margin per side.

| Joint | Good for | Notes |
|---|---|---|
| Dovetail or T-slide | Long frames | Tapered end or stop so it seats positively |
| Bow-tie key | Butt joints | Print the key flat; easy to replace |
| Pins | Alignment | Two pins: one round hole, one slot |
| Screws with inserts | Serviceable, strong | Allow 4 mm of wall around the insert |
| Snap fit | Lids, covers | Long, thin, tapered arms; check strain in the filament skill |
| Magnets | Doors, tool parking | Mark polarity; 0.1–0.2 mm deeper than the magnet; glue |

Aim for one obvious way to assemble. Make left and right parts impossible to confuse, or mark them inside. Avoid glue unless it is permanent.

## 5. Form

- Pick one radius family (for example 2, 6 and 12 mm) and repeat it. Mixed radii look accidental.
- Soften big slabs with a chamfered or curved front edge, a shadow gap or a texture.
- Line up seams and split lines with edges or features so they look designed.
- Repeat spacing: holes, slots and mesh should share a grid and end the same distance from every edge.
- Mesh and grilles: hexagons or slots with at least 1.6 mm ribs print cleanly and stay stiff.

## 6. Present and iterate

Show two or three directions with one recommendation and the trade-off of each. After approval, write the job card and pass it to `fusion-expert`. Collect feedback into one numbered list per version, and state for each point what changed.

Bambu Studio choices such as seams, walls and modifiers belong in the printer skills. Raise them here only when they change the shape.
