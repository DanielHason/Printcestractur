#!/usr/bin/env python3
"""Check the repository before publishing: skills, links, numbers of skills and private data.

Usage: python3 scripts/check_repo.py [--online]
--online also opens every web link except catalogue data sheets. Standard library only.
"""
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
SELF = pathlib.Path(__file__).resolve()
errors = []


def tracked():
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard"],
                             capture_output=True, text=True, check=True).stdout.splitlines()
        return [ROOT / p for p in out if (ROOT / p).is_file()]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts]


def png_extras(data):
    """Names of PNG parts that are not picture data. Photos can carry place, date and device there."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return {"not a PNG file"}
    keep = {"IHDR", "PLTE", "IDAT", "IEND", "tRNS", "bKGD", "gAMA", "cHRM", "sRGB", "pHYs", "sBIT"}
    names, i, last = set(), 8, ""
    while i + 12 <= len(data) and last != "IEND":
        last = data[i + 4:i + 8].decode("latin-1")
        names.add(last)
        i += 12 + int.from_bytes(data[i:i + 4], "big")
    if last != "IEND" or i != len(data):
        names.add("data after the picture")
    return names - keep


PRIVATE = {
    "email address": r"[\w.+-]+@[\w-]+\.[a-z]{2,}",
    "home folder path": r"(/Users/|/home/|C:\\Users\\)\w+",
    "secret key": r"(sk-[A-Za-z0-9-]{16,}|gh[pousr]_\w{20,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY)",
    "phone number": r"(?<![\w/.=-])\+\d{1,3}[ -]\d{2,4}[ -]\d{3,4}[ -]?\d{3,4}\b",
}
files = tracked()
links = set()
for f in files:
    rel = f.relative_to(ROOT)
    if f.suffix == ".png":
        hidden = png_extras(f.read_bytes())
        if hidden:
            errors.append(f"{rel}: remove hidden data from the picture ({', '.join(sorted(hidden))})")
        continue
    try:
        text = f.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        errors.append(f"{rel}: binary file, not expected here")
        continue
    if f != SELF:
        for what, pattern in PRIVATE.items():
            for m in re.finditer(pattern, text):
                errors.append(f"{rel}: possible {what}: {m.group(0)}")
    if f.suffix != ".md":
        continue
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    for target in re.findall(r"\]\(([^)\s]+)\)", prose):
        if target.startswith("http"):
            if not f.name.startswith("catalog-"):
                links.add(target)
        elif not target.startswith("#") and not (f.parent / target.split("#")[0]).exists():
            errors.append(f"{rel}: broken link {target}")

names = set()
for folder in sorted((PLUGIN / "skills").iterdir()):
    if not folder.is_dir():
        continue
    names.add(folder.name)
    skill = folder / "SKILL.md"
    head = re.match(r"---\nname: \"(.+)\"\ndescription: (\".+\")\n---\n", skill.read_text(encoding="utf-8")) if skill.exists() else None
    if not head:
        errors.append(f"{folder.name}: SKILL.md missing, or its header is not a name and a one-line description, both in double quotes")
        continue
    if head[1] != folder.name:
        errors.append(f"{folder.name}: name in header is {head[1]}")
    try:
        about = json.loads(head[2])
    except ValueError:
        errors.append(f"{folder.name}: quotes inside the description need a backslash")
        continue
    if len(about) > 1024 or re.search(r"[<>]", about):
        errors.append(f"{folder.name}: description too long, or has characters that break the header")
    if len(skill.read_text(encoding="utf-8").splitlines()) > 500:
        errors.append(f"{folder.name}: SKILL.md is over 500 lines")

KNOWN = r"`((?:filament|3d)-[a-z0-9-]+|[a-z0-9-]+-(?:expert|designer|check|qc|doctor|brain|fit))`"
for f in files:
    if f.suffix == ".md":
        for name in re.findall(KNOWN, f.read_text(encoding="utf-8")):
            if name not in names:
                errors.append(f"{f.relative_to(ROOT)}: mentions unknown skill {name}")


def section(text, start):
    return text.split(start, 1)[1].split("\n## ", 1)[0] if start in text else ""


# every printer skill must be connected everywhere a printer matters
readme = (ROOT / "README.md").read_text(encoding="utf-8")
index = (PLUGIN / "skills/3d-orchestrator/references/printers.md").read_text(encoding="utf-8")
setup = (PLUGIN / "skills/product-designer/references/setup.md").read_text(encoding="utf-8")
family_members = {re.sub(r" \(.*?\)", "", x).strip()
                  for row in re.findall(r"^\| [^|]+ \| ([^|]+) \|$", section(index, "## Hotend families"), re.M)
                  for x in row.split(",")}
printers = {m[2]: m[1] for m in re.finditer(r"^\| ([^|]+) \| `([a-z0-9-]+-expert)` \|", index, re.M)}
for name in sorted(n for n in names if n.endswith("-expert") and n != "fusion-expert"):
    label = printers.get(name)
    if not label:
        errors.append(f"printer index has no row for {name}")
        continue
    if not (PLUGIN / "skills" / name / "references/nozzles-and-upgrades.md").exists():
        errors.append(f"{name}: no nozzles-and-upgrades reference")
    if f"**{label}:**" not in setup:
        errors.append(f"setup.md has no questions for the {label}")
    if f"\n| {label} |" not in readme:
        errors.append(f"README printer table has no row for the {label}")
    if label not in family_members:
        errors.append(f"printer index: {label} is in no hotend family")
    for f in sorted((PLUGIN / "skills").glob("filament-*/SKILL.md")):
        fit = section(f.read_text(encoding="utf-8"), "## Printer fit")
        if not re.search(rf"^\| {re.escape(label)}(?: main nozzle| left nozzle)? \|", fit, re.M):
            errors.append(f"{f.parent.name}: no Printer fit row for the {label}")
errors += [f"README.md does not mention {n}" for n in sorted(names) if n not in readme]
json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))

# the plugin directory accepts text and pictures only from organisations that are not verified
weight = 0
for f in files:
    if PLUGIN not in f.parents:
        continue
    rel = f.relative_to(ROOT)
    if f.suffix not in {".md", ".json", ".png"} and f.name != "LICENSE":
        errors.append(f"{rel}: file type not allowed in the plugin folder")
    if f.suffix != ".png":
        weight += f.stat().st_size
        if f.read_bytes().startswith(b"#!"):
            errors.append(f"{rel}: programs are not allowed in the plugin folder")
if weight > 500 * 1024:
    errors.append(f"plugin folder holds {weight // 1024} KiB of text; the limit is 500")
if (PLUGIN / "LICENSE").read_bytes() != (ROOT / "LICENSE").read_bytes():
    errors.append("plugin/LICENSE differs from LICENSE")

if "--online" in sys.argv:
    for url in sorted(links):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            urllib.request.urlopen(req, timeout=20).close()
        except Exception as err:  # any failure is worth a look
            print(f"check by hand: {url} ({err})")

for e in errors:
    print("ERROR", e)
print(f"{len(names)} skills, {len(files)} files, {len(links)} web links, plugin text {weight // 1024} of 500 KiB, {len(errors)} errors")
sys.exit(1 if errors else 0)
