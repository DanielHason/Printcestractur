---
name: "h2c-expert"
description: "Bambu Lab H2C specialist - the large H series printer with the Vortek system, a fixed left hotend plus a rack of up to six swapping induction hotends. Covers limits per nozzle, hotend planning, left and right material rules, chamber heat, AMS connection, TPU, slicing, waste, laser and cutting, maintenance and known issues. Use for any question or job on an H2C, for planning multi-colour or multi-material prints on one, for Bambu Studio settings on it, or when a design must fit the H2C."
---

# H2C expert

A large enclosed CoreXY printer with two nozzle positions. The left hotend stays on the toolhead. The right one is swapped from a rack of up to six, each heated by induction. Best at: three to seven materials or colours with little waste, plus full engineering heat. It saves plastic more than time.

## Limits

| Item | Value |
|---|---|
| Left nozzle only | 325 × 320 × 320 mm |
| Right nozzles only | 305 × 320 × 325 mm |
| Both sides in one print | 300 × 320 × 320 mm |
| Nozzle / bed / chamber | 350 / 120 / 65 °C |
| Hotends | 1 left, up to 6 in the rack. Two can be active at a time |
| Size and weight | 492 × 514 × 626 mm, 32.5 kg |
| Space | About 900 × 1020 × 1100 mm with several AMS units |
| Room | 10–30 °C |

Some Bambu pages give 325 mm height for all modes, others 320 mm whenever the left nozzle is used. Plan with 320 mm. The total of 330 mm is the reach of both sides together, never the size of one part.

Safe design size: 290 × 305 × 305 mm for multi-material, 310 × 305 × 305 mm for the left nozzle alone. Bed size for the mesh check in `design-qc`: 300 × 320 × 320 mm, or 325 × 320 × 320 mm for left-only prints.

## Airflow and chamber

| Mode | What happens | Use for |
|---|---|---|
| Cooling | Top vent and rear exhaust open, outside air comes in | PLA, TPU, and PETG without chamber heat |
| Heating | All vents shut, warm air circulates through filter and heater; auxiliary fan off | ABS, ASA, PC, nylon, fibre-filled engineering grades |

The printer switches by itself when chamber heat is requested, so PLA and PETG print with the door closed. Keep the top vent and the rear exhaust free: an AMS, riser or shelf must not cover them.

Bambu's own profiles use a 60 °C chamber for ABS, ASA, PC and fibre-filled nylon, and 65 °C for PPS-CF. Heating the large chamber takes time. For large parts let it soak for 15–30 minutes after reaching temperature. Let the closed chamber cool below 50 °C before opening the door.

## Plan the hotends first

1. List materials, then colours. Give each one a hotend: up to seven without purging the nozzle.
2. Put the model's main material on one side and the support interface on the other. This is the fastest pairing.
3. **All hotends in a print must have the same diameter.** The 0.2 and 0.6 mm hotends in the box are for whole prints at that size. Bambu estimates mixed sizes for February 2027, or March 2027 with a Filament Track Switch: check the release notes.
   Standard and high-flow hotends of one size can work together.
4. Count what the user owns. The box has four 0.4 mm induction hotends plus one 0.2 and one 0.6 mm, so five colours at 0.4 mm are possible at once with the left nozzle. Seven need two more.
5. Colours beyond the hotends purge as on any other printer. Put the rarest colours there.
6. A small prime tower is still printed. Leave room for it.

## Which side takes what

| Material | Side |
|---|---|
| PET-CF, PPA-CF, PPS-CF | **Left only**: these brittle filaments can snap in the tube on the right side |
| TPU 85A | **Right only**, standard 0.6 or 0.8 mm hotend. It clogs the left one |
| TPU 90A and 95A HF | Either side, standard 0.4 mm or larger. Left from firmware 01.02.00.00 |
| Soft TPU with a rigid material | TPU right, rigid left. The rack alone cannot mix them, because TPU cannot be unloaded automatically |
| Everything else | Either side |

Some shops list 85A as unsupported; the table follows Bambu's guide. Reports of TPU trouble on the H2C are frequent. Use current firmware and 0.6 mm, print 30–50% slower, and test before a long job. Per-material ratings are in each filament skill.

**Do not mix hot and cool materials.** Bambu's guide rules out jobs that combine a high-temperature filament (ABS, ASA, PC, nylon, PET, PPA, PPS) with a low-temperature one (PLA, PETG, TPU, PVA). Since version 2.9.1 Bambu Studio only warns about it, so check it yourself. So support for ABS or nylon must be a high-temperature material too.

**PVA:** works with PLA on either side. Never print PVA on one side and PETG on the other: the hot bed softens the PVA and clogs it.

## AMS

- The upper inlet feeds the right side, the lower inlet the left. Bambu suggests AMS 2 Pro on the upper one.
- Up to four AMS 2 Pro and eight AMS HT: 25 colours. AMS lite does not work.
- A Filament Track Switch lets any slot reach either side.
- Fibre-filled PET, PPA, PPS and PA6-CF do not go through an AMS: external dry feed to the left.

## Slicing, nozzles and upkeep

- General goals, walls, first layer and supports with a second nozzle: the `x2d-expert` slicing reference. Unlike the X2D, both sides here are direct drive at full speed.
- Every hotend and upgrade option: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md)
- Maintenance and known issues: [references/upkeep.md](references/upkeep.md)

## H2C or something else?

| Need | Better |
|---|---|
| Two materials, or model plus support | H2D: simpler, same result |
| Largest single part | H2S |
| Fast colour changes, mixed nozzle sizes today, soft TPU | H3C |
| Many colours up to 256 mm | P3C |

## Sources

- [H2C buying guide with specification](https://bambulab.com/en-us/support/buying-guide?page=3), [H2C user manual](https://csm.bblcdn.com/hub/eff78da43720461787dc8bbe5fa0372d.pdf), [specs, hotends and AMS](https://bambuhub.net/printers/h2c), [volumes per mode](https://www.envirolaser3d.com/blogs/news-and-insights/bambu-lab-h2c-vs-h2d)
- [Side rules per filament](https://wiki.bambulab.com/en/h2c/h2c-filament-printing-guide), [TPU sides and nozzles](https://wiki.bambulab.com/en/h2/h2d-tpu-printing-guide), [mixed-size dates](https://3dbite.com/mixed-nozzle-sizes-coming-to-bambu-h2d-h2c-x2d/), [comparison with the H3C](https://eolasprints.com/en-de/blogs/advanced-3d-printing/bambu-lab-h2c-vs-h3c), [induction hotend limits](https://ultimate3dprintingstore.com/products/bambu-lab-induction-hotend-h2c), [independent review](https://www.tomshardware.com/3d-printing/bambu-lab-h2c-review), [H2 air system](https://wiki.bambulab.com/en/h2/manual/cooling-fan-system)
- Last checked 26 December 2026. Soak times and safe design sizes are practice, not specification.
