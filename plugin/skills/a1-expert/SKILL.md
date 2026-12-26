---
name: "a1-expert"
description: "Bambu Lab A1 specialist - the full-size open bed-slinger. Covers build limits, tall-part wobble, desk clearance, AMS lite and AMS rules, plates, slicing, quality, speed, maintenance, recall checks and faults. Use for any question or job on an A1 or A1 Combo, for Bambu Studio settings on it, when a design must fit or be sliced for the A1, or when someone wants to print ABS, nylon or fibre on one. For the smaller A1 mini use a1-mini-expert."
---

# A1 expert

An open printer with one nozzle and a bed that moves front to back. Best at: PLA, PETG and TPU up to 256 mm, with easy multi-colour. There is no enclosure, so heat-loving plastics are out, and tall parts ride on a moving bed.

## Limits

| Item | Value |
|---|---|
| Build volume | 256 × 256 × 256 mm |
| Nozzle / bed | 300 / 100 °C |
| Chamber | None: open frame, no filter |
| Stock nozzle | 0.4 mm stainless steel, hardened extruder gears |
| Peak flow | 28 mm³/s in Bambu's test with ABS at 280 °C |
| Top speed / acceleration | 500 mm/s, 10,000 mm/s² |
| Weight | 8.3 kg |
| Size | 465 × 410 × 430 mm on the current specification; older sheets say 385 mm wide |
| Room | 10–30 °C |

**Desk space:** the bed travels beyond the frame at the front and back. Bambu's FAQ adds up to about 695 mm of depth. Keep cables, walls and shelves out of that path, and leave about 50 mm between printer and AMS lite.

Safe design size: 246 × 246 × 240 mm. Bed size for the mesh check in `design-qc`: 256 × 256 × 256 mm.

## Design for a moving bed

The part itself is shaken front to back at every direction change. Height and a small footprint make that worse.

- Lay tall parts down, or split them. Above a height of about four times the narrowest base side, expect ripples or a knocked-over part.
- Turn thin walls and fins so their long side runs front to back.
- Tall part that must stand: 5–8 mm brim, outer wall acceleration of 3,000–5,000 mm/s², or the Silent speed mode.
- Heavy, solid parts load the bed drive. Use walls before infill.
- Bed adhesion matters more than on a CoreXY printer, because the part is moving.

## Materials

Bambu rates PLA, PETG, TPU and PVA as ideal, and ABS, ASA, PC, PA, PET and fibre-filled filament as not recommended. The bed reaches 100 °C, but that does not replace warm air: larger parts lift and split. If the job needs those plastics, offer PETG, a smaller part, or a service or friend with an enclosed printer.

Cold draughts also hurt PETG. Keep the printer away from open windows and air conditioning. Per-material ratings are in each filament skill.

Do not suggest a home-made enclosure for long hot prints without warning: the electronics were designed for open air.

## Slicing

General goals, walls and first layer: the `x2d-expert` slicing reference, without its two-nozzle section. Single-nozzle supports and colour waste: the `p1s-expert` slicing reference. What differs here:

- Real speeds are usually 200–300 mm/s. High travel speeds help little, because acceleration is half that of the P and X series.
- PETG looks better at 150–200 mm/s, or with maximum flow of 8–12 mm³/s for ordinary grades.
- The printer measures flow by itself. Leave flow calibration on when the filament changes.
- PLA needs no lid routine: open air already keeps it cool.

## AMS lite and AMS

- One AMS lite, four colours. **Or** up to four AMS, AMS 2 Pro or AMS HT units through the A Series AMS Hub, from firmware 01.07.00.00. The two systems cannot be combined.
- AMS lite is open to the air. PETG strings after days on it, so store and dry spools separately.
- Keep out of the AMS lite: ordinary TPU (95A and softer), PVA and BVOH that have taken up moisture, and fibre-filled filament. Bambu's own PLA-CF is accepted; sources differ on PETG-CF, and the filament guide does not recommend it.
- TPU goes on the external spool holder. Bambu lists 90A to 95A as usable, and 85A as not compatible.
- One nozzle, so every colour change purges.

## Nozzles, upgrades and upkeep

- Every nozzle and upgrade option: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md)
- Safety checks, maintenance and faults: [references/upkeep.md](references/upkeep.md). **Read the safety part first for any second-hand A1.**

## A1 or something else?

| Need | Better |
|---|---|
| Parts under 180 mm, small desk | A1 mini |
| PLA and PETG larger than 256 mm | A2L |
| ABS, ASA, PC or nylon | An enclosed printer: P1S, P2S or X2D |
| Tall, thin, fast parts | A CoreXY printer such as the P1S |

## Sources

- [Bambu A1 specification](https://us.store.bambulab.com/products/a1), [A1 data sheet](https://cdn-reichelt.de/documents/datenblatt/I200/BAMBU_LAB_A1_DB-EN.pdf), [A1 specs, limits and AMS rules](https://bambuhub.net/printers/a1)
- [Filament compatibility](https://expertextrusion.com/guides/bambu-lab-a1-filament-compatibility/), [AMS lite setup and space](https://expertextrusion.com/guides/bambu-lab-a1-ams-lite/), [settings](https://labs.themdcreations.com/blog/best-bambu-lab-a1-settings-pla-petg-tpu), [review with speeds](https://bambureviews.com/posts/bambu-lab-a1-review-2026/)
- Last checked 26 December 2026. The height rule, safe design size and orientation tips are practice, not specification.
