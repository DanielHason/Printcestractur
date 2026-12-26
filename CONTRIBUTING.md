# Contributing

Thank you for helping. Small, sourced corrections are the most useful contributions.

## Ground rules

- **Source your facts.** Link to a data sheet, the maker's page or a repeatable test. Mark practice as practice.
- **Write in your own words.** Do not paste manuals, articles, logos or other people's models.
- **Keep private things out.** No names, emails, photos, file paths, serial numbers, keys or second-brain notes.
- **One home per fact.** Material facts go in filament skills, machine facts in printer skills. Other skills point to them.

## Common changes

**Fix a setting:** edit the filament or printer `SKILL.md` and add the source.

**Fix a colour or SKU:** correct it in the [Open Filament Database](https://github.com/OpenFilamentCollective/open-filament-database). The catalogues here are generated from it and are overwritten on each refresh.

**Add a brand:** add its folder name to `BRANDS` in `scripts/build_catalogs.py`, rebuild, and link the new files in each affected `SKILL.md`.

**Add a printer:** copy the shape of `plugin/skills/p1s-expert`, with a `nozzles-and-upgrades` reference. Then add it to every filament skill's "Printer fit" table, the printer index in `plugin/skills/3d-orchestrator/references/printers.md`, the setup questions in `plugin/skills/product-designer/references/setup.md`, and the README. `check_repo.py` fails if one of these is missing.

**Add a filament type:** copy the shape of `plugin/skills/filament-petg`, add it to `SKILLS` in `scripts/build_catalogs.py`, and list it in `3d-orchestrator` and the README.

**Refresh the filament catalogues:** clone the database outside this repository, then rebuild and check.

```
git clone --depth 1 https://github.com/OpenFilamentCollective/open-filament-database ../open-filament-database
python3 scripts/build_catalogs.py ../open-filament-database
python3 scripts/check_repo.py
```

## Where things live

- `plugin/`: what users install. Text and the icon only, under 500 KB, because the Claude plugin directory accepts programs only from verified organisations.
- `tools/`: optional check tools that users can download
- `scripts/` and `tests/`: for maintaining this repository

## Writing skills

- Put when to use the skill in the `description`: it is what Claude reads to decide.
- Explain why a rule exists. A reason works better than capital letters.
- Keep `SKILL.md` under 500 lines and move long detail to `references/`.

## Before you open a pull request

```
python3 scripts/check_repo.py
python3 tests/test_scripts.py
claude plugin validate ./plugin --profile directory --strict
```

The first command needs only Python 3. The second needs numpy and scipy. The third needs Claude Code.
