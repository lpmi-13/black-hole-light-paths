# Black Hole Light Paths

[![Live demo](https://img.shields.io/badge/demo-live-ffb25e?style=flat-square)](https://nader-eloshaiker.github.io/black-hole-light-paths/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Pages](https://img.shields.io/github/deployments/nader-eloshaiker/black-hole-light-paths/github-pages?label=pages&style=flat-square)](https://github.com/nader-eloshaiker/black-hole-light-paths/deployments)

An interactive, ray-traced black hole simulator. It answers why you can see the back of a black hole's accretion disk, shows how gravity slows time near it, and explains the black hole Gargantua and Miller's planet from the film *Interstellar*.

**▶ Try it: https://nader-eloshaiker.github.io/black-hole-light-paths/**

![Ray-traced black hole with its accretion disk bent over and under the shadow](assets/social-preview.png)

## What it shows

The site reads as seven short chapters, one per page, with a route bar at the top that shows where you are. Your settings (black hole, spin, gravity, view and the Endurance's place) carry from page to page; they stay in your browser's local storage and are forgotten after a day.

1. **The picture.** Every pixel is a light ray traced backwards from your eye through the curved space around a black hole whose spin you can set, from none (Schwarzschild) to almost the maximum (Kerr). It runs live on your GPU with WebGL. Without a graphics chip (software drawing) the two ray tracers switch themselves off, because one software frame can take minutes; everything else still works. Beside it, a side view shows a cross-section along the centre line of the picture: the real paths light takes from the disk to you, with animated photons.
2. **Interstellar.** How Gargantua and Miller's planet from the film work: a live render of Gargantua at the film's angle (as the film drew it, with Kip Thorne's spin, with Doppler brightening, or with light bending turned off), and animated diagrams of the bent light paths, the 1 hour = 7 years clocks, and why the hole has to spin.
3. **Time.** A time map of the black hole, with its settings beside it, and clocks that show how gravity slows time. Then why light never slows down where it is (it only seems to from far away: slow clocks and stretched distance, the Shapiro delay), how speed (special relativity) and gravity (general relativity) each slow clocks, one mutually and one one-sidedly, and how Miller's planet has both: about 6 of its 7 years per hour come from gravity and 1 from its speed of half the speed of light.
4. **The trip.** Could you survive a trip to Miller's planet? Three legs, one after another: catching the planet, crossing the disk, and getting close.
5. **The planet.** Life on Miller's planet: why it never falls in, why a black hole is no cosmic vacuum cleaner, and why it has kilometre-tall waves in knee-deep water (Gargantua's tides rock the planet and slosh its ocean, as Kip Thorne explains).
6. **The dive.** Follow Cooper's dive into Gargantua: a second live ray tracer shows what he sees as he falls freely to the horizon (looking ahead or back), and a side panel shows how the Endurance sees the Ranger redden, fade and freeze.
7. **The maths.** The equations behind it, with sources.

The light paths are colour-coded:

| Colour | Path |
| --- | --- |
| Orange | Near side of the disk, almost straight to you |
| Blue | Far side, top surface, bent **over** the hole |
| Pink | Far side, bottom surface, bent **under** the hole |
| Green | Light that wrapped around the hole (the photon ring) |
| Grey | Rays that fall in: the black shadow |

## Controls

The sliders click into steps, so every value you land on is a meaningful one.

- **Black hole.** Gargantua comes in two versions. *Gargantua, as in the film* is chosen when the page opens: spin 0.6, the spin the film's images were rendered with (James et al. 2015). *Gargantua, Kip Thorne's spin* is within 10⁻¹⁴ of the maximum, which Miller's planet's 1 hour = 7 years needs. Each choice (the two Gargantuas, Sagittarius A*, M87*, Cygnus X-1, GW150914, a 10-Sun black hole and Earth squeezed into a black hole) sets its real spin, full gravity and real size together. If you then move the spin or gravity sliders, the chooser says what you changed, the list marks it "(changed)", and a Restore button puts the preset back.
- **Spin** steps through none, 0.1 to 0.6, 0.67, 0.8, 0.9, 0.95, 0.99, 0.998 and Gargantua (within 10⁻¹⁴ of the maximum). Every black hole in the chooser sits on one of these stops.
- **Viewing angle** in whole degrees from 0° (exactly edge-on) to 90° (looking straight down), or press *Sweep the angle*.
- **Gravity strength** in 10% steps from 0% (light travels in straight lines) to 100% (real physics).
- **More options**: colour the picture by light path, Doppler brightening, and labels for the parts of the black hole that follow the picture as you change the angle. The key to the light paths and a list of things to try are one click away.
- **Time map**: the black hole drawn to scale against a marble, a marathon, the Sun and planetary orbits, with a scale bar and distances in km or AU. It zooms to follow the Endurance, from the whole disk to close around the hole, where the event horizon, photon sphere and Miller's planet's orbit are labelled. The Endurance's slider clicks onto Miller's planet's orbit, both edges of the disk and the photon sphere.
- **Miller's planet** is always on the map, with a clock hand that turns at its rate, and has its own clock and card. Lower the spin and no stable orbit reaches the film's distance, so the planet is pushed out to the closest stable orbit (at Sagittarius A*'s spin of 0.9, an hour there is about 2 hours 42 minutes for you). Lower the gravity and its clock speeds up.
- **Clocks**: you, the disk, the photon sphere, Miller's planet and the Endurance, compared on one shared timeline where each step is 10× more time. Watch minutes, days and years pile up with a time-lapse of up to 1 year per second; the gap between two clocks is the slowdown. Live readouts show the head-to-feet stretch and hovering thrust on the Endurance.
- **Miller's planet scene**: a short scene recreating *Interstellar*'s 1 hour = 7 years that ends when Romilly's 23 years, 4 months and 8 days have passed. It picks Gargantua and puts the planet on a real orbit where its clock runs 61,000 times slower; the page explains why only that much spin allows it.

## The physics

Photon paths are traced through the Kerr metric in Kerr–Schild coordinates, integrating Hamilton's equations for each ray with fourth-order Runge–Kutta steps that are short near the hole and long far out. Units are the non-spinning event-horizon radius. Rays are traced from the eye, which is the same as tracing light forwards in time around a hole spinning the other way; those coordinates stay smooth where such rays cross the horizon.

With no spin this is the Schwarzschild case: a photon sphere at 1.5 horizon radii and a shadow of about 2.6 horizon radii. At high spin the shadow flattens on the side turning towards you, the horizon shrinks towards half size, and the disk's inner edge (the innermost stable orbit, Bardeen, Press & Teukolsky 1972) moves in from 3 towards 0.5 horizon radii. The side view traces the same rays in 3D and draws them flattened onto its slice.

Time dilation uses the same geometry, in the disk's plane (Bardeen, Press & Teukolsky 1972). Without spin, a clock hovering at distance `r` runs at `√(1 − rₛ/r)` of the distant observer's rate, and a clock orbiting with the disk at `√(1 − 3rₛ/2r)`. With spin, a hovering clock is the one carried round by the spin with zero angular momentum, running at `√(Δr²/A)`, and orbiting clocks follow the Kerr circular-orbit formula. A planet orbiting where 1 hour costs 7 years needs a spin within 1.3 × 10⁻¹⁴ of the maximum. Photons in the side view are timed by the distant observer's clock using the Schwarzschild coordinate speed of light, so they visibly slow near the hole (the Shapiro delay).

Cooper's dive uses Kip Thorne's spin. He falls from rest at 10 horizon radii, 3° above the disk, with no angular momentum (energy 1, Carter constant 0), so he keeps that angle and reaches the horizon after 5 hours 38 minutes on his own clock. His view traces each ray back in time through the real hole, starting from his own 4-velocity and an orthonormal frame. Light that lingers near the horizon would take hundreds of steps, so once a ray heads inwards within 1.5 (or comes within 0.1 of the horizon) the tracer uses the photon's conserved energy, angular momentum and Carter constant: in Mino time the polar and radial motions separate, which gives when the ray next crosses the disk, and at what radius and angle. At Gargantua's spin the horizon lies within 10⁻⁷ of r = M, finer than the GPU's single precision can resolve, so this step carries the height above the horizon (exact from JavaScript at the camera) instead of r, and picks whichever of two equal forms of the angle's rate does not subtract nearly equal numbers. In the film's look, light stretched more than about 3 times starts to fade, and beyond 25 times it is black. The Endurance's panel uses the time light from each moment takes to reach it, and its redshift.

The dive also shows debris. Rocks sit in the disk on a grid of cells, each band turning at its own speed. Where a ray meets the disk, the shader walks up to six cells back towards the camera and checks whether the ray passes through a rock first, so the rocks are lensed like the disk at almost no cost. Each rock is an oblong body stretched along a tumbling axis, with an outline of 5 to 7 irregular corners that turns as it tumbles; sitting in the gas, it is heated to about the gas's temperature and glows like an ember: hottest at its base, cooler and redder towards the top, where it loses heat to space. (Real rock would melt and boil away in gas hot enough to glow; the page lists this among its simplifications.) Sizes run from gravel to a few boulders. Rocks smaller than a pixel fade out, measured with screen-space derivatives so lensed images count too. Dust around the Ranger is a 2D layer of a few hundred streaks in Cooper's own frame, moving in the direction the debris really moves past him (circular orbits against his straight fall); the readout gives that speed. The rocks and dust are drawn far larger than real and the dust's motion is slowed so it can be seen.

Simplifications: near a spinning hole, heights above the horizon are differences in the r coordinate, the head-to-feet stretch is the value in the frame turning with the hole, the side view's photon timing ignores spin, the disk is infinitely thin and reaches out to 12 horizon radii, the disk colours and texture are artistic, and the Doppler option has hand-tuned brightness.

## Interstellar

The picture of a lensed accretion disk is the effect behind the look of Gargantua in *Interstellar* (2014), rendered by Double Negative from equations worked out with Kip Thorne. See Thorne, *The Science of Interstellar* (2014), and James, von Tunzelmann, Franklin & Thorne, [Classical and Quantum Gravity 32, 065001 (2015)](https://doi.org/10.1088/0264-9381/32/6/065001). This project is not affiliated with the film or its makers.

## Running locally

The site has seven pages, one per chapter, joined by a route bar at the top: the picture (`index.html`), `interstellar/`, `time/`, `trip/`, `planet/`, `dive/` and `maths/`. They share one stylesheet and one script in `assets/`. There are no dependencies. Serve the folder and open it in any modern browser:

```bash
git clone https://github.com/nader-eloshaiker/black-hole-light-paths.git
cd black-hole-light-paths
python3 -m http.server 8000      # then open http://localhost:8000/
```

The pages are written from one source file, `src/site.html`, which holds every chapter, the styles and the script. After editing it, run `python3 tools/build.py` (Python 3, standard library only). The build points links between chapters at the right page, sends old single-page links such as `/#survive` on to their new page, and writes `sitemap.xml`, where each page's date changes only when its content does.

## Author

Created by **Nader Eloshaiker**: [LinkedIn](https://www.linkedin.com/in/nadereloshaiker) · [GitHub](https://github.com/nader-eloshaiker)

## Contributing

Bug reports, physics corrections and ideas are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) © 2026 Nader Eloshaiker

## Privacy

The live site counts visits with [GoatCounter](https://www.goatcounter.com/), which sets no cookies and collects no personal data, so no consent banner is needed. See the [privacy notice](https://nader-eloshaiker.github.io/black-hole-light-paths/privacy.html).
