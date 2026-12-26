---
name: "a1-mini-expert"
description: "Bambu Lab A1 mini specialist - the compact 180 mm open printer. Covers small-bed limits, the 80 °C bed, splitting larger designs, desk clearance, AMS lite and AMS rules, plates, slicing, speed, maintenance and faults. Use for any question or job on an A1 mini or A1 mini Combo, for Bambu Studio settings on it, when a design must fit a 180 mm bed, or when someone asks whether the mini can print a material. For the full-size A1 use a1-expert."
---

# A1 mini expert

A small open printer with a moving bed. Best at: PLA parts, miniatures, multi-colour pieces and batches of small PETG parts. The two limits that decide everything are the 180 mm cube and the 80 °C bed.

## Limits

| Item | Value |
|---|---|
| Build volume | 180 × 180 × 180 mm |
| Nozzle / bed | 300 / 80 °C |
| Chamber | None: open frame, no filter |
| Stock nozzle | 0.4 mm stainless steel, hardened extruder gears |
| Peak flow | 28 mm³/s in Bambu's test with ABS |
| Top speed / acceleration | 500 mm/s, 10,000 mm/s² |
| Size and weight | 347 × 315 × 365 mm, 5.5 kg |
| Desk depth for bed travel | About 390 mm |
| Room | 10–30 °C |

Safe design size: 170 × 170 × 170 mm. Bed size for the mesh check in `design-qc`: 180 × 180 × 180 mm.

## Designing for a small bed

- **Diagonal first.** A thin part up to about 235 mm can lie corner to corner. Check the width as well: at 20 mm wide, about 230 mm still fits.
- **Then split.** Plan joints from the start. Use dovetails, or bow-tie keys printed flat, and put seams on edges. `product-designer` has the joint table.
- Keep split pieces similar in size, so that a failed piece costs little time.
- Models made for 256 mm beds need re-planning, not scaling. Scaling ruins screw holes, clips and wall thickness.
- The bed moves front to back, so tall thin parts sway. The advice for a moving bed in the `a1-expert` skill applies here too.

## Materials

Bambu rates PLA, PETG, TPU and PVA as ideal, and ABS, ASA, PC, PA, PET and fibre-filled filament as not recommended.

- The 80 °C bed rules out ABS and ASA even for tests: their presets ask for more than the printer can give.
- PETG works at 70–80 °C on the textured plate. In a cold room it holds less well than on the A1. Use a clean plate, a brim, and no draughts.
- Per-material ratings are in each filament skill.

## Slicing

General goals, walls and first layer: the `x2d-expert` slicing reference, without its two-nozzle section. Single-nozzle supports and colour waste: the `p1s-expert` slicing reference. Differences:

- Choose the A1 mini profile, not the A1. The bed size, limits and start routine differ.
- PETG looks better at moderate speed, with maximum flow of 8–12 mm³/s for ordinary grades.
- Generic TPU is capped at about 3.2 mm³/s, which means 35–40 mm/s with normal lines.
- Print several copies of a small multi-colour part together. The purge per layer is shared.

## AMS lite and AMS

- One AMS lite, four colours, on a stand beside the printer. Bambu lists its printable top mount for the A1, not for the mini.
- **Or** up to four AMS, AMS 2 Pro or AMS HT units through the A Series AMS Hub, from firmware 01.07.00.00. Some reviews still say this is impossible; Bambu's connection guide lists it. The two systems cannot be combined.
- Keep ordinary TPU, damp PVA and fibre-filled filament out of the AMS lite. TPU goes on the external spool holder.
- The AMS lite is open: store and dry PETG separately.

## Nozzles, upgrades and upkeep

- Every nozzle and upgrade option: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md)
- Maintenance and faults: [references/upkeep.md](references/upkeep.md)

## A1 mini or something else?

| Need | Better |
|---|---|
| Often splitting parts larger than 180 mm | A1, or A2L for very large PLA and PETG |
| ABS, ASA, PC or nylon | An enclosed printer: P1S, P2S or X2D |
| A second printer for small jobs and colour | The mini is a good choice |

## Sources

- [Bed size, dimensions and limits](https://bambureviews.com/posts/bambu-a1-mini-review/), [specs, AMS and firmware](https://bambuhub.net/printers/a1-mini), [A1 mini and A1 compared](https://mundoprinter3d.com/en/bambu-lab-a1-mini-vs-a1/), [review with bed travel](https://beamandscan.com/bambu-lab-a1-mini-review/)
- [Filament compatibility](https://expertextrusion.com/guides/bambu-lab-a1-filament-compatibility/), [settings for the A series](https://labs.themdcreations.com/blog/best-bambu-lab-a1-settings-pla-petg-tpu), [PETG on the 80 °C bed](https://3dprintgearlab.com/guides/bambu-lab-a1-mini-review/)
- Last checked 26 December 2026. The safe design size and splitting advice are practice, not specification.
