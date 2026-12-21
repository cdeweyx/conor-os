# Techniques by visual type

Rules an agent can apply, condensed from the design research. Numbers are starting points; the research lane for a specific visual may refine them.

## Contents

1. Generative fields
2. Contour maps and dot fields
3. Illustration
4. Objects and collages
5. Texture and atmosphere
6. Raster pipeline
7. Type as the visual
8. What the premium sites actually ship
9. Custom glyphs

Pixel-art scenes is the last section, cited by name.

Explainer diagrams, the SVG part contract, and the technical stroke preset are in `explainers.md`.

## 1. Generative fields (random walks, flow fields)

- Generate, don't draw. Seeded numpy or plain-Python walks; the seed is part of the asset.
- Simplify then smooth: Ramer-Douglas-Peucker at about 0.5 to 1.5px, then Catmull-Rom to cubic Bezier so every point stays on the line. One path per walk, coordinates rounded to integers or one decimal. Chaikin is the cheap alternative.
- Three weights, no more: field 1px, envelope 1.5px, hero 3px (nothing under 1px at 1x, by the scorecard). The hero at three times the field reads as intent; 1.5 times reads as noise. Round caps and joins.
- Depth by pre-blended lightness at full opacity. Blend three grays against the ground (on #FBFAF7: #ECEAE4, #DEDBD3, #CFCBC1) and assign by rank. Stacked transparency makes false darker colors at every crossing.
- Taper only the hero: a filled polygon from a width profile, or three stroked segments of rising width when a polygon is too heavy.
- One terminal marker: a dot with a ground-colored ring on the hero tip, a hairline baseline, nothing on field lines.
- Structure plus randomness: two faint envelope curves at plus and minus k times sqrt(t) frame the band (Hobbs).
- Density and edge: 24 to 36 walks, start 10% past the artboard edge, cap the fan angle so the band stays a band.
- Reserve the text zone in the generator, not with a mask or a fade. Paper Desktop ignores SVG clipPath and stroke-opacity, so bend the walks away from the form zone in the generator (scale the overshoot above a guard line to a quarter); dropping segments or laying a ground-colored rectangle over the field both show as a hard cut and a box behind the input. On the web, a clipPath with an even-odd path works.
- Twenty seeds, pick one. The hero should leave the band cleanly with air around its exit: cut it at a `tip_x` about 100px short of the edge instead of letting it run off. Smooth the hero with Chaikin twice and draw it as a polyline; cubic control points on already-smoothed points produce cusps at tight turns.
- A scorecard line can lose to the user's pick. When the field weight the user chose on the canvas is under the 1px floor, keep the pick and log the miss as deliberate in the hand-back note.
- Flow fields (Hobbs): grid at 0.5% of width, extend 50% past the canvas, Perlin angles or quantized to multiples of pi/4 for a sculpted look, minimum distance between curves; short curves read as fur, long as fluid. https://www.tylerxhobbs.com/words/flow-fields
- Python: opensimplex or noise for fields, shapely.simplify for RDP, drawsvg for emission (svgwrite is unmaintained), vpype linesimplify and linemerge as a post-pass. `scripts/linefield.py` shows the walk version with no dependencies.

## 2. Contour maps and dot fields

- Contours: a noise grid, then skimage.measure.find_contours at 8 to 12 levels, each contour one polyline. Topographic at a few KB. One contour in the accent, the rest in the line gray. Label one value in the product's units. https://scikit-image.org/docs/stable/auto_examples/edges/plot_contours.html
- Dot fields: a grid of circles with radius or presence driven by noise or distance from a focus; or real data points (every order as a dot, columns by month) with a handful in the positive color. Compact SVG: one path of `M x y h0.01` segments with round caps.
- Halftone: same grid, radius from a source image's luminance. https://github.com/abhishek-sehgal954/SVG_Digital_Halftoning

## 3. Illustration

- Primitives, not paths: circles, rects, ellipses, polygons, short paths. Dense coordinate data fails in every model. https://chat2svg.github.io/
- Three named groups (background, midground, foreground), five hues max, pre-blended lightness variants of a hue before new colors, one stroke width. https://0xdoublemoon.github.io/tools/2026/06/04/svg-skills.html
- Palette as role slots: each part takes a role (main, highlight, tint, positive, alert, deep), never a hex, and the roles map to DESIGN.md tokens, so a brand swap repaints a whole set in one edit (from kelvinkn17 fun-isometric).
- Render, look, critique, revise, with a stop. The agentic-pelican lesson: know when to stop adding detail.
- People and hands: don't draw them. Open Peeps, Open Doodles, Humaaans (all CC0) recolored to ink and accent; unDraw sparingly (softer, SaaS-looking). Lucide at 96 to 240px for big iconography.
- Line-drawn objects (a field, a course map, a scorecard): single-weight line, one accent, the domain's own drawing tradition. The Masters course map is the benchmark.
- Cartoon figures read low-brow. If the brief wants a character, source it.
- Draw art on the page's own ground so it bleeds off the edge with no frame or card. A cut-out on a contrasting card reads as a stock image dropped in.

## 4. Objects and collages (tickets, stubs, cards)

- Real content: the product's actual items, names, dates. Fake content reads as a template.
- Ticket silhouette as one SVG path (notches included) plus one dashed line for the perforation. CSS masks work on the web; on the canvas use the path.
- Tilt sparingly (2 to 7 degrees), never every item the same way, never a shadow stack.
- Monospace and middle-dot meta strings are template chrome now; a ticket has to earn monospace through the receipt metaphor, and probably shouldn't.

## 5. Texture and atmosphere

- Paper Shaders (@paper-design/shaders-react, Apache 2.0, zero deps): mesh gradient, grain gradient, paper texture, dots, halftone, dithering. Hex-array colors, tuned on the Paper canvas and shipped as props. Texture, not hero. https://github.com/paper-design/shaders
- Grain: feTurbulence at 3 to 6% opacity on the web; test once on the canvas and fall back to a 6% dot grid if filters don't render.
- Lit grain: feTurbulence plus feSpecularLighting gives paper with a light on it. Tune it on fffuel's nnnoise (output free for commercial use), export the SVG, and move the parameters into the script.
- Gradients are on the deny list for a reason. One intense color moment beats five.
- Where DESIGN.md allows a gradient, it earns a place once it's quantized: an ordered dither to three or four palette colors at a visible cell (about 6 to 10px at 1x), filling an inset art panel beside the copy rather than washing behind it. Paper Shaders' dithering does it. A smooth blurred gradient behind centered text is still the tell.
- A full-bleed backdrop behind the copy earns it when it's the page's one material and reads the type: the backdrop thins under each text block (fewer clouds, a lower rung on its ladder) instead of a scrim or a dark box. Its dark state is the same hue ladder continued down, with chroma falling as lightness falls, never a gray or tinted overlay. A second hue gets one job. (joinariapp.com.)

## 6. Raster pipeline (only when approved)

- Style anchor: one fixed paragraph reused verbatim (FIXED: ground hex, accent hex, linework, one light source; FLUID: the subject). Models can't invent and remember at once.
- Palette lock: FLUX.2 takes hex codes and a JSON palette field (a strong hint, so check the output); Ideogram 4 has a first-class palette parameter; Recraft palettes enforce. Everything else: generate near-monochrome and recolor.
- Recolor: `scripts/print-picture.py duotone` (it needs no ImageMagick; with ImageMagick, `magick in.png -colorspace gray +level-colors "#1C1B18","#FBFAF7" out.png` for a duotone onto paper; `magick in.png -remap palette.png out.png` for a hard snap).
- Negative constraints: state the positive invariant ("flat matte surfaces") rather than naming what you don't want; naming it puts it in the image.
- References: index them and say what each does ("style of image 1, object from image 2"); three to five refs, weighted.
- Upscaling: Topaz or Real-ESRGAN at 2x and stop. Magnific adds pores and texture, which is the slop.
- Alpha: native from Recraft, Ideogram's API, GPT Image; otherwise render on white and on black and recover alpha from the pair.
- Vectorize only flat art: Recraft native SVG, then Vectorizer.ai, then vtracer locally.
- Ten candidates, a vision critique pass, regenerate the losers. Script over MCP so the anchor and palette live in version control.
- Asset gate for generated raster (from Appllama's image-assets): an icon set or any repeated element is one sheet from one prompt, then sliced, so the set shares a style. Check every edge at 400% for halos and matte fringes. On a two-theme product, generate theme twins or place the asset on a surface that doesn't change with the theme. App icon at 1024, no alpha, no rounded corners (the OS masks it), judged at 60px; a concept that dies small gets simplified.

## 7. Type as the visual

- The question or headline at display size (48 to 64px), tight leading, one accent word at most.
- A cycling line of real examples under the field beats an illustration for a monochrome product.
- Custom or lesser-known faces are the differentiator; Inter or Geist at default settings signals that nobody chose (tuned, they're fine: landing-page's `references/craft.md`, Type system). Velvetyne (OFL, credit the designer) has the experimental display faces for this; never as the UI family.

## 8. What the premium sites actually ship

Stripe's hero is a WebGL shader over 150 inline SVGs. Vercel stacks six layers, vector first paint, shader last. Linear has 219 SVGs and no canvas; depth from a surface ladder and hairlines. Nobody ships a pure generative SVG hero. The premium feel is a small vector layer under CSS with strict weight and lightness discipline, one confident decorative move, and typography doing the heavy lifting. https://rauno.me/craft/vercel

## 9. Custom glyphs: construct, render, check

Professionals construct line icons from numbers, not freehand: a keyline grid, a centered stroke, padding, radius by element size, a minimum gap tested with a rolling circle, one cap and join style, a blur test against a reference circle (Lucide, Octicons, Material, Phosphor, IBM, Atlassian guides). An agent typing path coordinates from memory drifts off grid, leaves tangents, and mixes stroke weights; the fix is mechanical, not taste.

Recipe, when nothing exists to source:
1. One-line brief naming one object cue and one state cue ("soufflé; it fell in the middle").
2. Pull proportions from a real reference (a photo, a rulebook diagram, a sourced icon's geometry). Tracing (potrace, vtracer) and generative vector give filled silhouettes, never centerline strokes; take proportions only.
3. Construct in a script (drawsvg, MIT) from named anchors on a 4px grid using lines, rects, circles, and computed arcs inside one keyshape, at a fixed 1.5px round-capped stroke. Spot glyphs at 140px run 1.2% stroke to height (illustration weight); icons run 6 to 9%.
4. Render with resvg (MIT) at 1x and 50% beside a reference circle. Gaps stay at 6px or more so the 50% render survives.
5. Check: reads at 50%, stroke count under twelve, one hue, one cue that names the object, no tangents, consistent stroke, optically centered, balanced negative space, no scene. Adjust anchors until it passes; three passes, then stop.
6. Family-check against the product's existing glyphs; keep the script as the source and name the layer with it.

## Pixel-art scenes (cities, skylines, night and dawn)

From a two-lane research pass on pixel-art city scenes. The main sources are [Slynyrd's Pixelblog](https://www.slynyrd.com/blog), [saint11's tutorials](https://saint11.art/blog/pixel-art-tutorials/), [Derek Yu](https://www.derekyu.com/makegames/pixelart.html) and [Cure on Pixel Joint](https://pixeljoint.com/forum/forum_posts.asp?TID=11299).

- **The one move:** set the sky's value first, then hang every plane a fixed step off it, with the subject on a middle rung. An agent's first pass misses on value structure and form, not resolution.
- **Canvas:** work small. The masters work around 128 to 200 units wide. Use one pixel size everywhere, never mixed. A 4px unit stays whole at 1, 1.25, 1.5, 1.75 and 2x; 3px doesn't.
- **Palette:** 20 to 24 colors per theme, built as ramps of 4 to 5. Each step moves 3 to 5 L* and 5 to 10 degrees of hue. No pure black or white. One color covers 20 to 40% of the frame. The accent is the complement of the main hue and is rationed.
- **Value and light:**
  - At night the sky isn't the darkest thing (sky L* 10 to 22, structure below it).
  - Light covers 0.5 to 1.5% of the frame.
  - Each building has two faces 20 to 30 L* apart.
  - Glow is three stepped colors (core, mid, halo), never a blur.
  - A 1px rim light in the light's color replaces outlines.
  - A fix never flattens a large mass to one tone to kill its noise. Remap it onto a short ramp, since a flat mass reads as a hole.
  - A light the composition depends on sits inside the primary crop, not only in the wide master.
- **Depth:** 5 planes about 10 L* and 10 to 15 degrees of hue apart. Far planes get 1 to 3 colors, low contrast, cool tones and no windows.
- **Clusters and lines:**
  - Lines run at 0, 45 or 90 degrees, or in even runs.
  - On a curve, run lengths only grow or only shrink.
  - No banding: stacked bands never end on the same row.
  - Break up sky gradients with 1-unit horizontal streaks, not checkerboard dither. Dither only to taper an edge, and keep the two colors within about 6 L*.
  - No anti-aliasing on silhouettes. No outlines.
- **Detail density** (share of neighboring pixels that differ): 25 to 35% at 2 or 3 focal spots, 10 to 18% elsewhere, 2 to 6% in sky and water. Quiet isn't empty.
- **City specifics:**
  - Windows are 1 unit, with unlit ones 3 to 6 L* off the facade.
  - Lit windows are about 5% of building area and clump in runs.
  - Night stars: about 70% dim, 25% mid, 5% bright.
  - At dawn the sky carries the warm hue, the buildings sit darker than the sky, and windows take the complement.
  - Reflections are about half the source height. Ripples move 1 pixel at most.
- **Route:** for themeable scenes, keep a script but paint into an indexed pixel buffer with hand-authored stamps, and export SVG per theme. Plain snapped vector shapes stay flat. Image models can't hold landmarks or matching themes.
- **Extending a shipped scene** (a wider camera, flanks beside a strip whose middle must stay cell for cell): quiet ends come from fewer props and a roofline stepping down to the edges, never from one stamp repeated. Mix the kinds the way the shipped stretch does. A kind whose floors count up from the ground puts every window row and stoop on one beat across a run of it, and critics read that as tiling. Use a kind at most once per extension. On the two sides of a centered focal point, differ in kind at every position, since a phone shows both ends at once and a mirror reads as copy and paste. The generator checks the middle against the shipped generator cell for cell at every state, with a row that fails at a one-cell offset.
  - **Widening a locked frame** (a crop shown to the user, now wider): paint the locked generator's own world through the same camera made wider, and assert 0 px changed in the locked area before anything else runs. Then hunt the locked generator for edge treatments (a cut, fade or trim at its old frame edge), since each one seams at the old edge once the frame runs past it; patch them at load, never in the reference's file.
  - **Branch on a flag, not on width.** A crop rendered from a slightly wider scene (W + 2 for the edge trim) crosses a width threshold before the crop does, so set a flag on the scene when it's built and branch every theme and guard on that.
  - **Relighting by color needs a place.** Two parts that share a hex (sky and glass) both move when one is relit, so bound each color rule to the rows and columns where it applies.
  - **New things entering at the frame edge** take the values of the plane they sit in (a far tower gets the skyline's tones, not its near-face ones), and each theme's per-part passes (night panes, glints) get a guard so they don't land on it.
- **A generator folder names its module type:** it carries its own `package.json` (`"type": "commonjs"` or `"module"`), since a repo that later goes ESM breaks a CommonJS generator in place. A read-only reference generator loads by compiling its source as CommonJS, never by editing it.
- **Seasonal overlays** (snow, strung lights, wreaths on a shipped night): snow lies in lumps of 3 to 6 cells in three tones with bare cells between, so no cap reads as a ruled row, and never at quay or water level. Falling snow's value follows its depth: the near flakes (2 x 2) are one solid tone and the brightest, the mid flakes a step below, the far flakes (1 cell) within about 10 L* of the sky, or the far ones read as stars and the near ones as gray chips. A hanging string is a curve with a flat bottom run and steps that lengthen toward its pins, never a straight run of single-cell 45-degree steps, which reads as a truss, and never a straight bead row, which reads as a ruled line. Space bulbs at the scene's own lamp spacing or wider, so the subject's light still wins the squint. Decoration on a near cluster thins until each piece reads alone (a tree as a pine with its lights covered, a wreath clear of every window). The overlay adds cells as its direction; its polish rounds fix it by cutting or reshaping its own cells, never by adding a pattern (`hifi-design`'s remove-only rule for generated art).
- **Leave room for motion:** keep the same shapes in both themes, one cell per light, and separable layers, so window twinkle, water shimmer and a theme-toggle sunrise can be added later.
