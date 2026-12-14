# Contributing

Thanks for your interest in improving Black Hole Light Paths.

## Reporting a problem

Open an [issue](https://github.com/nader-eloshaiker/black-hole-light-paths/issues/new/choose) and include:

- what you expected and what happened
- your browser, its version, and your operating system
- a screenshot if the picture looks wrong

## Physics corrections

If something in the simulation or the explanations is physically wrong, please open an issue with a short explanation and, where possible, a reference.

## Making changes

1. Fork the repository and create a branch from `main`.
2. Edit `src/site.html`. It holds the whole site: the styles, every chapter, the WebGL shader and the side-view code.
3. Run `python3 tools/build.py` to write the pages, the shared `assets/site.css` and `assets/app.js`, and `sitemap.xml`. Commit what it writes.
4. Serve the folder (`python3 -m http.server`) and check every page. On the picture page, check the picture at 0°, around 8° and at 90°, with gravity at 0% and 100%.
5. Open a pull request describing what changed and why.

Keep the site dependency-free: the build uses only Python's standard library, and the pages need nothing beyond a browser.

The site is developed with the help of AI coding assistants, mainly Claude Code. `AGENTS.md` and the `.agents/` folder hold the project's rules, checks and workflows in a form any assistant can follow (Claude Code reads them through `CLAUDE.md` and `.claude/`, Antigravity directly); they are also a short guide for human contributors.

## Code of conduct

This project follows the [Code of Conduct](CODE_OF_CONDUCT.md).
