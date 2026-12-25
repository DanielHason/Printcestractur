# P2S airflow and PETG

## What is agreed

- The printer picks a mode from the filament. Its start code compares the filament's softening temperature with 50 °C: at or below goes to cooling, above goes to heating.
- PETG is above 50 °C, so it prints in heating mode. Bambu's manual lists it there, and a Bambu representative called this intended.
- The manual says the mode can also be chosen by hand, in the air-condition settings on the printer's screen.

## What is disputed

Many owners report weaker PETG overhangs and bridges in heating mode. Some articles say there is no manual switch, which contradicts the May 2026 manual. Firmware changes often, so look at the user's own screen before repeating either claim.

## Decide by symptom

| Symptom | Likely | Do |
|---|---|---|
| Curled or drooping PETG overhangs | Too little cooling | Steps below |
| PETG layers split, or corners lift | Too much cooling | Stay in heating mode, reduce fans, keep the door shut |
| Good walls, strings everywhere | Damp filament | Dry it; airflow is not the cause |

## Fix weak PETG cooling, gentlest first

1. Dry the spool and slow down overhangs and bridges.
2. Open the door for the print.
3. Select cooling mode on the printer's screen, if the firmware offers it.
4. In a **copy** of the PETG profile, set the softening temperature to 50 °C or lower. Two owners confirmed that this restores cooling mode. Name the copy clearly, because the value is false on purpose.
5. Custom start code (`M145 P0` selects cooling) is the last resort. Results were mixed, and a slicer update may change it.

Test with a small overhang tower, not with the real part. Cooling mode with cold room air can cause the opposite fault, so change one thing at a time.

## PLA and PETG in one print

The mode and auxiliary fan are set once for the whole print, from the filament with the lowest softening temperature. With PLA in the job the printer therefore runs in cooling mode, and PETG gets the same air. That suits PLA parts with a PETG interface. For PETG parts with a PLA interface, watch the PETG for lifting and splitting.

An auxiliary fan value of 0 can mean "automatic" instead of "off". Owners who wanted it almost off used 1%.

## Sources

- [P2S user manual, May 2026](https://csm.bblcdn.com/hub/9425242c00344b0e801b6179f9a243aa.pdf)
- Bambu Studio reports: [PETG cooling](https://github.com/bambulab/BambuStudio/issues/8801), [earlier report](https://github.com/bambulab/BambuStudio/issues/8738), [mixed PLA and PETG](https://github.com/bambulab/BambuStudio/issues/9775)
- [Owner's airflow findings](https://andronio.me/2026/02/25/the-bambu-lab-p2s-a-painful-journey/)
