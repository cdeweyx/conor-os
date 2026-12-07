# Rounds

How a round is handed off and shown: the planner's packet, the designer brief, the review page, long pages, and the cross-surface pass. Read at the direction round, the polish loop, the ready review and the cross-surface pass. The cases behind these rules are in `learnings.md`.

Contents: Medium before layout · The planner's packet · The designer brief · The review page · Long pages · The phone round · The cross-surface pass

## Medium before layout

When a new element's medium isn't settled (a popover, a modal, an inline callout, a banner, a sheet, a toast), that's the first question: a research lane on how the best products deliver that moment and the evidence on each medium, then broad explorations of the media, before any round draws the element's layout. Other feedback on the same surfaces runs in parallel rather than waiting.

## The planner's packet

The planner starts in a fresh context, and left to explore it spends most of a run re-reading the project. So the lead writes everything it needs into one file, `mockups/hifi/packet-<surface>.md`, and hands over the path. The planner reads the packet and the files it names; the only searching it does is live inspiration.

```
Ask: direction round (first | a new direction the user asked for | next section pair), <surface>, <weight>
Brief: <path>  DESIGN.md: <path>  Preferences: <path>  Constraints: <path>
Scratch: <the project's scratch folder for probes and stills; never the workspace's .context>
References: <path to references-<surface>.md>
The user's notes, verbatim: <the ideas-ask answer, the pick, each comment with the artboard it pins>
Critics so far: <per round, the medians and the findings, each marked applied, asked, or dropped>
Settled, don't reopen: <the user's calls and the lead's rulings, one line each>
Current exports: <one path per artboard and state>
Return: a diagnosis, the direction, the takes (two or more; one on Quick), the settled list, a finish checklist of at most ten lines a critic can score from stills, any token DESIGN.md lacks
```

Resume, don't respawn. For each later direction round on the surface, the lead sends the same planner only what changed since its last plan (the new notes, the new exports, the critics since). After the ideas review, send the user's picks, feedback and any ideas added in chat back to the same planner. It turns the approved set into the designers' drawing brief before the lead hands it over. A replacement planner gets the full packet.

A reworked loop or video (a new capture of a product, a new story) goes to the user rough, one clip per product, before any polish pass spends on it; the user okays what it shows, then the loop polishes the pick. The gate holds even when one message asks for a new direction and polish rounds together. A loop whose direction changed substantially gets its own critic rounds (three), not a share of one round for the set.

A direction round on existing art (how it meets the page, its treatment) draws each take rough: the generator in a scratch copy, or a scripted repaint of its stills, enough to judge the direction and no more; the craft passes wait for the pick.

Frame two or more takes that differ on the surface's biggest open question, such as layout, density, or what the page leads with. Keep a settled layout and vary the treatment. Give each take a concrete aesthetic sentence and the assumption it tests. Crux surfaces get one or two wildcards when the user asks for range. If a round was too incremental, bring four or five bold swings from outside references beside the safe set. When the user picks the safe take and names sections that need work, the next round isn't new whole pages: each named section gets its own strip of three or four variants on duplicates of the base, one axis each, and the losing takes' parts come back only as variants inside a section.

On Full, review the planner's ideas and recommendation with the user in chat before starting the canvas. The lead rules on the reviewed plan before designers draw, in a rulings file they read first: a plan call that contradicts the user's brief or the issue's done criteria is overruled, and a value the plan says the data lacks is cut from real data by the lead, never left for a designer to fill. Before the rulings file goes to the planner, the lead checks each claim it makes about Final (an artboard "exists", a button's label, a token's value) against the canvas and the tokens, since rulings written from memory get them wrong. The packet's own claims about Final get the same check before the planner gets it, or its first pass goes to correcting them. The lead's own rulings get checked against `preferences.md` the same way, since a ruling that breaks a standing pick costs the user a round to catch.

A placement the user described ("right after the last word") goes into DESIGN.md as the user said it. A plan that adds an edge case changing that placement ("alone under a list") is asked, not ruled, because the critics enforce the doc and a later round reverses it.

## The designer brief

Each designer gets the brief, DESIGN.md, its take from the planner's plan, and these rules:

- One take per artboard, on the surface's explorations page, by `paper-loop.md`'s etiquette.
- Keep every mark the app's own: never extend a series past its data, smooth it, or invent a continuation to fill a frame. The lead reads each generator diff for a new seed or constant.
- A state still must differ from rest: self-review compares every state still (hover, pressed, error) against the rest still and fails one that's identical.
- A generated mark (a pixel glyph, a small piece of the art) ships with its dark-theme render and its contrast on the dark page from its first draw, so a mark that vanishes in dark is a take's weak spot on the review page, not a surprise after the pick.
- Read every export before reporting, and walk the steer-yourself list in `brief-and-review.md`.
- The second theme and 768 are duplicates, not redraws (recolor each node by its token, read from the dark twin, never by hex: tokens that share a dark value split in light, and four tokens sharing one dark hex once all mapped to white, so a tint vanished): duplicate each finished artboard and recolor it to the other theme's values (find_nodes by each value), or refold the 1440 for 768; a fresh draw of the same screen costs several times the tokens and drifts. Moving a pick to Final copies across files with get_jsx and write_html (duplicate_nodes stays inside one file), then a pixel compare of each pair; a board that only adds an overlay to one Final already draws is duplicated inside Final instead (`paper-loop.md`, Lock a surface). The cheap path: the Paper MCP server is plain HTTP on 127.0.0.1 (port 29979 and path /mcp as of November 2026), so a worker's script pulls the source board's JSX, converts it to HTML and rebuilds it on the target one group per call, with nothing passing through the worker's context. Inner layer names may arrive as Frames; nothing renders differently.

A polish pass on generated art removes cells; it never adds a pattern. Gaps that break a band follow the scene above (open under bare land and sky, closed under a reflected mass) and never a rhythm, since even gaps read as bricks.

Before designers draw, a worker computes every chart's data with the app's own code into one data.json beside the round's briefs (building the history in the lead's own workspace when none exists), so both takes draw the same numbers and the build reads the same numbers. The data worker writes data.json in stages as each key lands, so designers can start early. A page's numbers come from one recorded world: two blocks that list the same records come from the same recording, or a skeptical critic finds an entry in one and missing from the other. When no real record holds the state a board needs (a lapsed account with both a pre-lapse record and activity since), the worker seeds a throwaway store with the app's own dev commands, under the loop's scratch, so the app's own code computes every number. The read-me and the lock comment say the scenario was seeded.

## The review page

The direction round and the ready review each go to the user on a page made for the review:

- One row per take, a label artboard at its left, the same state in the same column across rows, a caption over each column naming the moment it draws (who's looking, what they just did, what the board shows them), and a read-me artboard naming the calls; a column titled only by its surface doesn't say what its boards are doing.
- A row that carries no call (shared states drawn once, context for the takes) says "nothing to decide" on its label and in the ask, or the user reads it as an ask.
- Each row starts about 200 below the tallest artboard of the row above, set by the lead once the row lands, never at a far fixed offset given to designers up front; a row parked 6,000 below went unseen. Before the link goes out, a script checks that no two boards overlap, from each board's measured height (`get_node_info`), since fit-content boards outgrow any offset.
- At the ready review after a polish loop, the lead has already made the detail calls (a mark's ink, an overflow rule, a phone fold) and shows the result as numbered changes; a decision strip is only for a real fork the lead can't rank.
- A go from the user while calls are still open, with the lead's leans already stated ("ship it", "go", "finalize"), takes the leans as the picks: the issue stays In Design, not waiting on the user, and the run goes straight through to Lock, flagging anything unconfirmed (a stand-in source) in the lock message.
- The chat message opens with the lead's pick in one line ("I'd pick B"), then the calls. At a ready review, the next line says what ran unseen: the polish rounds, why the loop stopped (the bar, a plateau, or the weight's cap) with each round's median, and what one more round or a skipped step (Quick's comparison pass) would buy, since silent polish otherwise reads as none. Options use the same names as the labels on the canvas, never a second scheme invented for the ask.
- Name every artboard by page and artboard name beside its link, so a list of options in chat is never a set of mockups the user can't find.

A joint polish over parts picked in separate rounds (a header and the art under it) starts only once the user has picked every part, each blind-compared against what's on Final. The parts meet for the first time in its first rev, so the user may hand that rev's framing to the planner (Model: planner role, at max effort when they ask for extra thought); the lead runs every rev after it. Its ready review covers every view the set lives in, all shot before the user sees it: both themes, 1440, 768 and 390, every surface the set appears on, and each state it has (hover, focus, touch, reduced motion for anything that moves; motion-design's `references/review-loop.md`).

## Long pages

A long page (a landing page, a long settings page) runs section by section. The planner proposes the section order first and the user okays it as text, with nothing drawn. Then each pass covers two adjacent sections through the whole loop (takes at 1440 and 390, the pick, the polish loop, 768 and the second theme, the ready review, Final), so a section that lands goes to Final while the next is drawn, and one weak section can't hold the page in rounds.

A document page whose sections share one frame (a method or legal page, where the layout question is the whole page's column, not each section's) runs as one page instead: round one draws two whole-page layouts, and the section order rides in the same ask as text, so one reply settles both.

A shared element is drawn once, in the first loop that needs it: when a surface embeds an element another surface or issue owns (a plan picker, a dialog shell), the first loop draws it as that owner's first artboards, and the owner's loop starts from them.

## The phone round

A touch round whose overlay holds an input (a search, a number) draws a keyboard-up frame per take, a flat band about 336 tall: the keyboard decides between anchored and a sheet, and a take that hides its Done or its main control behind it fails there, not at rest.

A 390 that isn't a straight fold of the picked desktop (a hero, a front door, art) gets its own small phone round with the user out of it, since the direction is already theirs. It isn't a direction round: it explores inside the pick, so its critics run.

- The planner frames 2 or 3 phone takes inside the locked direction, differing on how type and art share the tall frame and what the frame leads with. Art is rearranged from its own stamps and palette, never cropped (a raster picture has no pieces, so it gets its own crop).
- Designers draw them, three blind critics rank them, and the lead picks (Model: worker role for drawing, critic role for review).
- Then up to two designer rounds, each a fix pass plus a bar test (`critics.md`). If it's still short of the desktop's level, one more round drawn by a designer on the planner role's model, then a bar test (the one place a designer runs on Fable, since the user set this sequence; it overrides global CLAUDE.md's planner-and-researcher rule for this round only). This last round runs even when the worker rounds stopped because the gap stopped closing. Passing the bar ends the round early. Either way the lead rules and the result goes to the ready review.

## The cross-surface pass

The pass after the last surface (SKILL, After the last surface) audits every board Final draws, at every width, theme and state, against every check in `checks.md` and the taste bar. The logged items are one input, never the scope.

- **Process first.** A pass this size (or an art pass across pages) designs its own process before it audits anything. Researcher lanes study how to run it (Model: researcher role), the planner drafts it (Model: planner role), and a process-review panel scores the draft until it holds. Then the user's gate, and only then the audit. The panel is three critics with fixed lenses (Model: critic role): coverage (what nothing checks), operator (can a fresh lead run it from the files alone) and skeptic (where it breaks, overspends or reverses a pick). Each round gets the settled list of earlier rulings. Expect four rounds: structure, then budgets and funnels, then one-line blockers, then confirmation.
- **Setup.** First the spec check on Final's branch (`final-and-handoff.md`, The Final page). Scripts measure every node first (values, states by width and theme, radii, hit boxes, alignment), so lanes judge only what a script can't. A snapshot of every board, proven restorable (`paper-loop.md`), comes before the first write.
- **Narrow audit lanes, separate fixers.** Audit lanes run on the researcher role, fixes on the worker role, so the finder isn't the fixer's model (Model: researcher role for audit lanes, worker role for fixes). One lens per lane, each from a scripted packet: its boards' stills, a node index, their instrument rows, the settled list, and the spec sections its lens needs. No web research. A lane writes findings to a file and replies in counts. Budgets, the pilot and the per-lane log follow authoring-skills' `references/model-routing.md` (Fan-out budgets).
- **Size the audit to its yield.** Every board still gets every check, but the instruments (which measure every node) and the component-sheet lanes (every instance of a component side by side) carry most of that coverage, so they run first and find most of what reaches the canvas. Board lanes follow only where the sheets leave a hole, and a second witness on dark, fold, state or art pixels only where the first pass found something there. One pass's 31 lanes (about 4.5M) found no S1 and 17 S2 fixes that reached the canvas, almost all from sheets and instruments; board lanes averaged about 160k for one S3 each, and five finishing lanes cost 0.8M for one S2. Split a sheet lane by boards, never by components drawn on the same boards: three such splits filed the same four rows at three times the cost. The packet script flags two lanes with overlapping board sets. The Gate 0 table opens with the pass's total expected spend, not per-phase figures.
- **Paths come from the packet script.** It builds every path in a packet and a brief from the repo root, so none is typed by hand or tied to one worktree. A brief the script doesn't build (a fix batch, a verifier) copies its paths from the README beside the pass's gate scripts, never from memory. Hand-built paths pointed a lane at the wrong art folder, and findings paths baked to the first worktree had to be rewritten in 68 briefs after a handoff.
- **The findings format.** One row per root cause with its instance count. No cited rule (a DESIGN.md line, a canonical board) means a taste proposal, not a defect. A `verdict` column takes `not_defect` for an instrument flag a lane checked and found right, which becomes an allow-list candidate. A hit on the settled list says whether the fix `fixes` or `reverses` the entry, and only a reversal drops the row, unless the fix is a carried pick (Ruling, below). A tag says where the fix lands: canvas, build, renderer, or doc (DESIGN.md only).
- **Ruling.** A settled entry that says the user agreed and names the issue it lands in is a carried pick: its fix lands like any ruled defect, with no row asking for a ruling. It's the newer user call, so it wins over older entries it reverses, and those are marked superseded in the settled list (`settled.md`). Its only path back to the user is losing the blind pass below.
- **A risky fix batch gets a verifier.** Risky means it has to land alike on many boards or on a light and dark twin, which covers most batches in this pass. After the scripted gate (the check rerun, the board diff), a fresh agent that didn't make the fix reads the rows, the gate's output and region stills, never the fixer's report (Model: researcher role). Keep it in a lean run: One pass's four verifiers each found real misses the gates passed (a dark twin left behind, a pill clipped at 1440, a missed label row). Its brief names both ends of every gap it measures, as the scripts' node boxes give them (the last line box, not a mark's own box), since a verifier measuring from another edge files a miss that isn't one.
- **Before against after, per row, blind.** Before the user's review, three critics vote on each changed row's before and after crops (`critics.md`, Comparison pass, for the blind setup), with no settled list. Keep it in a lean run, since a written rule doesn't prove the fix looks better: two rule-backed fixes lost 6 of 6 and 5 of 6 (about 125k for 13 pairs). A lead's fix that loses is re-ruled; a carried pick that loses becomes a numbered row for the user, with the vote.
- **Art rounds only where gold wins.** A calibration pass ranks each art piece against gold first. A piece that loses gets one round; a piece that beats gold, or that no finding names, gets none, even if the plan listed it.
- **A picked piece lands as the stills its round checked.** Placement points each fill at the per-layout still the round's checks ran on (the page's rules applied), never the raw render, and the placement brief names each node's file. One shared raw still put art inside a page's statement on four dark boards.
- **The pass's Lock re-exports by copy.** When no board changed after the last gate refresh, its 2x exports are current, so Lock copies them over the committed exports by board id (matched once by size and pixels), and no worker re-exports. A single surface's lock still exports as `paper-loop.md` says.
- **The tail goes to the tracker as one issue** linking the ledger, not one issue per row.
