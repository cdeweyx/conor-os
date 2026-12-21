# Lo-fi constraints

Paste the block into every generation prompt. The deny list only moves the median; what makes a wireframe look designed is the subject (the product's real objects, numbers, and ledgers), so add product-specific positives after it.

## The block

```
LO-FI WIREFRAME CONSTRAINTS
Deny: any gradient; any shadow; art or illustration; emoji; eyebrow or overline labels; ALL-CAPS labels;
  lorem ipsum; "Image" boxes; invented numbers; hero sections; three-card rows; bento grids; KPI tile rows
  without a comparison; sidebar plus topbar shell unless the surfaces require it; fake browser chrome;
  status pills; hover or entrance animation.
Require (a product with a design system, the default): its faces and tokens from DESIGN.md; color only for
  what it already means there (data series, signs, the primary action); weight and size for all other emphasis.
Require (no system yet): the shared wireframe.css, black on white, grays from the stylesheet only, one face,
  no icons, border-radius 2px at most.
Require: real content from the product doc (real object names, records, sample sizes, prices).
Require: tables as the primary surface; numbers right-aligned, tabular-nums; headers match column alignment.
Require: every number sits next to its comparison (baseline, break-even, prior period).
Require: section height follows content; vary density.
Require: states rendered on the same page: empty, thin data, and any error the journey named.
Require: one sentence at the top of each option stating the decision the screen supports.
Require: one primary table and one highlighted thing per option.
```

## Grays and sizes (from wireframe.css, for a product with no system yet)

- Ink #111, secondary #555, tertiary #767676 (the 4.5:1 floor on white), hairline #d0d0d0, marks #949494.
- Spacing 4, 8, 12, 16, 24, 32, 48. Type 12, 13, 14, 16, 20, 24, 32.
- Rows 40px for lists and tables, 32px for dense stat rows. Sidebar basis 280px. Measure 65ch.
- Contrast: gray text at least 4.5:1, chart marks at least 3:1.

## Scanner

Run over every generated file before anyone looks. A hit is a constraint violation, not a style choice.

```bash
grep -n -i -E "font-family|@import|fonts.googleapis|gradient|box-shadow|text-shadow|backdrop-filter|border-radius: *([3-9]|[1-9][0-9])px|<svg|<i class|lorem|ipsum|transition|animation|:hover" "$@"
perl -ne 'print "$ARGV:$.: emoji\n" if /[\x{1F300}-\x{1FAFF}\x{2600}-\x{27BF}]/' "$@"
```

On a system's round, a `font-family` naming the system's faces and a radius from its tokens pass. With no system, `font-family` is allowed once, in wireframe.css (on a Paper round, inline on every text node: SKILL, Output). An `<svg>` hit is allowed when it's a chart or a data mark, or an icon from the system's set. Anything else is a hit.
