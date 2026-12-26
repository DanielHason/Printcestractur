#!/usr/bin/env python3
"""Rebuild the filament catalogues from a clone of the Open Filament Database.

Usage:
    git clone --depth 1 https://github.com/OpenFilamentCollective/open-filament-database
    python3 scripts/build_catalogs.py path/to/open-filament-database

Writes plugin/skills/filament-*/references/catalog-<brand>.md. Standard library only.
"""
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BRANDS = {
    "bambu_lab": "Bambu Lab", "polymaker": "Polymaker", "esun_3d": "eSUN", "sunlu": "SUNLU",
    "overture": "Overture", "elegoo": "Elegoo", "prusament": "Prusament",
}
# skill -> database material folders
SKILLS = {
    "filament-pla": ["PLA"], "filament-petg": ["PETG", "CPE"], "filament-tpu": ["TPU", "TPE"],
    "filament-abs": ["ABS"], "filament-asa": ["ASA"], "filament-pc": ["PC"],
    "filament-nylon": ["PA6", "PA11", "PA12"], "filament-pet-cf": ["PET"], "filament-ppa-cf": ["PPA"],
    "filament-support-materials": ["PVA"],
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def span(lo, hi, unit=""):
    if lo is None and hi is None:
        return "–"
    if lo is None or hi is None or lo == hi:
        return f"{lo if lo is not None else hi}{unit}"
    return f"{lo}–{hi}{unit}"


def sku_text(sizes, gone=False):
    out = []
    for s in sizes:
        code = s.get("article_number")
        if not code or s.get("diameter", 1.75) != 1.75:
            continue
        kind = " refill" if s.get("spool_refill") else ""
        weight = s.get("filament_weight")
        label = f"{weight / 1000:g} kg{kind}" if weight else kind.strip()
        label += ", discontinued" if s.get("discontinued") and not gone else ""
        out.append(f"{code} ({label})" if label else str(code))
    text = ", ".join(dict.fromkeys(out))
    if gone:
        return f"{text}. Discontinued" if text else "Discontinued"
    return text or "–"


def product(folder):
    info = load(folder / "filament.json")
    rows = []
    for v in sorted(folder.glob("*/variant.json")):
        var = load(v)
        sizes_file = v.parent / "sizes.json"
        sizes = load(sizes_file) if sizes_file.exists() else []
        gone = var.get("discontinued") or (sizes and all(s.get("discontinued") for s in sizes))
        hexes = var.get("color_hex", "")
        hexes = " / ".join(hexes) if isinstance(hexes, list) else hexes
        rows.append((var["name"], hexes, sku_text(sizes, gone)))
    return info, rows


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    db = pathlib.Path(sys.argv[1])
    date = subprocess.run(["git", "-C", str(db), "log", "-1", "--format=%cs"],
                          capture_output=True, text=True).stdout.strip() or "unknown"
    for skill, materials in SKILLS.items():
        refs = ROOT / "plugin/skills" / skill / "references"
        refs.mkdir(parents=True, exist_ok=True)
        for old in refs.glob("catalog-*.md"):
            old.unlink()
        for key, brand in BRANDS.items():
            items = [product(f.parent) for m in materials
                     for f in sorted((db / "data" / key / m).glob("*/filament.json"))]
            if not items:
                continue
            out = [f"# {brand} – {skill.removeprefix('filament-').replace('-', ' ')} catalogue", "",
                   f"Source: [Open Filament Database](https://openfilamentdatabase.org) (MIT), snapshot {date}. "
                   "Community data: confirm colour, SKU and stock on the maker's store before buying. "
                   "A dash means the source has no value.", "",
                   "| Product | Nozzle °C | Bed °C | Dry | Max flow mm³/s | Density | Data sheet |",
                   "|---|---|---|---|---|---|---|"]
            for info, _ in items:
                dry = f"{info['dry_temperature']} °C, {info['dry_time']} h" if info.get("dry_temperature") and info.get("dry_time") else "–"
                tds = f"[TDS]({info['data_sheet_url']})" if info.get("data_sheet_url") else "–"
                name = info["name"] + (" (discontinued)" if info.get("discontinued") else "")
                out.append(f"| {name} | {span(info.get('min_print_temperature'), info.get('max_print_temperature'))} "
                           f"| {span(info.get('min_bed_temperature'), info.get('max_bed_temperature'))} | {dry} "
                           f"| {info.get('max_volumetric_speed') or '–'} | {info.get('density') or '–'} | {tds} |")
            for info, rows in items:
                if not rows:
                    continue
                out += ["", f"## {info['name']}", ""]
                if any(r[2] != "–" for r in rows):
                    out += ["| Colour | Hex | SKU |", "|---|---|---|"] + [f"| {a} | {b or '–'} | {c} |" for a, b, c in rows]
                else:
                    out.append("No SKUs in the source. Colours: " + ", ".join(f"{a} {b}".strip() for a, b, _ in rows) + ".")
            path = refs / f"catalog-{key.replace('_3d', '').replace('_', '-')}.md"
            path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Catalogues rebuilt from snapshot {date}")


if __name__ == "__main__":
    main()
