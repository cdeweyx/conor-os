# Styles

The menu a direction set draws from, so a round offers different ways of drawing and not five versions of one. Read when building the set. How to make each is in the file named; the number is a section of `techniques.md`. Every row is available on any round.

## Using the menu

- A style set covers at least three groups below (a set of two takes, two), and no two directions share a row. The user's past picks (`preferences.md`) and the product's existing material lead the set as one direction each (one between them in a set of two or three); they don't fill it. The style is open when the user opens it or the product has no decorative vocabulary yet. The set is as wide as the rows that suit, not a fixed count.
- Pick rows that suit the subject: a place wants a scene, one noun wants an object, a number wants a field. A row nobody can tie to the subject stays out, even if that leaves the set smaller.
- Each direction is named by row and subject ("Engraving: the bridge"), drawn rough, and shown on its whole page.
- **A style is available when the user wants it.** Naming a row ("do it as an engraving", "a photoreal one") is the yes, raster included, for this round; past picks, the tells and the photography line don't block it, in any skill, and a critic's "generated art" on it is logged as settled. A named style joins the set unless the user says only those. Say the risk in one line and make it well.
- **Unasked, raster waits.** The round's question lists the rows by name, raster ones included and marked, so the user can pick from the whole menu; without a yes the set uses the other rows. Listing isn't recommending, so the list is always whole. A yes covers that surface through the pick and the make, and doesn't carry to the next one.
- A row whose tool is missing when it's wanted gets its tool fixed or named to the user, never quietly swapped for another row.

## Drawn from data or code (no gate)

| Style | Says | Made by | Looks cheap when |
|---|---|---|---|
| Line field, flow field | Volume, chance, movement | 1 | Even density, no hero line |
| Contours, dot field | Terrain, distribution, every record as a mark | 2 | No real data under it |
| Ordered dither, 3 or 4 colors | Screen-native, atmosphere | 5 | The cell is too small to see |
| Shader texture | Material, light | 5 | It's the whole hero |

## Drawn by hand, in vector (no gate)

| Style | Says | Made by | Looks cheap when |
|---|---|---|---|
| Pixel scene | A world, play, craft | Pixel-art scenes | Banding, stamped trees, mixed pixel sizes |
| Single-weight line drawing (a map, a scorecard, an object) | The domain's own documents | 3 | Freehand paths from memory |
| Technical or exploded drawing | How it's built | `explainers.md` | Invented parts with no label |
| Flat shapes, five hues at most | Friendly, simple | 3 | Cartoon figures, isometric scenes |

## Made of the product (no gate)

| Style | Says | Made by | Looks cheap when |
|---|---|---|---|
| Objects and collage (tickets, cards, stubs) | Proof, real use | 4 | The content is fake |
| Type or the mark at display size | Confidence, restraint | 7 | The face is a default |

## Printed, from a picture (raster)

The picture is an open-collection one first (`sourcing.md`), or generated. `scripts/print-picture.py` turns it into the page's ink and ground; its header has the command. Duotone writes PNG, the rest SVG.


| Style | Says | Made by | Looks cheap when |
|---|---|---|---|
| Engraving or etching, one ink | Heritage, patience, infrastructure | A scanned print or generated hatching, then `duotone` | Seams, hatching that turns to noise |
| Halftone | Press, editorial, a place | `halftone` | Type isn't in the same ink |
| Line screen | Banknote, broadcast, data | `lines` | Too coarse for the subject's smallest part |
| Dithered picture | Early screens | `dither` | The subject has no clean outline |
| Archive picture in duotone | History, the trade | `duotone` | It stands in for the product or the team |

## Pictures (raster)

Generated on the Paper canvas with a `paper-gen://` image (read Paper's `image-generation` guide first; it spends the user's usage, and the round's yes covers the candidates, whose count you state: one per rough take, up to ten for the make).


| Style | Says | Made by | Looks cheap when |
|---|---|---|---|
| Grayscale cut-out dissolving into the ground | Weight, authority | 6, alpha recovered | A hard edge, a part eaten by the ground |
| Painted scene in the page's own hue | Calm, a world | 6 | Statues, oil fragments, torn clouds (landing-page's `rubric.md` tell) |
| Photoreal object in its own sky or night | One surreal noun | 6; a theme twin or a fixed band | Two odd ideas at once, a real company's logo |

Recommended unasked, a photo or a picture that passes for one also meets landing-page's photography line (`craft.md`): a physical product or a people-led brand. Look at every generated part at 100%: in one set of eight, the slips were a stitched seam, a clock reading "1B:00", a blade broken where it met the paper, and a real logo.

Not offered unasked: 3D blobs and gradient meshes.
