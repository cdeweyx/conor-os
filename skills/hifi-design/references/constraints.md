# Hi-fi constraints

Read end to end before every surface's token plan, so the user never has to say these. Revision checks are in `checks.md`; the cases behind the rules, in `learnings.md` and `constraints-archive.md`.

Contents: Deny · AI-look clusters · Data surfaces · Copy and controls · Cards and lists · Side assets

## Deny (paste into the brief and the design system, with the clusters below)

Inter, Roboto, Arial, system sans, Geist, Space Grotesk, Instrument Serif, IBM Plex Mono with Archivo; italic, colored, or hand-underlined single words in headings; purple or indigo anywhere; gradients, gradient text, glows, blobs, glass, grid backgrounds, colored side rails; one radius on everything; a soft shadow under every element; cards inside cards; three-card rows; bento; eyebrows, kickers, overlines; ALL-CAPS labels; arrows on links or on hovered cards; 01/02/03 markers on non-sequences; emoji or sparkle icons; status pills or pulsing dots without a state model; repeated metric boxes; invented or uncheckable stats, claims, or copy; greeting headlines ("Welcome back"; the title names the page or the period); hype words (supercharge, seamless, unlock, magic, revolutionize, game-changing, AI-powered); fade-up on every section; hover effects on non-interactive elements; transition: all; dark mode with no light theme; neon accents; rainbow chart palettes; page-load animation.

## AI-look clusters

Generated design lands in one of five looks, each a default that needs a reason from the subject. The collision test checks plans against them; critics name a screen's cluster.

1. A warm cream ground (near #F4F1EA), a high-contrast serif display, and a terracotta or clay accent (near #D97757, Claude's own).
2. A near-black ground with one bright acid-green or vermilion accent.
3. Broadsheet: hairline rules, zero radius, dense newspaper columns.
4. The SaaS-card kit: identical rounded cards, one radius and one soft gray shadow on all, gradient washes as decoration.
5. Template chrome whatever the subject: a tracked ALL-CAPS eyebrow on every heading, middle-dot meta ("A · B · C"), labels built as a capitalized word, a spaced dash and a fragment, a tinted near-black for black, mono small data labels, arrows after link and button text.

A user's pick stays, in a cluster or against a deny line; the test is whether someone chose it.

## Data surfaces

- Sign colors: green and red mean good and bad only, each paired with a sign, shape or word; never lifecycle, errors or emphasis, and never blue and green on one chart. Every good-or-bad number wears its color, by good or bad rather than up or down; a count stays ink.
- A chart labels at most three numbers, number first (percentages carry %); the rest is hover. No sentence inside a chart and no how-to-read caption: one info marker per section, on the title.
- A chart's hero number is its section heading (sign color, top-left, one subcopy line), with no title row.
- Two or more marks get a legend, not direct labels. Labels in one chart share one size and treatment, each starting with a capital.
- Draw a distribution once. A range is a visual, never a clause of numbers.
- A KPI is type (a label, a number, its change in words), no icon tile or sparkline. A zero change is gray ("+0"); from a zero prior write "+4 (new)", never "+100%"; nothing to compare is a gray dash.
- Every axis names what it counts, in the heading's word, and a caption shares its marks' x range.
- No internal vocabulary (commands, field names, engine terms): copy is for the user, never the builder. A fix that's a command becomes an action; a check that can't run says why in the user's words.
- Thin data keeps the chart forms, drawn as outlines with what's missing in words. Stale is said in words (an as-of banner with a refresh action), since faded numbers read as disabled.
- Cut a section that repeats the one above, and a column empty for most rows. No narrow column at the top of a wide page.

## Copy and controls

- Design the best form or flow, not the one the current backend makes easy: states and copy never borrow a service's wording or limits.
- A helper under a heading is one line or nothing. A placeholder is a real example in the product's voice, never "Try:" or "e.g.", except a lone capture field with no heading or resting button (an email signup), which may name its action over a visually hidden label.
- No copy that explains what the element already shows, and a number is said once (sub-copy doesn't repeat the chart, no word repeats the color). Decorative elements carry no exact copy from the data.
- Text the user wrote carries no date.
- A primary action names the act ("Save report"); naming and confirming happen in the dialog it opens, which holds fields and one meta line at most, no helper sentences.
- An empty state names the cause and offers one plain action, never a conditional one.
- A warning sits directly under the thing it's about.
- Callouts follow one pattern set before the second exists: under the title block, a filled strip with an icon and one sentence, the kind setting the treatment. Amber only on warnings, never two stacked.
- Icons denote the thing in the user's frame, not the app's.
- A long user string truncates with an ellipsis and keeps its action visible.
- One primary action on a front door; the secondary is a ghost button or an icon beside it.
- A destructive action never runs from an emailed link alone: it lands on the confirm and asks for the press again, since mail scanners open links.
- While a confirm waits on a step that removes nothing (a sign-in, a send), its safe exit stays live; only the destructive action's busy state locks it. The safe choice shows its focus ring on a mouse open only when the other action destroys, to show what Enter presses; elsewhere a text button's ring is keyboard-only.
- A small control cluster (a picker, a set of toggles) sits tight, about 8 apart, with each hit box extended invisibly to its target size. Spacing set by the hit boxes reads as scattered.
- A polish fix keeps the trait the user picked the element for. Name that trait before fixing (a counter's rolling digits, a card's chunky title) and keep it while removing the clunk.
- Sibling icons in one control share one treatment (the same color, weight and size), and only selection differs.

## Cards and lists

- Sibling popovers or cards opened from the same kind of trigger share one width, sized to the widest. Content-sized siblings read as inconsistent.
- A set of covers in one grid (product scenes) shares one rect, mat and seat (ring and shadow) at every width. At 768 and 390 the covers keep true size and the mat shrinks, so no type scales below its floor. Inside its cover each product keeps its own chrome and radius (a browser's toolbar, a terminal's bare bar, a board's square corners); matching them is our styling.
- A list grouped by a stamp (a day, a month) gives every row its own stamp, or it reads as broken. A group break uses space or a rule, not both.
- One control language per product: a filled full-radius pill means selected or a tag; everything else is borderless text. No outlined chips, no boxed segmented control, and the nav's active tab never shares a shape with the filters.
- Non-text marks use full-strength tokens only, since the 40% tints sit under 3:1. A legend never draws a gradient for a stepped encoding, and hides when a column header names the number.
- A line that says "nothing" on every card is absence: remove it.
- A state never changes an item's height; it changes the item's copy and explains itself in the detail view.
- Hover belongs to the whole card, a click opens the detail view, and the cue is a small chevron after the label, with no per-mark tooltips.
- In dark, a hover or tile steps its fill, not just its shadow or ring, since a shadow on near-black reads as rest: a tile on a card takes the step above the card, and a raised card's hover lifts its own fill.
- Prose holds about 60 to 75 characters a line at every width; when a rail folds and the column widens, the hairlines take the width, not the text.

## Side assets

- A share card (the OG image a link unfurls into) is seen at 300 to 500 wide inside the platform's frame, and its critics score a proof sheet at those sizes (`checks.md`): no type under 11px at 300 wide, no domain or URL line (the platform prints one; a mono domain under the headline is template chrome), and no drawn frame, since the platform's hairline already edges it.
