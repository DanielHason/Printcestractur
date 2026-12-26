# Printcestractur

A team of 3D-printing specialists for Claude, built for Bambu Lab printers. Describe what you want to make, and they take it from idea to checked, print-ready files.

## Install

In Claude Code:

```
/plugin install printcestractur --marketplace DanielHason/Printcestractur
```

## Start here

Type `/3d-setup`. Claude asks about your printer, nozzles and filaments, and creates your **second brain**: a private folder on your computer for your setup, measurements and lessons. It takes about three minutes, once.

Then say what you want to make, or use a command:

| Command | What it does |
|---|---|
| `/3d-full` | Idea → sizes → design → strength → QC → fixes → print-ready files |
| `/3d-qc-cycle` | Checks an existing design, fixes it and checks again |
| `/3d-test-print` | Plans small test pieces before a big print |
| `/3d-feedback` | Turns your photos and measurements into fixes and lessons |
| `/3d-filament-refresh` | Finds new colours, SKUs and products |

## What is inside

- **Printers:** X2D, P3C, P2S, P1S, A1, A1 mini, A2L, X1C, H2S, H2C, H2D and H3C. Limits, slicing, nozzles, upgrades, upkeep and known issues.
- **Filaments:** PLA, PETG, TPU, ABS, ASA, PC, nylon, PET-CF, PPA-CF and support materials, with dated colour and SKU lists from seven brands.
- **Design:** product design, Autodesk Fusion modelling, real sizes and fits, strength checks.
- **Quality:** a strict check before every print, and a diagnosis when a print fails.

## Your data

The plugin is text only. It contains no programs, connects to no service and collects nothing. Your second brain is a normal folder on your computer. Claude reads and writes it only when you connect it to a chat.

Claude may look up a maker's web page when a price, colour or setting could have changed. Fusion modelling needs Autodesk Fusion with its connector enabled in Claude.

## Good to know

- Settings are starting points. Confirm colours, SKUs and stock on the maker's store before you buy.
- Do not use printed parts where failure could hurt someone without proper engineering and testing.
- Optional check tools, the full guide and a place to report mistakes are on the [project page](https://github.com/DanielHason/Printcestractur).

[MIT licence](LICENSE). Filament data from Open Filament Database: see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

This is an independent project. It is not affiliated with or endorsed by Bambu Lab, Autodesk, Anthropic or any filament maker. Product names belong to their owners.
