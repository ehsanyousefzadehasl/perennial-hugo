# Perennial

[![Use this template](https://img.shields.io/badge/Use%20this%20template-5f8250?style=for-the-badge&logo=github)](https://github.com/new?template_owner=ehsanyousefzadehasl&template_name=perennial-hugo)
[![Live demo](https://img.shields.io/badge/Live%20demo-open-5f8250?style=for-the-badge)](https://ehsanyousefzadehasl.github.io/perennial-hugo/)

[![CI](https://github.com/ehsanyousefzadehasl/perennial-hugo/actions/workflows/ci.yml/badge.svg)](https://github.com/ehsanyousefzadehasl/perennial-hugo/actions/workflows/ci.yml)
[![Deploy](https://github.com/ehsanyousefzadehasl/perennial-hugo/actions/workflows/pages.yml/badge.svg)](https://github.com/ehsanyousefzadehasl/perennial-hugo/actions/workflows/pages.yml)
[![License: MIT](https://img.shields.io/github/license/ehsanyousefzadehasl/perennial-hugo)](LICENSE)
[![Release](https://img.shields.io/github/v/release/ehsanyousefzadehasl/perennial-hugo?color=5f8250)](https://github.com/ehsanyousefzadehasl/perennial-hugo/releases)
[![Hugo](https://img.shields.io/badge/Hugo-0.169%2B-ff4088?logo=hugo&logoColor=white)](https://gohugo.io)

Perennial is a website template for events that come back every year, such as **workshops, seminars and recurring events**, built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme.

Everything you change lives in a few YAML files: no HTML needed. Push to GitHub and the site publishes itself on GitHub Pages.

![Homepage of the demo site](docs/images/homepage.png)

## Features

- **Warm, friendly design** with a **colour palette you choose** in one line (`sage`, `terracotta` or `berry`, or your own colour)
- **Homepage from YAML:** name, tagline, description, a photo collage and any number of sections (text and/or cards)
- **Editions and archive:** one page per year; past editions stay online with all their speakers, program, resources and photos
- **Page switches:** turn Speakers, Program, Participation, Organizers, Resources and Gallery on or off in one list
- **Program timeline**, speaker and organizer cards, and info cards for registration, venue and contact
- **Photo gallery:** drop photos into a folder; thumbnails are generated automatically
- **Automatic publishing:** a GitHub Actions workflow deploys to GitHub Pages on every push to `main`
- **Docker image:** a multi-stage Dockerfile (Hugo build, served by nginx) for hosting anywhere
- Dark mode, search and a responsive layout, provided by Blowfish

![Edition overview and program](docs/images/screenshot-pages.png)

## Quick start (about 5 minutes)

1. Click **Use this template → Create a new repository** at the top of this page.
2. In your new repository, open **Settings → Pages** and set **Source** to **GitHub Actions**.
3. Open **Actions → Set up my site → Run workflow**, and enter your event name, year, city and colour palette.
   It removes the demo content, applies your settings and publishes the site.
   (If it cannot push, allow it under **Settings → Actions → General → Workflow permissions → Read and write**.)
4. Fill in your content as described below, directly on GitHub or
   [with an AI assistant](docs/ai-prompt.md).
5. Your site is live at `https://<your-username>.github.io/<your-repository>/`.
   Progress is shown in the **Actions** tab.

## What to edit

| What | File |
|---|---|
| Event name | `config/_default/languages.en.toml` → `title` |
| Homepage text and sections | `data/site.yaml` |
| General facts on the homepage ("Every December", city) | `data/site.yaml` → `facts:` |
| Homepage button text (optional) | `data/site.yaml` → `button:` |
| Colours | `data/site.yaml` → `palette:` (and optional `accent:`) |
| Which pages the current edition shows | `data/site.yaml` → `pages:` (set `show: false` to hide one) |
| Years, locations, dates | `data/editions.yaml` |
| Speakers | `data/speakers/<year>.yaml` |
| Program | `data/program/<year>.yaml` |
| Registration, venue, travel | `data/participation/<year>.yaml` |
| Organizers and supporters | `data/organizers/<year>.yaml` |
| Slides, recordings, links | `data/resources/<year>.yaml` |
| Gallery photos | put images in `content/<year>/gallery/` |
| Edition banner (optional) | `static/images/editions/<year>.jpg` |
| Browser tab icon | replace the files in `static/` (see below) |

Each YAML file starts with comments that explain its fields.

Prefer to let an AI assistant fill it in? See [Filling in Perennial with an AI assistant](docs/ai-prompt.md).

### Homepage sections

Sections in `data/site.yaml` appear in the order you list them. Each one can have a heading, text (Markdown allowed) and cards:

```yaml
sections:
  - heading: "About"
    text: "We meet once a year to **share ideas**."
  - heading: "Topics"
    cards:
      - title: "First topic"
        text: "Short description."
```

Delete a section to remove it from the homepage.

### Homepage banner

The banner introduces the event as a whole, so its facts describe every year, not one edition:

```yaml
facts:
  - icon: "🗓️"
    text: "Every December"
  - icon: "📍"
    text: "Example City"
```

Delete a line to hide that fact. The single button leads to the current edition and reads **"Join us in 2027 →"** while it is upcoming, or **"Relive 2027 →"** once it is marked `status: past`. Set `button:` to use your own text.

### Colours

Pick a palette in `data/site.yaml`; it is applied to every page, including the menu and dark mode:

```yaml
palette: sage          # sage | terracotta | berry
# accent: "#2563eb"    # optional: your own main colour instead
```

### Images

Put images in `static/images/...` and refer to them **without a leading slash**:

```yaml
image: "images/speakers/2027/jane.jpg"   # works locally and on GitHub Pages
```

Speakers and organizers without an image show their initial instead.

The homepage collage shows up to three photos from the galleries of **all** editions (`content/<year>/gallery/`): the front photo comes from the newest year that has photos, the others from older years, and each visit picks different photos at random. With no photos yet, it shows the current edition's banner, or no collage at all.

### Browser tab icon

Replace these files in `static/` with your own icon, keeping the same names and sizes: `favicon.ico`, `favicon-16x16.png`, `favicon-32x32.png`, `apple-touch-icon.png` (180×180), `android-chrome-192x192.png` and `android-chrome-512x512.png`. A generator such as [RealFaviconGenerator](https://realfavicongenerator.net) creates all sizes from one image.

## Adding next year's edition

1. In `data/editions.yaml`, add the new year, set `current` to it, and mark the previous edition `status: past`.
2. Copy `content/<last-year>/` to `content/<new-year>/` and update the titles.
3. Copy the data files, for example `data/program/<last-year>.yaml` → `data/program/<new-year>.yaml`, and edit them.

Previous editions stay online and appear under **All Editions**. They keep every page they have: `show: false` in `data/site.yaml` only hides a page for the current edition, never for past ones.

## Run locally

You need [Hugo extended](https://gohugo.io/installation/) (0.169 or newer; the GitHub workflow uses 0.169.0) and git.

```bash
git clone --recurse-submodules https://github.com/<you>/<your-repository>.git
cd <your-repository>
hugo server
```

Then open http://localhost:1313. The page reloads automatically when you save a file.

The Blowfish theme is a **git submodule**. If `themes/blowfish` is empty, run:

```bash
git submodule update --init
```

## Run with Docker

```bash
docker build -t workshop-site .
docker run --rm -p 8080:80 workshop-site
```

Then open http://localhost:8080. If you host the image on your own server, set `baseURL` in `config/_default/hugo.toml` to your domain.

## Project structure

```
config/_default/     site settings (name, menus, theme options)
content/<year>/      pages of each edition
data/                all editable content (YAML)
layouts/             templates; normally no need to edit
assets/css/          shared styles (cards, timeline, buttons)
static/images/       images
themes/blowfish/     the theme (git submodule; do not edit)
.github/workflows/   automatic publishing to GitHub Pages
Dockerfile           container image (Hugo build + nginx)
```

## How this was built

Perennial was developed with the help of [Claude](https://claude.ai) (Anthropic) as a coding and learning assistant. Design decisions, review and testing were done by me, and every change went through pull requests and CI.

## Credits and license

- Built with [Hugo](https://gohugo.io) and the [Blowfish](https://github.com/nunocoracao/blowfish) theme (MIT).
- Placeholder images are original and free to reuse.
- This template is released under the [MIT License](LICENSE).


## Made with Perennial

Sites built with this template:

| Event | Description |
|---|---|
| *Your event could be the first one here!* | |

Built a site with Perennial? [Add it to this list](https://github.com/ehsanyousefzadehasl/perennial-hugo/issues/new?template=add-my-site.yml).
