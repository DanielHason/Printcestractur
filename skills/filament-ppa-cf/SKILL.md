---
name: filament-ppa-cf
description: PPA-CF and PPA-GF, the high-temperature nylon family. Use whenever someone picks, buys, prints or troubleshoots PPA, asks which printer can print it, mentions PPS or PPS-CF, or needs the strongest and most heat-resistant part these printers can make.
---

# PPA-CF

The top end of what a 300 °C printer can make, and a good fit for the 350 °C printers: very strong, very stiff, with a deflection temperature of about 227 °C. Expensive and unforgiving.

## Choose it for

- Metal-replacement brackets and tooling
- Under-bonnet and high-heat parts

## Choose something else for

- Any part PAHT-CF or PET-CF can do: they are cheaper and easier
- Learning or iterating: prototype in PETG-CF first

## Printer fit

| Printer | Rating | Notes |
|---|---|---|
| X2D main nozzle | Possible, at the limit | Bambu lists the filament at 280–310 °C and the printer stops at 300. Run 290–300 °C, slowly, with full chamber heat |
| X2D auxiliary nozzle | No | – |
| P3C | Marginal | External spool only and no chamber heat. Small parts at most |
| P1S | No | Bed stops at 100 °C, no chamber heat, and stock parts are not hardened |
| P2S | Marginal | On Bambu's supported list, but at the nozzle limit and without chamber heat. Small parts at most |
| A1 | No | Needs a hot bed, warm chamber and hardened parts |
| A1 mini | No | Far outside the bed and chamber limits |
| A2L | No | Far outside the bed and chamber limits |
| X1C | Marginal | At the nozzle limit and without chamber heat. Small parts at most |
| H2S | Good | Nozzle and chamber suit it. 0.6 mm, glue, external dry feed |
| H2C | Good | **Left hotend only**, also for PPS-CF. 0.6 mm, glue, external dry feed |
| H2D | Good | **Left nozzle**, also for PPS-CF. 0.6 mm, glue, external dry feed |
| H3C | Good | **External spool only**: it breaks in the AMS 3H. 0.6 mm, glue, 60 °C chamber |

## Starting settings

Start from the matching Bambu Studio preset and change one thing at a time. If the spool label or data sheet disagrees with this table, follow the label.

| Setting | Value |
|---|---|
| Nozzle | 290–310 °C; 300 °C is the limit on most printers here |
| Bed | 100–120 °C within the limit of the printer; glue |
| Drying | At least 80 °C for 12 h; follow the data sheet, which may ask for more |
| Max flow | 8 mm³/s or lower |
| Nozzle material | Hardened steel, 0.6 mm |

## Sub-types

| Type | What changes |
|---|---|
| PPA-CF | Stiffest and strongest |
| PPA-GF | Tougher, slightly less stiff |
| PPS-CF is different | A separate material that needs a 310–340 °C nozzle. See "PPS-CF" below |

## PPS-CF

The step above PPA: about 264 °C heat deflection, very low water uptake, strong chemical resistance. Expensive.

- **Printers:** only those with a 350 °C nozzle and a heated chamber. Bambu's fibre guide lists the X1E, H2S, H2D and H2C, and the H3C's specification lists PPS-CF too. Printers that stop at 300 °C cannot run it.
- Nozzle 310–340 °C, 0.6 mm hardened preferred; bed 100–120 °C with glue; speed under 100 mm/s.
- Bambu asks for a chamber of 60–90 °C. The H2 series and H3C reach 65, the low end, so expect less strength across layers.
- Dry at 100–140 °C for 8–12 h. No AMS gets that hot: use an oven made for drying, never a kitchen oven that is also used for food.
- Bambu's fibre guide says no AMS can feed it. The newer AMS 3H lists it, but the H3C guide still advises an external spool for fibre. Use a sealed dry box and an external feed.

## Design rules

- Load along the layers; bonding across layers is the weak point
- Minimum wall 2 mm, radii of 2 mm or more
- Validate the design in cheap PETG-CF before the final print

Heat deflection figures are lab values at a light load, not safe working temperatures: leave a wide margin for loaded parts. Clearances and strain limits are starting points. Values measured on the user's own printer, recorded in the second brain, take priority.

## Supports

Design supports out. Test ASA as an interface on a small sample first.

## Common failures

| Symptom | Likely cause | First fix |
|---|---|---|
| Layers separate | Not hot enough | 300 °C, slower, no fan, hotter chamber |
| Rough and stringy | Wet | Dry longer and feed from a dry box |

## Finishing

Annealing raises strength; use a fixture and the data sheet.

## Brands, colours and SKUs

Read only the catalogue for the brand in question; the files are long.

- [Bambu Lab](references/catalog-bambu-lab.md)

Each catalogue shows its snapshot date. Before someone buys, confirm the colour, SKU and stock on the maker's store. If a brand or product is missing, say so and look it up; never guess a SKU.

## Sources

- [H3C specification](https://bambulab.com/en/h3c/specs)
- [Bambu fibre guide: PET-CF, PPA-CF, PPS-CF](https://wiki.bambulab.com/en/filament/petcf_ppacf), [PPS-CF data](https://www.print3dindex.com/materials/bambu-lab-pps-cf), [Bambu PPS-CF data sheet](https://wiki.bambulab.com/filament-acc/absgf-pa6gf/26f4f40359484040a8660c9150a90fc0.pdf)
- P1S and P2S ratings: sources in `p1s-expert` and `p2s-expert`
- [Bambu Lab filament guide](https://wiki.bambulab.com/en/general/filament-guide-material-table)
- [Bambu filament comparison](https://3dp6.com/materials/bambu-lab-filament-comparison)
- [X2D specs and materials](https://printerpick.cc/printers/bambu-lab-x2d)
- [P3C buyer's guide](https://eolasprints.com/en-us/blogs/advanced-3d-printing/bambu-lab-p3c-buyers-guide)
- Rows without a source above are general FDM practice: treat them as starting points.
