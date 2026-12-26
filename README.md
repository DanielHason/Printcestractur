# Printcestractur

A team of 3D-printing specialists for Claude. Describe what you want to make, and they take it from idea to checked, print-ready files: design, Autodesk Fusion modelling, filament choice, printer settings, strength checks and strict quality control before anything reaches the printer.

Built for [Bambu Lab printers](#printers). Most of the design, filament and QC knowledge applies to other brands too.

## Install

In Claude Code:

```
/plugin install printcestractur --marketplace DanielHason/Printcestractur
```

In the Claude app, and for older versions, see the [quick start](QUICKSTART.md). בעברית: [התחלה מהירה](QUICKSTART.he.md).

## Start here

Open a new chat and type:

> /3d-setup

Claude asks about your printer, nozzles and filaments, and creates your **second brain**: a private folder on your computer where it keeps your setup, measurements and lessons. You connect one folder, and Claude fills it. It takes about three minutes, once.

## Workflows

Type a command, or just say what you want.

| Command | What it does |
|---|---|
| `/3d-setup` | First-time setup: your printer, and a memory for your projects |
| `/3d-full` | Idea → sizes → design → strength → QC → fixes → print-ready files |
| `/3d-qc-cycle` | Checks an existing design, fixes it and checks again |
| `/3d-test-print` | Plans small test pieces before a big print |
| `/3d-feedback` | Turns your photos and measurements into fixes and lessons |
| `/3d-filament-refresh` | Updates colours, SKUs and new products |

If you install this as a plugin in Claude Code, commands carry the plugin name: `/printcestractur:3d-full`.

## Skill tree

```
3d-orchestrator               leads the job and enforces the checks
├── Design
│   ├── product-designer      what to build, how it feels and fits together
│   ├── fusion-expert         parametric modelling in Autodesk Fusion
│   ├── measure-and-fit       real sizes, clearances and fit tests
│   └── strength-check        load, sag and heat
├── Filaments                 settings, types, printer ratings, colours, SKUs
│   ├── filament-pla
│   ├── filament-petg
│   ├── filament-tpu
│   ├── filament-abs
│   ├── filament-asa
│   ├── filament-pc
│   ├── filament-nylon
│   ├── filament-pet-cf
│   ├── filament-ppa-cf
│   └── filament-support-materials
├── Printers                  limits, slicing, nozzles, upgrades, upkeep
│   ├── x2d-expert
│   ├── p3c-expert
│   ├── p2s-expert
│   ├── p1s-expert
│   ├── a1-expert
│   ├── a1-mini-expert
│   ├── a2l-expert
│   ├── x1c-expert
│   ├── h2s-expert
│   ├── h2c-expert
│   ├── h2d-expert
│   └── h3c-expert
├── Quality
│   ├── design-qc             pass or fail before every print
│   └── print-doctor          finds out why a print failed
└── second-brain              remembers lessons in a private folder
```

Every skill also works on its own. For example, ask "which PETG suits a drawer, and what is the black SKU?"

## Printers

| Printer | In short |
|---|---|
| X2D | Two nozzles and a heated chamber |
| P3C | Tool changer: many colours, soft TPU |
| P2S | Automatic airflow, ready for fibre |
| P1S | The lower-cost enclosed printer |
| A1 | Open, easy, 256 mm: PLA, PETG and TPU |
| A1 mini | Compact and open, 180 mm: PLA and small parts |
| A2L | Large and open, 330 × 320 × 325 mm: big PLA and PETG parts |
| X1C | Enclosed and fibre-ready. Out of production, supported into 2031 |
| H2S | Large, one hot nozzle, heated chamber: big engineering parts |
| H2C | Swaps up to seven hotends: many materials, little waste, engineering heat |
| H2D | Large, two equal nozzles, heated chamber: two-material and engineering parts |
| H3C | Large nine-tool changer with a heated chamber: many materials, mixed nozzle sizes, soft TPU |

One shared page covers Bambu Studio by version for all of them. Each guide covers limits, slicing, nozzles, upgrades, maintenance and known issues.

## What makes it careful

- **Every size has a source.** Measured, official or estimated. Large prints do not go ahead on guesses.
- **QC works on the real files.** Exported files are checked for watertightness, bed fit, thin walls and unsupported spans.
- **Filament data is dated.** Colours and SKUs for Bambu Lab, Polymaker, eSUN, SUNLU, Overture, Elegoo and Prusament show when they were last updated, and gaps are shown as gaps.
- **It learns.** Your results are saved in a folder you own and override the general advice.

## Your second brain stays private

Lessons, measurements and project notes live in a folder on your computer. `/3d-setup` creates it for you, so there is nothing to copy. You can see what it starts with in the [empty template](plugin/brain-template/START-HERE.md). Please do not commit your own notes here.

## Good to know

- Fusion modelling needs Autodesk Fusion with its connector enabled in Claude. Without it, Claude can still plan, advise and check exported files.
- The plugin itself is text only: no programs, no services, nothing collected. Two optional [check tools](tools/README.md) make mesh and strength checks faster and repeatable.
- P3C, H3C and A2L advice is based on published specifications and early reviews, because these printers are new.
- Settings are starting points. Confirm colours, SKUs and stock on the maker's store before you buy.
- Do not use printed parts where failure could hurt someone without proper engineering and testing.

## Contributing

Corrections, brands and printers are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and licence

[MIT](LICENSE). Filament data from [Open Filament Database](https://openfilamentdatabase.org), used under its MIT licence: see [THIRD_PARTY_NOTICES.md](plugin/THIRD_PARTY_NOTICES.md).

This is an independent project. It is not affiliated with or endorsed by Bambu Lab, Autodesk, Anthropic or any filament maker. Product names belong to their owners.
