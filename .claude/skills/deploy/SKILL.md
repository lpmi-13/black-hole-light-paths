---
name: deploy
description: Commit, push to main and confirm the change is live on GitHub Pages. Use when a checked change is ready to publish, or when asked to push, deploy or release.
---

# Publish a change

Run the `preview` skill first. Do not publish a change that has not been built and checked.

1. Check that the build output is current:
   ```bash
   python3 tools/build.py && git status --short
   ```
   Every changed generated file (pages, `assets/`, `sitemap.xml`, `tools/sitemap-dates.json`) belongs in the commit
   with its source.
2. Commit with a subject that says what changed for the reader, and a body that says why.
3. Push:
   ```bash
   git push origin main
   ```
4. Wait for the Pages build of that commit:
   ```bash
   h=$(git rev-parse HEAD)
   gh api repos/nader-eloshaiker/black-hole-light-paths/pages/builds/latest --jq '.status + " " + .commit'
   ```
   Repeat every 10 s until it prints `built $h`. If it prints `errored`, read the build's `error.message`.
5. Confirm the live site serves the change. Fetch a changed page with a cache-busting query and grep for something
   new in it:
   ```bash
   curl -s "https://nader-eloshaiker.github.io/black-hole-light-paths/interstellar/?n=$(date +%s)" | grep -c 'id="something-new"'
   ```
6. If a page's text changed a lot, its `lastmod` in `sitemap.xml` has moved. The site owner can ask Google to
   recrawl it in Search Console (URL inspection, then Request indexing). That needs their account; do not try to
   sign in for them.
