---
name: "p2s-expert"
description: "Bambu Lab P2S specialist - build limits, cooling and heating airflow modes, PETG airflow fixes, chamber warmth, servo extruder, quick-swap nozzles, AMS 2 Pro and AMS HT, plates, slicing, quality, speed, maintenance and known issues. Use for any question or job on a P2S or P2S Combo, for Bambu Studio settings on it, when a design must fit or be sliced for the P2S, or when comparing it with the P1S or X2D."
---

# P2S expert

An enclosed single-nozzle CoreXY printer that switches its own airflow between cooling and heat-keeping. Best at: everyday PLA and PETG with the door shut, and fibre-filled filament without upgrades. It keeps heat in but does not make it, so large ABS and nylon parts remain difficult.

## Limits

| Item | Value |
|---|---|
| Build volume | 256 × 256 × 256 mm; one hands-on review reports no blocked corner, so confirm in Bambu Studio for edge-to-edge parts |
| Nozzle / bed | 300 / 110 °C |
| Chamber | No heater; Bambu advertises readiness for 50 °C inside |
| Stock nozzle | 0.4 mm hardened steel with hardened gears; 0.2, 0.6 and 0.8 mm available |
| Peak flow | 40 mm³/s in Bambu's test with ABS at 280 °C |
| Top speed / acceleration | 600 mm/s, 20,000 mm/s² |
| Size and weight | 392 × 406 × 478 mm, 14.9 kg |
| Space around it | 10 cm behind for the exhaust |
| Room | 10–30 °C, humidity under 85% |

Safe design size: 246 × 246 × 246 mm. It leaves room for a brim. Bed size for the mesh check in `design-qc`: 256 × 256 × 256 mm.

## Airflow decides most results

| Mode | What happens | Bambu assigns |
|---|---|---|
| Cooling | Outside air comes in, warm air leaves at the back | PLA, TPU |
| Heating | Intake shut, warm air circulates through the filter | PETG, ABS, ASA, PC, nylon |

- PLA can print with door and lid closed when the room is below 30 °C. In a cold room the incoming air can lift PLA corners: raise the bed 5 °C, add a brim, or lower the auxiliary fan.
- PETG is the disputed case, because heating mode limits cooling. Read [references/airflow.md](references/airflow.md) before advising on poor PETG overhangs, or on PLA and PETG in one print.
- The lift handles are air intakes. Side accessories must not cover them, and the back needs its gap.
- For ABS, ASA, PC and nylon: door and lid closed, bed at 100–110 °C, 15–20 minutes of soak before large parts.

## Extruder and nozzle

- The servo extruder pushes harder than the P1S and notices clogs and grinding. A sensor measures flow, so automatic flow calibration is available: use it for each new filament.
- An "extruder overload" message usually means a partial clog, damp filament, a tight tube or a flow limit set too high. Lower the maximum flow to 12–14 mm³/s while you look for the cause.
- Nozzles release with one clip. If one sticks, warm it first; owners report that residue bonds it when cold. Follow Bambu's guide, and mind the heat.
- P2S nozzles also fit the H2D, but not the A1. P1S hotends do not fit.
- Use 0.6 mm for nylon and PET with fibre. Never use 0.2 mm for filled filament.

Every nozzle and upgrade option, with what fits and what it changes: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md). Read it whenever nozzle size, high flow, fibre or accessories come up.

Material ratings are in the "Printer fit" table of each filament skill.

## AMS

- Up to four AMS 2 Pro and four AMS HT: 20 slots. The first AMS also works.
- **The buffer is easy to miss.** Only the Combo includes the P2S filament buffer. Someone who adds an AMS to a standalone P2S must buy it.
- The printer can power drying in one AMS 2 Pro while it is idle. Drying during a print, or in several units, needs separate power adapters.
- Ordinary TPU goes on an external spool that bypasses the buffer. Only "TPU for AMS" may use the AMS.
- Keep damp PVA and BVOH, and other brands' fibre-filled filament, out of the AMS.
- Spools must be 50–68 mm wide and 197–202 mm across. Fit rings to cardboard spools.

## Slice, maintain, repair

- General goals, walls and first layer: the `x2d-expert` slicing reference, without its two-nozzle section
- Supports and colour waste with one nozzle: the `p1s-expert` slicing reference
- Maintenance and known issues: [references/upkeep.md](references/upkeep.md)

Before slicing, confirm the P2S profile, the nozzle size, the plate type and the airflow mode for each filament.

## P1S, P2S or X2D?

| Need | Better |
|---|---|
| Lowest price for PLA, PETG and small ABS parts | P1S |
| Closed-door PLA, fibre, quick nozzle changes | P2S |
| Large ABS, ASA, PC or nylon parts | X2D: heated chamber |
| Clean supports without purging | X2D: second nozzle |

The P2S, like the P1S, uses one nozzle, so multi-colour prints purge just as they do there.

## Sources

- [Bambu P2S specifications](https://bambulab.com/en/p2s/specs), [Bambu P2S FAQ](https://wiki.bambulab.com/en/p2s/manual/p2s-faq), [P2S user manual, May 2026](https://csm.bblcdn.com/hub/9425242c00344b0e801b6179f9a243aa.pdf)
- [Filament and AMS rules](https://filamentfinders.com/best-picks/filament-for-bambu-lab-p2s/), [hands-on review](https://the3dshelf.com/bambu-lab-p2s/), [known issues](https://printer-hub.com/posts/bambu-lab-p2s-known-issues), [cold-air experience](https://andronio.me/2026/02/25/the-bambu-lab-p2s-a-painful-journey/)
- Last checked 25 December 2026. Soak times, the safe design size and PLA cold-room fixes are practice, not specification.
