---
name: explainer-diagram
description: Add or change an animated explanatory diagram (inline SVG) with its numbered "why" steps. Use when a section is all text, when an idea needs showing rather than telling, or when asked for a diagram, figure or animation.
---

# Explainer diagrams

The site explains with animated diagrams beside short numbered steps. A diagram must make one idea visible. If it
only decorates, leave it out.

## Shape

Put the figure and its text side by side in a row. On narrow screens the text comes first. Follow an existing
example rather than inventing a new layout: the `.film-row` blocks in the Interstellar chapter, or the `.leg-panel`
articles in the trip chapter.

```html
<div class="film-row">
  <figure>
    <svg class="dg" viewBox="0 0 420 240" role="img" aria-labelledby="xTitle">
      <title id="xTitle">One sentence that says what the diagram shows</title>
      …
    </svg>
  </figure>
  <div class="film-text">
    <h3>Why …</h3>
    <ol class="why" aria-label="Why">
      <li>First step, one idea.</li>
      <li>Second step.</li>
    </ol>
  </div>
</div>
```

## Rules

1. **One idea per diagram.** Write the caption first. If it needs "and", it may be two diagrams.
2. **Steps.** Three or four short steps, each one sentence or two. Each step names what to look at in the
   drawing ("the blue path", "the minute hand").
3. **Colour has meaning.** Use the light-path tokens only for light paths: `--direct` orange, `--over` blue,
   `--under` pink, `--ring` green, `--fall` grey. Use `--time` for clocks, `--scale` for distances and orbits,
   `--muted` for secondary labels. Never violet or purple.
4. **Legend.** Every legend or key item must appear in the drawing. Prefer labelling things directly over a key.
5. **No collisions.** No label may sit on a line, a path or another label. Check at full width and at 400 px.
6. **Scale honestly.** If something is drawn larger or closer than real, say so in the drawing ("even closer than
   drawn").
7. **Motion explains.** Use SVG `animate` / `animateMotion` (photons travelling along a path, a hand turning).
   Loops are slow enough to follow. `@media (prefers-reduced-motion: reduce)` already stops `.dg` animations; make
   sure the still frame still reads.
8. **Text size.** Use the `.dg text` classes (`hd`, `small`, `mut`, `big-num`). Do not go below `small`.
9. **Accessible.** `role="img"` and a `<title>` that states the idea.

## Live renders

For a ray-traced view instead of an SVG, reuse the shared shader through `initGL` and get the context with
`fastGL(cv)`. Add the canvas to the resize list, to a `ResizeObserver` and to `viewWatch`, and draw only when it is
on screen (`isOn`). See `filmTick` for a small example.

After the change, run the `preview` skill.
