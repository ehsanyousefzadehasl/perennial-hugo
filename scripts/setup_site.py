#!/usr/bin/env python3
"""
First-time setup for a site created from the Perennial template.

Turns the demo content into a clean starting point for YOUR event:
  - removes the demo past edition (2026) and its photos
  - renames the demo edition (2027) to your year
  - sets your event name, year, city and colour palette
  - empties the demo speakers, program, organizers, resources and venue
  - removes Perennial's own release files (changelog, release config)

Run by the "Set up my site" workflow, or locally:
  EVENT_NAME="DSAR Day" YEAR=2026 CITY=Copenhagen PALETTE=sage python3 scripts/setup_site.py

It refuses to run twice: once the demo content is gone, it stops.
"""
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEMO_YEAR, DEMO_PAST = "2027", "2026"
DEMO_NAME = "Example Workshop"
DATA_KINDS = ["speakers", "program", "organizers", "participation", "resources"]


def fail(msg):
    print(f"::error::{msg}")
    sys.exit(1)


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def write(rel, text):
    (ROOT / rel).write_text(text, encoding="utf-8")


def header(text):
    """The leading comment block of a YAML file (kept, so the explanations stay)."""
    lines = []
    for line in text.splitlines():
        if line.strip() == "" or line.lstrip().startswith("#"):
            lines.append(line)
        else:
            break
    return "\n".join(lines).rstrip() + "\n\n"


def yaml_str(value):
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def remove(rel):
    path = ROOT / rel
    if path.is_dir():
        shutil.rmtree(path)
    elif path.exists():
        path.unlink()


def main():
    name = os.environ.get("EVENT_NAME", "").strip()
    year = os.environ.get("YEAR", "").strip()
    city = os.environ.get("CITY", "").strip()
    palette = os.environ.get("PALETTE", "sage").strip() or "sage"

    # ---------- checks ----------
    if not name:
        fail("EVENT_NAME is required.")
    if '"' in name or "\\" in name:
        fail('Please write the event name without double quotes (") or backslashes.')
    if not re.fullmatch(r"\d{4}", year):
        fail(f"YEAR must be a four-digit year, got '{year}'.")
    if palette not in {"sage", "terracotta", "berry"}:
        fail(f"PALETTE must be sage, terracotta or berry, got '{palette}'.")
    title_line = f'title = "{DEMO_NAME}"'
    if title_line not in read("config/_default/languages.en.toml") or not (ROOT / "content" / DEMO_YEAR).is_dir():
        fail("This site is already set up (the demo content is gone). Nothing to do.")

    # ---------- 1. remove the demo past edition (first, also when YEAR == 2026) ----------
    remove(f"content/{DEMO_PAST}")
    remove(f"static/images/editions/{DEMO_PAST}.jpg")
    for kind in DATA_KINDS:
        remove(f"data/{kind}/{DEMO_PAST}.yaml")

    # ---------- 2. rename the demo edition to YEAR ----------
    if year != DEMO_YEAR:
        (ROOT / "content" / DEMO_YEAR).rename(ROOT / "content" / year)
        for kind in DATA_KINDS:
            src = ROOT / "data" / kind / f"{DEMO_YEAR}.yaml"
            if src.exists():
                src.rename(ROOT / "data" / kind / f"{year}.yaml")

    # ---------- 3. page texts: year and event name ----------
    for md in (ROOT / "content").rglob("*.md"):
        text = md.read_text(encoding="utf-8")
        text = text.replace(DEMO_YEAR, year).replace(DEMO_NAME, name)
        md.write_text(text, encoding="utf-8")

    # ---------- 4. gallery: no demo photos, no demo captions ----------
    gallery = ROOT / "content" / year / "gallery"
    for photo in gallery.glob("*"):
        if photo.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp", ".gif"}:
            photo.unlink()
    index = gallery / "index.md"
    if index.exists():
        text = index.read_text(encoding="utf-8")
        text = re.sub(r"\nresources:\n(?:[ \t]+.*\n)+",
                      '\n# resources:\n#   - src: "01.jpg"\n#     title: "Your caption"\n', text)
        index.write_text(text, encoding="utf-8")
    remove(f"static/images/editions/{DEMO_YEAR}.jpg")  # demo banner

    # ---------- 5. event name ----------
    lang = read("config/_default/languages.en.toml").replace(title_line, f"title = {yaml_str(name)}")
    lang = re.sub(r'description = ".*"', 'description = ""', lang, count=1)
    write("config/_default/languages.en.toml", lang)

    # ---------- 6. editions: exactly one, YEAR ----------
    ed = read("data/editions.yaml")
    write("data/editions.yaml", header(ed) + f'''current: {yaml_str(year)}

editions:
  - year: {yaml_str(year)}
    status: upcoming
    theme: ""
    location: {yaml_str(city)}
    date: "To be announced"
    audience: ""
''')

    # ---------- 7. empty the demo data of YEAR ----------
    clean = {
        "speakers": "speakers: []\n",
        "organizers": "organizers: []\n\nsupporters: []\n",
        "program": "status: tentative\n\nsessions: []\n",
        "resources": "presentations: []\n\nvideos: []\n\nreports: []\n\nlinks: []\n",
        "participation": f'''registration:
  status: "coming_soon"  # coming_soon | open | closed
  url: ""
  deadline: ""
  fee: ""
  capacity: ""

venue:
  name: ""
  address: ""
  city: {yaml_str(city)}
  map_url: ""

travel:
  information: ""

accessibility:
  information: ""

contact:
  email: ""
''',
    }
    for kind, body in clean.items():
        rel = f"data/{kind}/{year}.yaml"
        if (ROOT / rel).exists():
            write(rel, header(read(rel)).replace(DEMO_YEAR, year) + body)

    # ---------- 8. homepage: name, palette, facts ----------
    site = read("data/site.yaml").replace(DEMO_NAME, name)
    site = re.sub(r"^palette: .*$", f"palette: {palette}", site, count=1, flags=re.M)
    facts = f'facts:\n  - icon: "📍"\n    text: {yaml_str(city)}\n' if city else "facts: []\n"
    site = re.sub(r"^facts:\n(?:[ \t]+.*\n)+", facts, site, count=1, flags=re.M)
    write("data/site.yaml", site)

    # ---------- 9. Perennial's own release history does not belong to your site ----------
    for rel in ["CHANGELOG.md", "release-please-config.json", ".release-please-manifest.json"]:
        remove(rel)

    print(f"Set up '{name}' for {year}. Next: fill in your content (see README or docs/ai-prompt.md).")


if __name__ == "__main__":
    main()
