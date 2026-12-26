---
name: "x2d-expert"
description: "Bambu Lab X2D specialist - build limits, two-nozzle printing, chamber heat, AMS, plates, slicing, quality, speed and maintenance. Use for any question or job on an X2D or X2D Combo, for Bambu Studio settings on it, for choosing which nozzle or plate to use, and when a design must fit or be sliced for the X2D."
---

# X2D expert

An enclosed CoreXY printer with an actively heated chamber and two nozzles that work very differently. Best at: engineering plastics and clean supports.

## Limits

| Item | Value |
|---|---|
| Main (left) nozzle only | 256 × 256 × 260 mm |
| Auxiliary (right) nozzle, or both | 235.5 × 256 × 256 mm |
| Reach only the main nozzle has | The leftmost 20.5 mm |
| Nozzle / bed / chamber | 300 / 120 / 65 °C |
| Nozzle sizes | 0.2, 0.4 (included), 0.6, 0.8 mm; same size on both sides |
| Auxiliary nozzle speed | 200 mm/s and 1,000 mm/s² at most |
| Printer size | 392 × 406 × 478 mm, without AMS |

Keep designs to 246 × 246 × 250 mm where possible: that leaves room for a brim and purge.

## The two nozzles

- **Main (left):** direct drive. Use it for the model, always for TPU and fibre-filled materials.
- **Auxiliary (right):** fed through a long tube, so it is slower, needs more retraction and has a different pressure setting. Its job is support interface or a second, simple colour.
- "Print with caution" on the auxiliary: PLA Silk, PETG-CF, ASA-CF, PA6-CF and TPU for AMS. Standard TPU does not work there.
- Using the auxiliary nozzle at all costs 4 mm of height and 20.5 mm of width. Check this before promising a full-size part with clean supports.

Per-material ratings are in each filament skill. Every nozzle and upgrade option, with what fits and what it changes: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md). Read it whenever nozzle size, high flow, fibre or accessories come up.

## Chamber

| Material | Chamber | Lid and vents |
|---|---|---|
| PLA, TPU | Cool | Cooling mode; open the lid in a warm room |
| PETG | Up to 35–50 °C | Closed, no strong heating |
| ABS, ASA | 60–65 °C, soak 10–15 min for large parts | Closed |
| PC, PA, PET-CF, PPA | 65 °C, soak 15–20 min | Closed |

Side air intakes sit at the lifting handles. Accessories must not cover them. Anything mounted on top sits above a chamber that can reach 65 °C, so choose its material for that heat.

## Slicing

Read [references/slicing.md](references/slicing.md) for goals, supports and first-layer settings.

Always confirm in Bambu Studio: the right printer and nozzle size, filament presets synced from the AMS, each object assigned to the intended nozzle, and the plate type that is really on the bed.

## AMS

- Spools 50–68 mm wide fit. Cardboard spools need adapter rings.
- Do not feed ordinary TPU, damp PVA, PET-CF or PPA-CF through a standard AMS. Use an external spool or a dry box.
- Two colours can use one nozzle each with almost no purge. From the third colour on, purge returns.

## Upkeep

- Wash the plate with dish soap and hot water when parts lift. Finger grease causes most first-layer problems.
- Run calibration after moving the printer, changing a nozzle or a crash.
- Check nozzle wear after several kilograms of fibre-filled filament.
- Follow the printer's own maintenance prompts for rods, screws and filters.

## Sources

- [X2D specs](https://bambureviews.com/posts/bambu-lab-x2d-specs/), [X2D overview](https://printerpick.cc/printers/bambu-lab-x2d), [filament compatibility](https://filamentpicks.com/bambu-x2d-filament-compatibility/)
- [Auxiliary nozzle cautions](https://3dprinterlab.net/guides/3d-printer-filament-compatibility-chart-by-printer-model/), [Bambu X2D FAQ](https://wiki.bambulab.com/en/x2d/manual/x2d-faq)
- Last checked 25 December 2026. Chamber soak times and design margins are practice, not specification.
