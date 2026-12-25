# Bambu Studio by version

What each version added or fixed that changes a design, a setting or a diagnosis. It covers every Bambu Studio release note on Bambu's wiki, from 1.7 to 2.9.2.65 of December 2026.

Ask for the version when a feature is missing or slicing misbehaves: Help, About. If the user runs something newer than 2.9.2.65, read the newer notes in the [release list](https://wiki.bambulab.com/en/software/bambu-studio/release) first.

## First version for each printer

A project may open in an older version, but without a proper profile.

| Printer | Version |
|---|---|
| X1C, P1S | 1.7 or later |
| A1 mini | 1.7.6; with a box-type AMS 2.3.0.70 |
| A1 | 1.8.2; with a box-type AMS 2.3.0.70 |
| H2D | 2.0.0 |
| H2S | 2.2.1 |
| P2S | 2.3.0, but **not 2.5.3** (see problems below) |
| H2C | 2.4.0 |
| X2D | 2.5.3 |
| A2L | 2.7.1 |
| H3C | 2.9.1 |
| P3C | 2.9.2 |

## Useful when designing

| Need | Feature | From |
|---|---|---|
| Accurate shaft and screw holes | Auto circle contour-hole compensation. Not together with X-Y compensation | 2.0.0 |
| Accurate outside sizes | Precise wall, in developer mode | 2.1.0 |
| Exact height that is not a multiple of the layer | Precise Z height. Needs 6 layers or more | 1.9.1 |
| ABS, ASA or nylon comes out small | Shrinkage percentage in the filament settings. Scales X and Y, not Z. Correct for painted parts from 2.9.2 | 1.10.0 |
| Two materials that must hold together | Interlocking beam | 2.0.0 |
| Walls peel away from infill | Outer wall and infill interlocking | 2.4.0 |
| Stronger without a full extra wall | Alternate extra wall | 2.7.1 |
| Infill, walls or shells in another filament or nozzle | Filament per feature, in developer mode, per object | 2.4.0 |
| Split a part for a small bed | Cut tool with dovetail and snap connectors; keeps painted colours | 1.8.2, colours 2.7.1 |
| Lifting corners without a full brim | Brim ears, automatic or placed by hand | 1.10.0 |
| Tall, thin part | Speed and acceleration limits that fall with height | 2.2.0 |
| Texture or grip on chosen faces | Fuzzy skin painting; more textures from 2.5.3 | 2.2.0 |
| Magnets, nuts or inserts | Pause points shown on the progress bar. H2S first, others by firmware | 2.8.2 |
| Instructions for a multi-part product | Assembly guide from a STEP file, exported as PDF or video | 2.8.2 |

## Useful when slicing

| Need | Feature | From |
|---|---|---|
| Cleaner underside without a support material | Ironing on the support interface | 2.5.0 |
| Better contact under slopes with a support material | "Z covering XY" | 2.3.0 |
| Better grip on the first layer | Separate first-layer infill width; Bambu suggests 0.55 mm for a 0.4 mm nozzle. Keep the walls normal | 2.9.1 |
| Even shine on silk or glossy parts | Consistent surface, in developer mode; "Don't slow down outer wall" | 2.5.0, 2.3.0 |
| Less waste when colours change only high up | "No sparse layers" prime tower, in developer mode. Experimental, may string | 2.8.2 |
| Prime tower breaks between unlike materials | Tower interface features, in developer mode, on H2D, H2C and X2D | 2.5.3 |
| More colours than spools | Colour mixing. Near-vertical walls only, best with several nozzles | 2.5.3 |
| Drying while printing, at a lower temperature | AMS 2 Pro and AMS HT, on H2D from 2.5.0, on H2S, H2C and P2S from 2.5.3 | see left |
| One failed part on a full plate | Skip it. The H2S and P2S also skip its purge | 2.3.0 |

## Defaults that surprise people

- **Tree supports** have been the default since 2.0.0.
- With a support material, Bambu Studio offers its tested set: hybrid tree, interlaced rectilinear pattern, one outer wall, no bottom interface. Accept it.
- **Elephant foot compensation** was set in 1.8.4 to 0.15 mm on the X and P series, 0.075 mm on the A1 and 0 on the A1 mini. Check the value before trusting a tight fit at the bed.
- Scarf seam has been off by default since 1.10.1. Turn it on per filament for round parts.
- The Cool Plate SuperTack is for PLA, PETG, PET and PVA. Do not print Support for PLA/PETG directly on it as a first layer.

## Problems that an update fixes

| Symptom | Version |
|---|---|
| **P2S nozzle stays hot after printing** | Sliced with 2.5.3. Update, and slice old files again: fixed in 2.6.0 |
| H2C always prints from the left nozzle in filament-saving mode | Fixed in 2.6.0 |
| H2C ignores the chosen nozzle, or shows left and right swapped | Fixed in 2.9.2 |
| Tree supports start in mid-air | Fixed in 2.8.2 |
| Brim vanishes after changing shrinkage; counterbore bridges missing | Fixed in 2.9.1 |
| PETG support interface printed too cold | Fixed in 2.9.1 |
| Nozzle temperature jumps back after the first layer | Fixed in 2.9.2 |
| H2D purges badly with an old custom filament | Made before 2.1.0: create it again |
| X2D preview shows the auxiliary fan at 100% with ABS | Display fault only in 2.9.2; the print is not affected |
| Windows 11 blocks the program | Use 2.9.2.65 |

A project carries its old settings along. After an update, load the current printer and process preset instead of trusting the file.

## Sources

- Bambu's release notes: [full list](https://wiki.bambulab.com/en/software/bambu-studio/release), [2.9.2](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-9-2), [2.9.1](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-9-1), [2.8.2](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-8-2-60), [2.7.1](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-7-1), [2.6.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-6-0), [2.5.3](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-5-3), [2.5.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-5-0), [2.4.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-4-0), [2.3.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-3-0), [2.2.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-2-0), [2.0.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-2-0-0), [1.10.0](https://wiki.bambulab.com/en/software/bambu-studio/release/release-note-1-10-0)
- Last checked 26 December 2026.
