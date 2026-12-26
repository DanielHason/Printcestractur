---
name: "h2s-expert"
description: "Bambu Lab H2S specialist - the large single-nozzle H series printer with a 340 x 320 x 340 mm volume, 350 C nozzle and 65 C heated chamber. Covers limits, airflow and chamber heat, large engineering parts, PPS, AMS, laser and cutting options, slicing, maintenance and known issues. Use for any question or job on an H2S, H2S Combo or H2S Laser, for large ABS, PC, nylon or fibre parts, for Bambu Studio settings on it, or when a design must fit the H2S. For two nozzles see h2d-expert."
---

# H2S expert

A large enclosed CoreXY printer with one hot nozzle and an actively heated chamber. Best at: big engineering parts in one piece. It has the largest single-part volume of the H2 series, because no space is lost to a second nozzle.

## Limits

| Item | Value |
|---|---|
| Build volume | 340 × 320 × 340 mm |
| Nozzle / bed / chamber | 350 / 120 / 65 °C |
| Stock nozzle | 0.4 mm hardened steel, hardened gears, servo extruder |
| Peak flow | 40 mm³/s standard, 65 mm³/s with the optional high-flow hotend (Bambu's ABS test) |
| Speed | 1,000 mm/s travel, 600 mm/s printing in Bambu's test, 20,000 mm/s² |
| Size and weight | 492 × 514 × 626 mm, 30 kg |
| Space Bambu asks for | 800 × 1020 × 1050 mm; 1100 mm wide with an AMS at the side |
| Room | 10–30 °C, humidity under 85% |

Safe design size: 325 × 305 × 325 mm. Bed size for the mesh check in `design-qc`: 340 × 320 × 340 mm.

## Airflow and chamber

| Mode | What happens | Use for |
|---|---|---|
| Cooling | Top vent and rear exhaust open, outside air comes in | PLA, TPU, and PETG without chamber heat |
| Heating | All vents shut, warm air circulates through filter and heater; auxiliary fan off | ABS, ASA, PC, nylon, fibre-filled engineering grades |

The printer switches by itself when chamber heat is requested, so PLA and PETG print with the door closed. Keep the top vent and the rear exhaust free: an AMS, riser or shelf must not cover them.

Bambu's own profiles use a 60 °C chamber for ABS, ASA, PC and fibre-filled nylon, and 65 °C for PPS-CF. Heating the large chamber takes time. For large parts let it soak for 15–30 minutes after reaching temperature. Let the closed chamber cool below 50 °C before opening the door.

## Design for large hot parts

- Shrinkage grows with length. A 300 mm ABS part shrinks by about 2 mm: scale from a measured test piece, not from a table.
- Round bed-side corners by 5 mm or more, keep walls even, and prefer ribs to solid blocks.
- A heated chamber reduces warping, but does not cancel it. Owners still report lifted corners on very large ABS parts. A glass-fibre grade, a brim and a full soak help most.
- Do not mix up size and strength: split parts at natural joints when the pieces print in a better orientation.
- Long prints: plan inserts and pauses early, and keep single points of failure small.

## Materials

The widest range of the single-nozzle printers: PLA to PC, nylon, PPA, PET and PPS, plain or with fibre. Per-material ratings are in each filament skill. PPS-CF is in `filament-ppa-cf`.

TPU: external spool or a feeding aid, chamber heat off.

## AMS

- Up to four AMS 2 Pro and eight AMS HT: 24 colours. The first AMS works without drying. AMS lite does not.
- The printer can power drying in one AMS 2 Pro. AMS HT has its own supply.
- PET-CF, PPA-CF, PA6-CF and PPS-CF do not go through any AMS, according to Bambu's fibre guide. Use a dry box and external feed.
- One nozzle, so colour changes purge. Clear the purge chute on long multi-colour jobs.

## Slicing, nozzles and upkeep

- General goals, walls and first layer: the `x2d-expert` slicing reference, without its two-nozzle section. Single-nozzle supports and colour waste: the `p1s-expert` slicing reference.
- Start with 0.6 mm and 0.3 mm layers for large functional parts.
- Every nozzle and upgrade option, including laser and cutting: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md)
- Maintenance and known issues: [references/upkeep.md](references/upkeep.md)

## H2S or something else?

| Need | Better |
|---|---|
| Parts up to 256 mm | X2D: heated chamber, less space and cost |
| Clean supports or two materials at this size | H2D |
| Many materials with little waste at this size | H2C or H3C |
| Large PLA and PETG only | A2L |

## Sources

- [Bambu H2S specification](https://bambulab.com/en-us/h2s/tech-specs), [Bambu H2S FAQ](https://wiki.bambulab.com/en/h2/manual/h2s-faq), [H2S introduction with airflow](https://wiki.bambulab.com/en/h2s/manual/h2s-intro), [H2 air system](https://wiki.bambulab.com/en/h2/manual/cooling-fan-system)
- [Specs and chamber profiles](https://bambuhub.net/printers/h2s), [flow figures](https://bikmantech.com/blogs/blogs/bambu-lab-h2s-complete-user-guide-and-tips-1), [owner report on warping](https://forum.bambulab.com/t/h2s-i-cannot-prevent-my-prints-from-warping/214871)
- Last checked 26 December 2026. Soak times, the safe design size and large-part advice are practice, not specification.
