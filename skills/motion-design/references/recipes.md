# Recipes per motion

Technique, library, code size, budget, and the review artifact for each motion that tends to earn its place on a data product. Default to the CSS version; reach for a library only when the row says so.

| Motion | Worth it when | Technique | Library | Size | Budget and reduced motion | Review artifact |
|---|---|---|---|---|---|---|
| Hero reveal | Every surface, once | Opacity plus translateY(8px), stagger 60ms in element order | CSS keyframes or WAAPI | 15 lines | Under 1s total; final frame under reduced motion | Four-frame strip |
| Chart or line draw-in | A line that means "in the order it happened" | `stroke-dasharray` and `stroke-dashoffset`, or Motion `pathLength` 0 to 1; 600 to 900ms ease-out; labels fade 150ms after | CSS or Motion `motion.path` | 15 lines | Runs once on first paint; static path after; final frame under reduced motion | Four frames: empty axes, 30%, 100%, labels landed |
| Number roll | Hero stats on entry and on change; never table cells | Digit roll, 500 to 700ms ease-out, tabular figures | NumberFlow (MIT, WAAPI, reduced-motion default); @kitlangton/rolling-number (MIT, no deps) when rolls must be interruptible on rapid re-runs | One component | Entry and value change only | Three frames: zeros, mid-roll, settled |
| Ticker or marquee | Breadth in fixed space | Duplicate the set (each with its trailing gap, so -50% is exactly one period), `translateX(-50%)`, linear, speed in px/s (about 30) so the loop follows the content; paused on hover, focus-within, hidden tab, offscreen, and a visible Pause inside the strip (hover alone doesn't meet WCAG 2.2.2); focus seeks the loop to the card instead of scrolling; hard clip unless the product allows gradients | CSS | 20 lines | Compositor-only; pause offscreen; single set and no motion under reduced motion | One still with the seam visible plus a 15s clip |
| Ambient backdrop drift | A generative field that should feel alive | Shader with slow speed, or a CSS mask sliding over a static SVG field; period 20s or longer, low amplitude | Paper Shaders, or CSS | One component | DPR cap 1.5; pause offscreen; one frame under reduced motion | Two stills (t=0, t=10s) plus a 10s clip; the drift must be invisible mid-sentence |
| Micro-feedback | Press, toggle, hover on interactive elements | Scale 0.96 to 0.98 on press, 120ms, ease-out | CSS | 5 lines | Interactive elements only | One before-and-after pair |
| Editor open (overlay anchored to a field) | A control opens from the thing that was clicked | Opacity plus scale 0.98 to 1 with transform-origin at the trigger, 200ms ease-out; exit 160ms | CSS or Motion AnimatePresence | 15 lines | Interruptible; final state under reduced motion | Three frames |
| State change (result updates) | A number or chart changes after a re-run | Number roll plus a 200ms crossfade of the chart; no re-draw-in | NumberFlow plus CSS | 20 lines | On change only | Three frames |
| Icon morph (menu to close, play to pause, sort direction) | A control whose two states are one glyph | morphicons `smooth` preset (stiffness 170, damping 26, no overshoot); set `reducedMotion="user"`, the default is never | morphicons (MIT, about 7KB, no deps) | One component | Interactive elements only; final glyph under reduced motion | One before-and-after pair |
| Regroup (marks move to new groups, a calendar's squares to blocks) | A toggle re-sorts a chart's marks | A wave by group, left to right (about 32ms a group), each mark to the nearest free slot of its kind in its own group so most move in their own lane; ticks stay and slide; `--ease-in-out`, about 440ms a mark, under 900ms total. A whole-chart row-by-column stagger moves every group at once and reads as a diagonal smear | WAAPI, one animation per mark, retargeted from its own progress | 40 lines | A mark already moving leaves at once; final frame under reduced motion | Dense strip through the wave, plus before and after |
| Wall filter (a wall of marks or posters; a list of text rows adds rule 16's guards) | A filter changes which marks, posters or rows a wall, calendar or list shows | Marks that stay glide to their new slots on the regroup's timing (FLIP, `--ease-in-out`, about 440ms); leavers scale and fade out on the fast exit; arrivals grow in, starting about 60ms in. Before staggering arrivals, sum the whole wall's on-screen opacity per frame and keep the floor above 0 (it bites when few marks stay): leavers on an out curve are mostly gone by 60ms, so arrivals at 120 left the wall blank for about 50ms | WAAPI, one animation per mark | 40 lines | Final frame under reduced motion | Dense strip through the first 200ms, with the summed opacity per frame |
| Section fade-ups, parallax, cursor trails, page transitions, spinners | Never on a data product | | | | | |

## Pixel art that answers

For an illustrated or pixel scene on a front door. The idle layer is the default experience and the pointer is an egg (`preferences.md`). Every line here is inferred from the builds and critic rounds.

- **The art answers; nothing is drawn over it.** A pointer effect (light, click ring, wake) touches only cells whose material can respond (structure, lights, water), never page or sky. A ring stepping every cell read as a stock ripple laid across depth; stepping only the scene's materials reads as a pulse through the city. The first-time viewer called the same three eggs fake for three rounds until each was tied to the art's materials.
- **Light by the material ladder.** Each role steps to its own lighter family color on the edges facing the light (a rim light). Mixing every role toward one pale target paints a gray or cream disk over the art.
- **A pale theme has no headroom.** On dawn or pastel art a light steps one rung toward warm (peach), on edges only; toward white it reads as a wash or a bug.
- **Each theme gets its own idle beats,** with shape and direction (birds, the art's own cloud used as a stamp). The dark theme's beats recolored read as dead on pale art.
- **Reach is the share of the scene it changes,** plus the distance where the change is visible, not a radius alone: a 160px radius lit about 9% of the scene. The reference lane put the tier under about 1%, visible within 60 to 85px. Build a lane split as `?r=tight|wide`.
- **Palette steps are monotonic per cell,** with a fixed Bayer threshold per cell, so no cell flickers back and forth across a threshold while a transition runs.
- **A theme transition goes through an authored key palette** (two legs, dawn to key to night), since a straight mix of two palettes passes through gray.
- **Swapping in the other theme's palette breaks where a sky is the page color:** a spread leaves a hard edge at the gradient's first row and a light rectangle on a dark page. A bounded porthole that also flips page cells was the best of three forms, and the egg still got cut, so get a still first (SKILL.md, Frame).


## Pixel glyph eggs

For a small pixel glyph that answers a hover nearby (a book, a pencil and a manual on an About page). Inferred from the builds and two critic rounds.

- **Frames swap whole and share the rest frame's origin and viewBox.** An art script that trims each frame to its ink shifts any frame whose bounding box differs, so a frame that moves past the rest box declares the overhang and draws outside the viewBox (`overflow="visible"`), inside the slot and the hover tile. The rest frame never moves.
- **Two beats for a one-cell move.** At 16px a single one-cell shift held under about 150ms went unseen at true 1x; two beats on one clock (60 apart, done by about 180) read as meant. Move the way the object is used (a book pulled off the pile, not tidied onto it).
- **A held state steps open and steps back from the frame on screen,** the close faster than the open, and an in-between frame keeps the rest frame's silhouette so it reads as the object moving, not a swap.
- **Gate it as the hover tile is gated** (`(hover: hover) and (pointer: fine)` and not touch). `pointerType === 'mouse'` plays on a coarse-primary device's trackpad with no tile and skips a pen that shows one.
- **A swap by `hidden` on inline SVG needs `[hidden] { display: none }`:** SVG has no UA rule, and a component's `display: block` shows every frame stacked.

## Text that lands into focus

A first-view landing where the words come into focus (blur, a small rise, a fade), as ethanchng.com does. Measured on a site's home page:

- **Two beats, not a cascade.** At a 40ms step on a 700ms curve, the blocks resolve together and it reads as one rack focus. The header leads, and the content block lands as one unit a clear beat later (160ms). A per-row cascade under a hero reads as a template fade-up.
- **Three tracks on one start.** Focus clears on the front-loaded curve (`.2,.8,.2,1`, 700ms). Ink follows close behind it (ease-out, 550ms), and the rise takes the full 700ms (8 to 10px). On one shared curve, a line is either sharp but gray or inked but smeared.
- **Start the LCP text at opacity .1, never 0.** Chrome doesn't count an opacity-0 paint. A fade from 0 moved LCP from 120 to 804ms; from .1 it stayed at 120ms (4x CPU, median of 7).
- **Key it to a marker nothing clears.** The pre-paint head job sets it. A landing keyed to an attribute the art's engine flips about 150ms in got canceled mid-motion.
- **Skip it on an in-site arrival** (`navigation.activation.from`), where the page switch already brings the content in, so the two rises don't stack.
- **Animate the children, not the box the art measures.** A header's own box stays put, so a text guard measured mid-landing is still right.
- **Pure CSS, `fill: backwards` only,** so hovers and scroll reveals own the elements once it ends.

## Code shapes

Ticker (CSS):

```css
.track { display: flex; gap: 12px; width: max-content; animation: ticker 75s linear infinite; }
.track:hover, .track:focus-within { animation-play-state: paused; }
@keyframes ticker { to { transform: translateX(-50%); } }
.viewport { overflow: hidden; mask-image: linear-gradient(90deg, transparent, #000 6%, #000 94%, transparent); }
@media (prefers-reduced-motion: reduce) { .track { animation: none; } .track > .dup { display: none; } }
```

Line draw-in (CSS):

```css
.hero-path { stroke-dasharray: var(--len); stroke-dashoffset: var(--len); animation: draw 800ms var(--ease-out) forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .hero-path { animation: none; stroke-dashoffset: 0; } }
```

Set `--len` from `path.getTotalLength()` once, or use Motion's `pathLength` in React to skip the measurement.

Reveal (WAAPI, one function):

```js
const seq = [["h1", 0], [".helper", 60], [".input", 120], [".cta", 180]];
if (!matchMedia("(prefers-reduced-motion: reduce)").matches)
  seq.forEach(([sel, delay]) => document.querySelector(sel).animate(
    [{ opacity: 0, transform: "translateY(8px)" }, { opacity: 1, transform: "none" }],
    { duration: 200, delay, easing: getComputedStyle(document.documentElement).getPropertyValue("--ease-out").trim(), fill: "both" }));
```

## Library notes

- Motion (motion.dev): MIT core; `AnimatePresence`, layout animations, `pathLength`, springs. Motion+ is a one-time license for Ticker, AnimateNumber, and an AI kit; not needed for the recipes above.
- NumberFlow: dependency-free, WAAPI, respects reduced motion by default, about 2.5kb.
- morphicons: closed-form rotation between two paths, no Flubber; Motion can't morph paths on its own.
- Paper Shaders: `@paper-design/shaders-react`, Apache 2.0, hex-array colors, `speed` and `pause` props, the same shaders as the Paper canvas.
- GSAP is free for commercial use since 2025; use only for a timeline CSS can't express (rare on a data product).
- Lottie and Rive are for illustrated, stateful characters; wrong register here. Video loops read as stock on a data product.
