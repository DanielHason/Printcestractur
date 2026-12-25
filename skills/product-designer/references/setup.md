# Know the setup before you design

The same part should look different for a 0.4 mm P1S and a 0.6 mm X2D. Walls, text, splits, joints and supports all depend on what is really fitted, so settle this before drawing.

## How to ask

1. Read what is already known: this chat, the job card, and "My setup" in the second brain.
2. Confirm it in one line: "Still the X2D with two 0.4 mm nozzles and one AMS 2 Pro?"
3. Ask only for what is missing **and** would change this design. Put it in one message, five questions at most, with tappable choices when available.
4. If the user does not know, assume the factory setup from the printer skill, say so, and mark it as assumed on the job card.
5. Save new answers with `second-brain`, so they are never asked twice.

Skip this for a quick question that does not depend on it.

## The questions

| # | Ask | It decides |
|---|---|---|
| 1 | Which printer, and is it a Combo or standalone? | Size limits, heat, supports, AMS |
| 2 | Which nozzle is fitted now: size, material, standard or high flow? Which others do you own? | Walls, text, layers, speed, whether fibre is possible |
| 3 | Any upgrades or accessories: hardened parts, lid riser, exhaust, TPU module, dryer, extra tools? | Materials, and the space around the printer |
| 4 | Which filaments do you have or want, and can you dry them? | Material, clearances, colours |
| 5 | Design for what you have, or may I assume a nozzle change or purchase? | Whether a better option is worth proposing |

Add only when it matters:

- **Build plates owned:** when the bottom is a visible face, or for nylon and PC
- **Room temperature and ventilation:** for ABS, ASA, or PLA in a cold or hot room
- **Slicer:** when a feature depends on it

Ask per printer:

- **X2D:** what is on **each** side? How many hotends of the wanted size? Is a Filament Track Switch fitted?
- **P2S:** if an AMS is involved on a standalone printer, is the P2S buffer fitted?
- **P1S:** are **both** hotend and extruder gears hardened? Is there a lid riser?
- **P3C:** which bundle, how many tools, and which size and filament is on each?
- **A1:** is it second-hand or from before 2024 (see its safety checks)? AMS lite, or AMS through the hub? How tall is the part?
- **A1 mini:** does the design fit 180 mm, or may it be split? AMS lite, or AMS through the hub?
- **A2L:** is there a firm table with 250 mm free behind? One piece or split for parts over 250 mm? Is the cutting kit fitted?
- **X1C:** is the mains 110 V or 220 V (it changes the bed limit)? Is there a lid riser? Any non-original hotend or firmware?
- **H2S:** is it the Laser Edition? How is it vented? Which dryer is available for engineering filament?
- **H2C:** how many induction hotends of the wanted size are owned? What is on the left? Is a Filament Track Switch fitted?
- **H2D:** what is on **each** side: a matching pair or two sizes? Which Bambu Studio version, if sizes are mixed? Filament Track Switch, TPU kit or Laser Edition?
- **H3C:** what size and type is on **each** tool, and is the 2.85 mm tool still fitted? External AMS on tool 1?

Where to look: the nozzle settings on the printer's screen or in Bambu Studio's device page show size and type as they were entered. On a P1S someone set this by hand, so ask what was really installed.

Options for each printer are in its `nozzles-and-upgrades` reference.

## What the nozzle size changes

| | 0.2 mm | 0.4 mm | 0.6 mm | 0.8 mm |
|---|---|---|---|---|
| Layer height | 0.06–0.12 | 0.08–0.28 | 0.20–0.40 | 0.24–0.56 |
| Thin skin, two lines | 0.45 mm | 0.85 mm | 1.25 mm | 1.7 mm |
| Working wall, three lines | 0.65 mm | 1.2 mm | 1.9 mm | 2.5 mm |
| Smallest raised line or letter stroke | 0.25 mm | 0.5 mm | 0.7 mm | 0.9 mm |
| Sharpest inside corner | R 0.1 | R 0.2 | R 0.3 | R 0.4 |
| Good for | Miniatures, labels | Almost everything | Brackets, boxes, fibre | Large, rough parts |
| Avoid | Filled filament, big parts | – | Fine mesh, small threads | Snap fits, text |

- Make walls a multiple of the line width. A 1.2 mm wall is right for 0.4 mm, but awkward for 0.6 mm.
- Pass the working wall to the mesh script in `design-qc` with `--min-wall`.
- Clearances proven with one nozzle are not proven with another. Repeat the fit test after changing size.
- Speed: line width × layer height × speed must stay under the filament's maximum flow. A larger nozzle on a standard hotend may already be at the limit.

## Two nozzle sizes in one print

Possible on the H2D, P3C and H3C with Bambu Studio 2.9.2 or later, in its multi-diameter mode. Bambu plans it for the X2D and H2C.

- **Worth it when** the fine details sit in a small area of a large body: a label on a box, a dial in a case. If both sizes work over the full height, the changes eat the time saved.
- **Assign areas by hand:** by filament, by painting, or with a modifier. The model does not need to be split.
- **Each size needs its own spool.** One colour at two sizes means two spools of that colour.
- **Layer heights are linked:** set height × nozzle ÷ 0.4. At 0.12 mm set, a 0.2 mm nozzle prints 0.06 and a 0.6 mm nozzle 0.18. Set the first layer equal to the normal layer to keep the ratio.
- Inspect the preview where the areas meet, above all on slopes, and the gap under supports. Test the joint on a small piece.
- Changes of filament at a layer do not work in this mode. Use a height range modifier.

## When a different nozzle or upgrade would help

Design for the present setup first. Mention a change once, only if it clearly improves this part, with the gain and the cost:

> This prints fine on your 0.4 mm. A 0.6 mm nozzle would make the walls stronger and cut the print time. Want me to design for that?

Never require a purchase silently. If the part depends on it, for example fibre on a stock P1S, say so before designing.

## Sources

- [Bambu's mixed nozzle size guide](https://wiki.bambulab.com/en/h3c/manual/mixed-nozzle-size-printing), [Bambu Studio 2.9.2](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-9-2)
- [Layer height ranges](https://nozzleschool.com/blog/nozzle-sizes-explained/), [nozzle sizes and Bambu's advice](https://filamentfinders.com/guides/nozzle-sizes-explained/), [0.4 mm range on the P1S](https://bambuhub.net/printers/p1s)
- Wall, letter and corner sizes are calculated from typical line widths. Treat them as starting points.
