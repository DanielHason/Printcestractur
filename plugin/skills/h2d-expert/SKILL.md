---
name: "h2d-expert"
description: "Bambu Lab H2D specialist - the large two-nozzle H series printer, also covering the H2D Pro. Covers limits per nozzle mode, left and right nozzle rules, clean supports and two-material parts, chamber heat, AMS and Filament Track Switch, TPU, laser and cutting, slicing, maintenance and known issues. Use for any question or job on an H2D, H2D Combo, H2D Laser or H2D Pro, for Bambu Studio settings on it, or when a design must fit or be sliced for the H2D."
---

# H2D expert

A large enclosed CoreXY printer with two equal, direct-driven nozzles and an actively heated chamber. Best at: big two-material parts, engineering plastic with clean supports, and mixed rigid and flexible parts.

## Limits

| Item | Value |
|---|---|
| One nozzle | 325 × 320 × 325 mm |
| Both nozzles on one part | 300 × 320 × 320 mm |
| Reach of both together | 350 × 320 × 320 mm |
| Nozzle / bed / chamber | 350 / 120 / 65 °C |
| Stock nozzles | Two 0.4 mm hardened steel (H2D Pro: tungsten carbide) |
| Peak flow | 40 mm³/s standard, 65 mm³/s high flow (Bambu's ABS test) |
| Speed | 1,000 mm/s, 20,000 mm/s² |
| Size and weight | 492 × 514 × 626 mm, 31 kg |
| Room | 10–30 °C |

**The three widths matter.** The left nozzle cannot reach the right edge, and the right cannot reach the left. A single part wider than 325 mm is possible only with the same filament in both nozzles, using Bambu's guide for it. Some Bambu pages say 325 mm height for two-nozzle prints; the specification page says 320. Plan with 320.

Safe design size: 290 × 305 × 305 mm with both nozzles, 310 × 305 × 310 mm with one. Bed size for the mesh check in `design-qc`: 300 × 320 × 320 mm or 325 × 320 × 325 mm.

## The two nozzles

- They are identical, and hotends can be exchanged between sides. The left one lifts, the right one is fixed.
- **Mixed nozzle sizes work in one print**, from Bambu Studio 2.9.2 (24 November 2026), also with a Filament Track Switch. The rules and layer heights are in the `product-designer` setup reference. It is still being refined, and the size of supports and prime tower can differ from the preview: test a small piece first.
- Put the most used material on the right: the left lifting mechanism then wears less.
- One extruder motor serves both, so they take turns. The idle nozzle can ooze: keep the prime tower for precise parts.

| Material | Side |
|---|---|
| PPA-CF, PPS-CF, PET-CF | Left |
| TPU together with a rigid material | TPU on the right |
| TPU 85A | Right |
| TPU 90A and harder | Either side, from firmware 01.03.00.00 |

## Airflow and chamber

| Mode | What happens | Use for |
|---|---|---|
| Cooling | Top vent and rear exhaust open, outside air comes in | PLA, TPU, and PETG without chamber heat |
| Heating | All vents shut, warm air circulates through filter and heater; auxiliary fan off | ABS, ASA, PC, nylon, fibre-filled engineering grades |

The printer switches by itself when chamber heat is requested, so PLA and PETG print with the door closed. Keep the top vent and the rear exhaust free: an AMS, riser or shelf must not cover them.

Bambu's chamber targets for this printer, as published by one guide: 65 °C for ABS, ASA and PPS-CF, 60 °C for PC and fibre-filled nylon, 50 °C for PET-CF. Let large parts soak 15–30 minutes after the chamber reaches temperature. With PVA on a bed above 45 °C, open the door or the top.

## What the second nozzle is good for

1. **Support interface** in a partner material with no gap: nearly smooth undersides and little purge
2. **Rigid and soft in one part:** grips, seals, hinges. TPU bonds weakly to many plastics, so lock the materials together with undercuts
3. **Two colours** without purging. From the third colour on, purging returns
4. **Engineering supports:** ASA or ABS under nylon and PET-CF

Per-material ratings and pairs are in the filament skills.

## AMS

- AMS 2 Pro and AMS HT, up to 25 colours. AMS lite does not work.
- Each AMS normally serves one side. A Filament Track Switch, supported from firmware 01.04.00.00 (H2D Pro: 01.03.00.00), lets any slot reach either nozzle.
- Fibre-filled PET, PPA, PPS and PA6-CF do not go through an AMS: external dry feed.

## Slicing, nozzles and upkeep

- General goals, walls, first layer and two-nozzle supports: the `x2d-expert` slicing reference. The X2D's speed limit on its auxiliary nozzle does not apply here.
- Optional clumping detection adds a tower of 20 layers and blocks a strip along one edge of the plate, shown in the slicer. Leave room for it on full plates.
- Finish a multi-part project on one firmware version. A 2026 update changed how round holes are compensated, which changes fits.
- Every nozzle and upgrade option, including TPU, laser and cutting: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md)
- Maintenance and known issues: [references/upkeep.md](references/upkeep.md)

## H2D or something else?

| Need | Better |
|---|---|
| Two materials up to about 235 mm | X2D |
| One material, largest part | H2S |
| Three to seven materials with engineering heat | H2C |
| Many fast changes, more than two nozzle sizes, very soft TPU | H3C |

The H2D Pro is the same machine for businesses, with tungsten carbide nozzles, Ethernet and network security options.

## Sources

- [Firmware status by printer](https://bambuhub.net/bambu-firmware-tracker)
- [Bambu H2D specification](https://bambulab.com/en-us/h2d/tech-specs), [350 mm parts with two nozzles](https://wiki.bambulab.com/en/h2/print-350mm-model-dual-nozzle), [firmware history](https://wiki.bambulab.com/en/h2d/manual/h2d-firmware-release-history), [H2D user manual](https://csm.bblcdn.com/hub/4668d0ca43994ff3bff4b37f1a65c2e7.pdf), [H2 air system](https://wiki.bambulab.com/en/h2/manual/cooling-fan-system)
- [Specs, chamber targets and side rules](https://bambuhub.net/printers/h2d), [independent review](https://www.tomshardware.com/3d-printing/bambu-lab-h2d-review), [volumes explained](https://www.cnckitchen.com/blog/i-tested-the-bambu-lab-h2d-and-its-more-than-i-expected), [mixed sizes in Bambu Studio 2.9.2](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-9-2), [TPU sides and nozzles](https://wiki.bambulab.com/en/h2/h2d-tpu-printing-guide)
- Last checked 26 December 2026. Soak times and safe design sizes are practice, not specification.
