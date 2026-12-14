# Instructions for AI assistants

This repository is a website built with Perennial, a Hugo template for annual events.
All content lives in YAML and Markdown files; you normally do not need to touch layouts or CSS.

## Where content lives

| Content | File |
|---|---|
| Event name | `config/_default/languages.en.toml` (`title`) |
| Homepage text, facts, sections, palette | `data/site.yaml` |
| Years, dates, places, status | `data/editions.yaml` |
| Speakers | `data/speakers/<year>.yaml` |
| Program | `data/program/<year>.yaml` |
| Organizers and supporters | `data/organizers/<year>.yaml` |
| Registration, venue, contact | `data/participation/<year>.yaml` |
| Slides, recordings, links | `data/resources/<year>.yaml` |
| Page texts per edition | `content/<year>/<page>/index.md` |
| Gallery photos | `content/<year>/gallery/` |
| Edition banner (optional) | `static/images/editions/<year>.jpg` |

## First decide: first-time setup or update?

The template ships with **demo content**: the event name "Example Workshop",
people such as "Alex Example" and "Sam Sample", the place "Example City",
a demo current edition **2027** and a demo past edition **2026**.

- If this demo content is still present, this is a **first-time setup** (below).
  Users can also do this step with **Actions → Set up my site**; after that, the demo is gone.
- Otherwise the site already holds real content: **update** it, and treat every edition as real.

If you do not know the year of the user's edition, or whether earlier editions should
be shown, ask before changing anything.

## First-time setup

The user's edition is called YEAR below.

1. Remove the demo past edition: `content/2026/`, every `data/*/2026.yaml`,
   `static/images/editions/2026.jpg`, and its entry in `data/editions.yaml`.
   Do this FIRST, even when YEAR is 2026.
2. If YEAR is not 2027, rename the demo current edition to YEAR: the folder `content/2027/` → `content/YEAR/`,
   every `data/*/2027.yaml` → `data/*/YEAR.yaml`, and `static/images/editions/2027.jpg` → `YEAR.jpg`.
   Then replace "2027" with YEAR inside the page texts.
3. In `data/editions.yaml`, keep exactly one edition, YEAR, with `status: upcoming`, and set `current: "YEAR"`.
4. Replace all demo text with the user's information, or leave values empty where it is unknown.
   Remove demo people, demo sections and the demo `facts:` the user gives no replacement for.
5. Remove the demo photos in `content/YEAR/gallery/` (keep `index.md`); the gallery then says
   that photos will follow. Remove the demo banner unless the user provides one.
6. Add earlier editions only if the user lists them with real information.
   If the user says "none", the site has exactly one edition.

## Rules (always)

1. Keep the structure, keys and indentation of every YAML file. Do not add new keys.
2. Keep all comments (lines starting with `#`).
3. Use only facts the user gives you. Never invent names, dates, places, titles or numbers.
   If something is unknown, write "To be announced" or leave the value empty (`""`).
4. Write years as text in quotes, for example `"2027"`.
5. Paths to images and files have no leading slash, for example `images/speakers/2027/name.jpg`.
6. Do not change `layouts/`, `assets/`, `themes/` or `.github/` unless the user asks.
7. Real past editions are an archive: never delete them. (Demo editions are not real; see above.)
8. Only add a person's name or photo if the user confirms they may be published.

## When you are done

1. If you can edit the repository directly, make all changes, including deletions and renames, in one pull request.
2. If you cannot (for example in a chat), return every new or changed file in full with its path, and then
   a clear list of files and folders to **delete** and to **rename**, with:
   - git commands for users with a terminal (`git rm -r …`, `git mv …`), and
   - the same steps for the GitHub website.
3. List anything you could not fill in because information was missing.
