---
name: "p1s-expert"
description: "Bambu Lab P1S specialist - build limits and the blocked corner, lid and door rules, chamber warmth, hardened upgrades, AMS, plates, slicing, quality, speed, maintenance and faults. Use for any question or job on a P1S or P1S Combo, for Bambu Studio settings on it, when a design must fit or be sliced for the P1S, when someone wants to print carbon or glass fibre on one, or asks whether to upgrade it."
---

# P1S expert

An enclosed single-nozzle CoreXY printer with no chamber heater. Best at: PLA, PETG, ABS and ASA at low cost. You manage the heat yourself with the lid and door, and the stock nozzle is not made for fibre.

## Limits

| Item | Value |
|---|---|
| Nominal build volume | 256 × 256 × 256 mm |
| Usable with the stock profile | 256 × 256 × 250 mm, minus an 18 × 28 mm corner at the front left |
| Nozzle / bed | 300 / 100 °C |
| Chamber | Enclosed, warmed only by the bed; about 45–55 °C reported during ABS |
| Stock nozzle | 0.4 mm stainless steel, steel extruder gears |
| Peak flow | 32 mm³/s in Bambu's test with ABS at 280 °C |
| Top speed / acceleration | 500 mm/s, 20,000 mm/s² |
| Size and weight | 389 × 389 × 458 mm, about 13 kg |
| Room temperature | 10–30 °C |

**The blocked corner decides large parts.** The toolhead needs it to cut filament. A rectangular part fits only if one side is 238 mm or less; a 250 × 250 mm plate does not fit, although the bed is 256 mm. Round or notch that corner, or split the part.

Full height and full bed are possible after folding down the cutter stopper, but one guide says that works only without the AMS. Treat it as a last resort; the steps are in the print-volume source below.

Safe design size: 236 × 246 × 240 mm. It leaves room for a brim.

Bed size for the mesh check in `design-qc`: 256 × 256 × 250 mm. The check does not know about the corner, so look at that by hand.

## Lid, door and fans

This is the setting people forget most, and the P1S cannot do it for you.

| Material | Lid and door | Why |
|---|---|---|
| PLA, TPU | Lid off or door open when the bed is above 45 °C | Warm air softens the filament before the nozzle and clogs it |
| PETG | Closed is fine in a cool room; open on long prints or in a warm room | Bambu's guide suggests opening above a bed of about 60–70 °C |
| ABS, ASA, PC, nylon | Closed, and draughts kept away | Warm, even air prevents lifting and cracks |

- **Soak:** for ABS and larger parts, run the bed at 90–100 °C with everything closed for 15–20 minutes first. The chamber follows the bed; it cannot be set to a number.
- **Auxiliary fan** (left side): helps PLA overhangs at speed. Turn it off for ABS, ASA, PC and nylon, and suspect it first if only one side of a part lifts.
- **Chamber fan and carbon filter:** reduces smell, but is not fume extraction. Ventilate the room for ABS and ASA.

## Fibre, glow and metal-filled filament

Do not run it on the stock parts. Fit **both** a hardened steel hotend and the hardened extruder gears; a new nozzle alone leaves the gears wearing. Hardened hotends come in 0.4, 0.6 and 0.8 mm. Use 0.4 mm for PLA-CF and PETG-CF, and 0.6 mm for nylon and PET with fibre. Never use 0.2 mm for filled filament.

The hotend is one piece, so changing size means changing the whole hotend with tools. Plan prints to avoid swapping often.

Every nozzle and upgrade option, with what fits and what it changes: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md). Read it whenever nozzle size, high flow, fibre or accessories come up.

Material ratings are in the "Printer fit" table of each filament skill.

## AMS

- Up to four units and 16 colours. The AMS 2 Pro and AMS HT also work, from printer firmware 01.08.00.00. Two or more units need the AMS Hub.
- Ordinary TPU goes on the external spool. Only "TPU for AMS" may use the AMS.
- Keep other brands' fibre-filled filament out of the AMS. Bambu's own PLA-CF, PETG-CF and PAHT-CF are the listed exceptions.
- One nozzle means every colour change purges plastic. See the slicing reference for ways to cut the waste.

## Slice, maintain, repair

- Settings and single-nozzle supports: [references/slicing.md](references/slicing.md)
- Maintenance and faults: [references/upkeep.md](references/upkeep.md)

## Keep it or replace it?

Keep a P1S that prints PLA, PETG, ABS or ASA well: the plastic comes out much the same. Move to a P2S for closed-door PLA, frequent fibre or easy nozzle changes. Choose an X2D for large ABS, nylon or PC parts, because only a heated chamber fixes those. Bambu still sold and supported the P1S when this was checked.

## Sources

- [Bambu P1 FAQ](https://wiki.bambulab.com/en/p1/manual/faq), [P1S specifications](https://wiki.bambulab.com/en/p1/manual/unboxing-p1s_combo), [print volume limits](https://wiki.bambulab.com/en/knowledge-sharing/print-volume-limitations), [Bambu filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [P1S specs and known issues](https://bambuhub.net/printers/p1s), [P1S and P2S compared](https://firstlayer.blog/bambu-lab-p2s-vs-p1s-what-changed-and-whether-it-is-worth-upgrading/), [nozzle guide](https://nozzlenotes.com/articles/printers/hardened-steel-vs-stainless-steel-nozzle-bambu), [P1S materials](https://spoolindex.com/articles/best-filament-for-bambu-p1s)
- Last checked 25 December 2026. Soak times, the safe design size and fan advice are practice, not specification.
