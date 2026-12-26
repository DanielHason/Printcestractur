---
name: "a2l-expert"
description: "Bambu Lab A2L specialist - the large open bed-slinger with a 330 x 320 x 325 mm bed. Covers limits, the 80 °C bed, warping and vibration on big parts, space and table needs, AMS lite plus AMS, cutting and drawing kit, slicing, maintenance and known issues. Use for any question or job on an A2L or A2L Combo, for large PLA or PETG parts on an open printer, for Bambu Studio settings on it, or when a design must fit the A2L."
---

# A2L expert

A very large open printer with a moving bed. Best at: big PLA and PETG parts in one piece, and full plates of small ones. Size is its strength and its risk: large flat parts pull off the plate, and the heavy bed shakes tall ones.

## Limits

| Item | Value |
|---|---|
| Build volume | 330 × 320 × 325 mm |
| Nozzle / bed | 300 / 80 °C |
| Chamber | None: open frame, no filter |
| Stock nozzle | 0.4 mm stainless steel, hardened gears, servo extruder |
| Peak flow | 28 mm³/s in Bambu's test |
| Top speed / acceleration | 500 mm/s, 10,000 mm/s² |
| Size and weight | 544 × 529 × 505 mm, 12.8 kg |
| Free space | 120 mm in front, 250 mm behind, 300 mm above |
| Room | 15–30 °C |

With external spools the whole envelope is about 790 mm wide, 915 mm deep and 805 mm high. Too little room behind can pinch the bed cable and cause homing faults.

Safe design size: 310 × 300 × 300 mm. Bed size for the mesh check in `design-qc`: 330 × 320 × 325 mm.

## Design for a big moving bed

- **Large flat parts:** round the bed-side corners by 5 mm or more, avoid solid slabs, and use 10–15% infill. PETG at this size warps noticeably; PLA is the safer choice over about 250 mm.
- **Tall parts:** the same rule as on the A1, only stronger. Put the most stable side in line with the bed's movement, front to back. Use "Slow down at height", and lower the acceleration.
- **One piece or several?** A single 30-hour part has a single point of failure. Split it if the joint can be hidden and a failure would hurt.
- **Fit across long distances:** a small skew or shrinkage error grows with length. Over 200 mm, plan slots or adjustable joints instead of tight holes at both ends.

## Materials

Bambu lists PLA, PETG, TPU and their support materials, plus PLA-CF and PETG-CF with a hardened nozzle. The 80 °C bed and open frame exclude ABS, ASA, PC and nylon, whatever the nozzle can reach. Per-material ratings are in each filament skill.

- PLA bed: 55–60 °C. PETG: 70 °C.
- Brittle PLA can snap inside the long feed tubes. Dry it or replace it before a long print.
- Ventilate: there is no enclosure and no filter.

## Slicing

General goals, walls and first layer: the `x2d-expert` slicing reference, without its two-nozzle section. Single-nozzle supports and colour waste: the `p1s-expert` slicing reference. Differences:

- **Ironing:** owners reported failed prints with ironing on the A2L, traced to commands added by the slicer. Leave it off unless the current release notes say that it is fixed.
- The bed soaks before levelling, and longer when parts sit near the edge. Bambu Studio 2.8.2 shows these areas: place parts towards the middle.
- For large parts, a 0.6 mm nozzle with 0.3 mm layers saves the most time. The hotend melts less than the H series, so check maximum flow.
- Use a brim, and plate adhesive approved for Bambu plates, on large PETG parts.
- "Cancel object" stops working above 64 objects on a plate.
- Watch the start of long single-colour jobs. The blob detector only engages at the purge station, and there is no spaghetti detection.

## AMS

- One AMS lite **and** up to four AMS, AMS 2 Pro or AMS HT units can work together, for up to 19 colours. This differs from the A1. With a box-type AMS attached, one AMS lite slot is lost.
- The buffer is built in. Drying in an AMS 2 Pro needs its own power adapter.
- Keep ordinary TPU, damp PVA and other brands' fibre-filled filament out of the AMS lite.

## Nozzles, upgrades and upkeep

- Every nozzle and upgrade option, including cutting and drawing: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md)
- Maintenance and known issues: [references/upkeep.md](references/upkeep.md)

## A2L or something else?

| Need | Better |
|---|---|
| Parts up to 256 mm | A1: smaller, cheaper, hotter bed |
| Large ABS, ASA, PC or nylon | H2S or another H series printer with a heated chamber |
| Tall, slim, fast parts | A CoreXY printer |

## Sources

- [Bambu A2L specification](https://bambulab.com/en/a2l/specs), [Bambu A2L FAQ](https://bambulab.com/en/a2l/faq), [buying guide with clearances](https://bambulab.com/en/support/buying-guide?id=904693366506729472&page=1), [spec sheet with materials](https://store.bblcdn.com/s7/mqxkp/c59dc3c5d00e4c8284872e2304018c4f/npdf.pdf)
- [400-hour independent test](https://www.cnckitchen.com/blog/bambu-a2l-my-honest-review-after-400-hours), [specs and AMS rules](https://bambuhub.net/printers/a2l), [known issues](https://printer-hub.com/posts/bambu-lab-a2l-known-issues)
- Last checked 26 December 2026. The safe design size, splitting advice and size limits per material are practice, not specification.
