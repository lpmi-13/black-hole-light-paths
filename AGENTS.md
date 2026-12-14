# Black Hole Light Paths

A ray-traced black hole explainer, live at https://nader-eloshaiker.github.io/black-hole-light-paths/.
Seven static pages, no dependencies, served by GitHub Pages from the root of `main`.

These notes are for any AI coding assistant, and for people. The shared files live in `.agents/`: skills in
`.agents/skills/`, agents in `.agents/agents/`. `CLAUDE.md` and `.claude/` only point at them, so keep every change
in `AGENTS.md` and `.agents/`.

## The one rule

**Edit `src/site.html`, then run `python3 tools/build.py`.** Never edit the files the build writes:

- `index.html`, `interstellar/`, `time/`, `trip/`, `planet/`, `dive/`, `maths/`
- `assets/site.css`, `assets/app.js`
- `sitemap.xml` and `tools/sitemap-dates.json` (a page's date moves only when its content hash changes)

Commit the source and everything the build writes together.

`src/site.html` holds the whole site: the head, the CSS, every chapter (`<section class="… chapter" id="…">`), the
GLSL shader and the script. `tools/build.py` cuts it into one page per chapter. It points `href="#id"` links at the
page that holds the id, and gives the script stand-ins (`BH_STUBS`) for elements on other pages, so the script runs
unchanged everywhere. A new chapter needs an entry in `PAGES` in `tools/build.py` (slug, nav name, title,
description, blurb, icon).

Files outside the build: `privacy.html` (hand-written; the build lists it in the sitemap), `404.html`, `robots.txt`.
Keep `googlef4b3a21d0a442387.html`: it verifies the site in Google Search Console.

## Code

- Plain HTML, CSS and JavaScript in one file. No frameworks, no bundler, no npm. The build uses only Python's
  standard library.
- Colours come from the CSS tokens at the top of the stylesheet. The light-path colours are fixed across the site:
  `--direct` orange (near side), `--over` blue (bent over), `--under` pink (bent under), `--ring` green (photon
  ring), `--fall` grey (falls in). Do not use violet or purple anywhere.
- The two WebGL ray tracers need a real GPU. Get every WebGL context through `fastGL(cv)`, which refuses software
  renderers, and call `glNote()` when it fails. One software frame can take minutes and hangs Google's renderer.
- Animation loops pause off screen (`viewWatch`, `isOn`) and respect `prefers-reduced-motion`.
- Settings that should carry between pages go in `saveSettings` / `loadSettings` (localStorage key `bh-settings`,
  forgotten after 24 h). Update `privacy.html` if what is stored changes.

## Content

- Physics must be right. Units are the non-spinning event-horizon radius. Numbers in the text must match the
  maths page and the code; cite a source for new claims.
- Site copy is plain and direct, in British spelling (colour, centre). Short sentences, everyday words.
- Animations explain; they do not decorate. Pair a diagram with short numbered "why" steps (`<ol class="why">`).
- Every item in a legend or key must be visible in its diagram.
- Never trade picture quality or frame rate for anything else.

## Before you push

Run the checks in the `preview` skill (`.agents/skills/preview/SKILL.md`). In short: build, serve, open every page you touched, and check
for console errors, full frame rate, no sideways scroll at 400 px, readable labels and the WebGL fallback.

## Commits

Small, focused commits with a subject that says what changed for the reader, and a body that says why.
