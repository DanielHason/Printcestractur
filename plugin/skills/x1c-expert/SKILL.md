---
name: "x1c-expert"
description: "Bambu Lab X1 Carbon (X1C) specialist - the former flagship, now out of production. Covers build limits and the blocked corner, lid and door rules, bed heat by mains voltage, Micro Lidar, fibre filament, AMS, slicing, maintenance, used-buying checks and support dates. Use for any question or job on an X1C or X1 Carbon Combo, for Bambu Studio settings on it, when a design must fit or be sliced for it, or when someone asks whether to keep, buy or replace one."
---

# X1C expert

An enclosed single-nozzle CoreXY printer with hardened parts, a laser scanner and no chamber heater. Best at: PLA to nylon with fibre, in small and medium parts. Production ended on 31 March 2026, but it remains a capable printer with years of support left.

## Limits

| Item | Value |
|---|---|
| Nominal build volume | 256 × 256 × 256 mm |
| Usable with the stock profile | 256 × 256 × 250 mm, minus an 18 × 28 mm corner at the front left |
| Nozzle | 300 °C |
| Bed | **110 °C on 220 V, 120 °C on 110 V** |
| Chamber | Enclosed, warmed only by the bed |
| Stock nozzle | 0.4 mm hardened steel, hardened gears |
| Peak flow | 32 mm³/s in Bambu's test with ABS at 280 °C |
| Top speed / acceleration | 500 mm/s, 20,000 mm/s² |
| Size and weight | 389 × 389 × 457 mm, 14.1 kg |
| Room | 10–30 °C |

Some articles have the bed voltages the wrong way round. The values above are from Bambu's data sheet. Ask for the mains voltage when a material needs more than 110 °C.

**The blocked corner decides large parts.** As on the P1S, one side of a rectangular part must be 238 mm or less. Full height and full bed need a changed cutter stopper, and work only without the AMS.

Safe design size: 236 × 246 × 240 mm. Bed size for the mesh check in `design-qc`: 256 × 256 × 250 mm, and check the corner by hand.

## Lid, door and fans

| Material | Lid and door | Why |
|---|---|---|
| PLA, TPU | Lid off or door open when the bed is above 45 °C | Trapped heat softens the filament and is a main cause of clogs |
| PETG | Closed in a cool room; open on long prints | Same reason, less urgent |
| ABS, ASA, PC, nylon, PET-CF | Closed, no draughts, 15–20 min soak with the bed at maximum | Even warmth prevents lifting |

Turn the auxiliary fan off for ABS, ASA, PC and nylon.

## Micro Lidar

It scans the first layer and measures flow. Use it, but know its limits:

- It can misread very dark, shiny or unusual plates and filament. If the first layer looks right, trust your eyes over the alarm.
- Run flow calibration on a standard Bambu plate. Third-party textures can confuse it, and so can a bright light aimed at the bed.
- Clean the lens when an error appears, and every 3–5 days during regular ABS printing.

## Materials

Everything needed for abrasive filament is fitted. Fibre-filled PLA, PETG and nylon run on the stock printer, preferably with a 0.6 mm nozzle for nylon and PET. PPS needs 310 °C or more and is not possible. Per-material ratings are in each filament skill.

## AMS

- Up to four units and 16 colours: AMS, AMS 2 Pro and AMS HT can be mixed. AMS lite does not work.
- One unit needs the filament buffer. Two or more need the AMS Hub. For drying, each AMS 2 Pro needs its own power adapter.
- Ordinary TPU and other brands' fibre-filled filament go on the external spool.

## Slicing, nozzles and upkeep

- General goals, walls and first layer: the `x2d-expert` slicing reference, without its two-nozzle section. Single-nozzle supports and colour waste: the `p1s-expert` slicing reference.
- Every nozzle and upgrade option: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md)
- Maintenance, faults, support dates and buying used: [references/upkeep.md](references/upkeep.md)

## Keep it or replace it?

Keep it while it prints well: parts and support are promised into 2031. Replace it when large ABS, nylon or PC parts fail for lack of chamber heat, or when clean two-material supports matter: that is the X2D. For ordinary printing, a P2S does the same work with less attention to the lid.

This skill covers the X1 Carbon. The plain X1 shipped with a stainless nozzle, and the X1E has a heated chamber: check their own specifications.

## Sources

- [Bambu X1 Carbon data sheet](https://public-cdn.bambulab.com/store/bambulab-X1-carbon-tech-specs.pdf), [specs, blocked area and firmware](https://bambuhub.net/printers/x1c), [print volume limits](https://wiki.bambulab.com/en/knowledge-sharing/print-volume-limitations), [Bambu filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [Review with AMS and used-buying notes](https://bambureviews.com/posts/bambu-x1-carbon-review/), [end-of-life dates](https://ozfdm.com.au/blogs/knowledge-base/bambu-lab-x1-carbon-the-complete-australian-review), [clog causes](https://filamino.com/blog/bambu-lab-troubleshooting-common-errors-and-how-to-fix-them)
- Last checked 26 December 2026. Soak times, the safe design size and fan advice are practice, not specification.
