---
name: preview
description: Build the site and check it in a browser before committing. Use after any change to src/site.html, privacy.html or tools/build.py, or when asked to run, preview or test the site.
---

# Build and check the site

## 1. Build

```bash
python3 tools/build.py
```

It must print `built N pages; … ids; stand-ins … KB`, with one page per entry in `PAGES`. A `build:` error means the source no longer has a part the
build cuts on (the main `<style>`, a chapter `<section>`, the header or footer). Fix the source, not the build,
unless the change was meant to alter the structure.

## 2. Serve

```bash
python3 -m http.server 8000     # from the repository root
```

Open `http://localhost:8000/` and each page you touched (`interstellar/`, `time/`, `trip/`, `planet/`, `dive/`, `maths/`).

## 3. Check

For every page you touched:

1. **Console.** No errors or warnings from the page's own script.
2. **Frame rate.** Count `requestAnimationFrame` calls for 2 s while the ray tracer is on screen. It must match
   the display's refresh rate (60 or 120). A drop means the change costs too much.
3. **Phone width.** At 400 px wide: no sideways scroll (`document.documentElement.scrollWidth <= 400`), controls
   reachable, text before its figure.
4. **Tablet width.** At about 800 px: the picture and its controls fit together.
5. **Diagrams.** Labels do not overlap lines or each other. Every legend item appears in the drawing. No violet.
6. **Links.** Links between chapters land on the right page and section. No link keeps the browser's default
   blue or violet.

On the picture page, also check the picture at 0°, about 8° and 90°, with gravity at 0% and 100%, and at no spin
and Gargantua's spin.

If the change touched WebGL, check the fallback: start Chrome with `--disable-gpu` (or any software renderer). The
ray tracers must show their note at once, and the rest of the page must work.

If the change touched settings, change a control, open another page, and check that the setting carried over.

## 4. Stop the server

Stop `http.server` when done.
