# Review loop for motion

Paper has no playback, so motion is reviewed in a prototype, not on the canvas. Paper holds the states sheets and three key frames per signature moment; the critics review frame strips from it before the user tests it; the clip is the user's, and proves the code matches the spec.

## 1. States sheet and key frames on the canvas

On the surface's explorations page: a states sheet for every interactive element (rest, hover, focus, pressed, selected, disabled, busy), and for each signature moment's lead direction three key frames (start, peak, settled) duplicated from the approved artboard. Timing pairs and competing directions are toggles in the prototype, never artboards. Under each key frame, a 12px label with the milliseconds and the easing token, and the artboard name says which motion ("Home · reveal · t=120ms"). Onion-skin variant when a start and end state need comparing: both states in one frame, the previous at 30% in gray, the next in the accent.

Parallel writers get separate pages: two workers writing to one page at once got overlapping node IDs, and one wrote rows into the other's board. When they must share a page, each reads its target's artboard (`get_node_info`) before every write.

Post the row, get a yes. That yes is what the spec table refers to.

## 2. HTML prototype

One file per motion, `mockups/motion/<motion>/index.html`, with the real assets (the exported SVG layer, the real copy, the tokens as CSS variables) and the spec table implemented per `recipes.md`. No framework. A hero's prototype sits on its real page, with the content below it, so the offscreen pause and touch scroll can be driven; a 900px page left both unchecked (inferred). Open it in the browser; iterate by editing the spec, then the file, never the other way around. A control whose feel is the question gets one round of DialKit knobs (MIT, vanilla adapter) with min and max set to the rulebook range; copy the values into the spec table before touching the file, and strip the panel after.

## 3. Record and tile

```bash
# record 12s at 1440x900 with Playwright (Python or Node), then tile with ffmpeg
npx playwright screenshot --viewport-size=1440,900 "file://$PWD/mockups/motion/<motion>/index.html?t=120" /tmp/still.png
# for a clip, use a small Playwright script with recordVideo, then:
# tile ?t= stills sampled dense through each transition and sparse through holds (see below), not an even fps strip
```

Capture stills from `render(t)` (`?t=ms`) rather than a recording where you can: exact, repeatable, and no dropped frames. Each still gets a fresh browser session: state the motion keeps ("played once this session" in sessionStorage) otherwise poisons every capture after the first, and in one run two critics judged a draw that the frames never showed. Before any critic sees a sheet, look at it and confirm the motion is visible across the frames. Stamp every sheet and still with the hash of the source file it was shot from, and regenerate the index after every edit; a sheet whose stamp doesn't match the file never reaches a critic, since a code critic once judged sheets shot before the last edit (inferred). The capture writes an `index.txt` of absolute paths into every stills folder, and every critic prompt points at it: the `critic` role has Read only and can't list a folder, and a critic left to guess filenames marks half its checklist unverified. `scripts/contact_sheet.sh` wraps the ffmpeg step; with no ffmpeg, tile stills with Pillow. Sample dense through each transition (several frames inside every handoff) and sparse through the holds, and keep the first and last frames (a clip's title and end cards): an even strip hides a broken handoff between two frames (from LangChain design-agent). A cut gets the frame just before it beside the frame after, or critics read "nothing happened": a close cut sheeted only after the cut came back as a missing motion. One look at the sheet covers the timeline; the clip goes to the user and stays out of critic indexes, since critics can't play video and two taste critics hedged on it every round. Give them dense strips through each transition instead (inferred). To freeze a specific instant without recording, set a negative `animation-delay` on the elements and screenshot. If the Playwright clip drops frames, render with HyperFrames (`npx hyperframes render`, Apache-2.0, seeks every frame) rather than re-recording; it needs a seekable timeline, so it's a fallback, not the pipeline.

A lab's check scripts derive their root from their own path, use the repo's own Playwright, and take the repo's machine-wide check lock where it has one; a harness copied from another workspace pointed at that workspace's files. Timer-driven stills shoot on Playwright's paused fake clock: on real time, 43 of 160 stills caught a swap mid-screenshot at the ms before a step. WAAPI motion isn't on that clock, so a still that mixes the two shoots on real time, keyed to the WAAPI element's own start (inferred).

A check that couldn't run and has no fallback above (no Playwright, a page that wouldn't load, a crashed Lighthouse run) is a failure to report, never a pass. (from LangChain design-agent)

## 4. Critic loop (before the user sees it)

By the first recording the agent has stopped seeing the motion, so three critics in fresh contexts see it first. They get frames, never the conversation.

The user's pick is the anchor. The loop refines it; it never replaces it. Critics grading against the restraint rulebook alone pull every round toward less, and in one run that turned the user's pick into something they didn't want in three rounds ("I like A back on every point... how did we end up here?"). So every scoring critic (code and taste) gets the moment's brief (for a signature moment, what it must make the viewer feel, e.g. rich, interactive, wow) and scores fit to the brief next to the rulebook (write that feel line into each rubric, since the `critic` role ignores anything outside its rubric), and any finding that would change the pick's character (cut a motion, reorder, change the pacing by a third or more) comes back to the user as a before and after beside the pick, one at a time, never folded into a new version.

Every critic prompt also lists the user's standing calls ("don't raise these again"). Without the list, critics re-raise settled decisions each round; with it, round 2 reopened none of them.

The code critic runs as a `worker` agent (Model: worker role): the `critic` role never gets code. Ask it to verify behavior in a browser (keyboard paths, loops after focus, interruption), not just read; in one run it caught three regressions that round 1's own fixes had introduced. Sheets can't show a fix that never ran (on one hero two edits landed inside `//` comments), which is what the scripted check between rounds is for.

Inputs per round: the contact sheets (dense through each transition, sparse through holds), four to six stills at named timestamps (t=0, first mark, mid, landing beat, settled, plus a repeat-run still for a signature moment), and the spec table. Only the first critic gets the code.

1. **review-animations** on the code and the spec table: rulebook compliance and craft. It defaults to flagging, so a pass means something.
2. **Taste critic**: the contact sheet and stills, scored against `scorecard.md`. Prefer removing over adding; any addition counts as a cost.
3. **First-time viewer**: the stills and contact sheet with one line of product context and the standing calls, nothing else. Asked: what just happened, what did it tell you, where did your eye go in each still, what felt slow, what felt fake. It never sees the scorecard.

Each returns a 0 to 10 score in its lane, the code and taste lanes also a 0 to 10 score for fit to the brief (the first-time viewer gets no brief, since a cold read is its point), and the three findings that would move it most, each marked structural (a phase reordered, added, or cut; a duration changed by a third or more) or local. No praise, no rewrite. The round's score is the median of every lane. A site-wide pass splits the taste lane by page group (three taste critics), so a round has five lanes.

Rounds: up to three. Stop at a 9, round 1 included, or when a round gains under a point, since a round with nothing to fix costs a full panel and moves nothing; a fourth round is taste drift. Expect round two to re-flag the user's calls from the approved key frames; that's the stop signal, not a reason to reopen them, and it ends the loop even when the score would allow a third round. One exception runs the third round anyway (except on Quick, where SKILL.md's Quick paragraph swaps it for the builder's verify): a round whose fixes were structural earns one more to verify them, and that wins over both stops above (inferred).

The first-time viewer's confusion is real even against a settled call, so it may raise the same call every round with the list in front of it (a number it can't read, a rest it would change). The second time, the lead stops scoring it as a finding: it builds the ask as an option (`?opt=`) or names it as a gap for the user at the review, and that piece's median comes from the other lanes, so one settled call can't hold the score flat round after round. When the ask is cheap, build the toggle at its first raise, so the next round compares both: on a pixel egg the viewer chose its two-beat option over the default once both were on the sheet, and the lead ruled for it, since the frame's "shifts one cell" set no beat count and an egg nobody sees has no job. An ask that would change a pick's character still goes to the user as above (inferred). Nor is it the stop signal above, which reads the other two lanes (inferred).

Between rounds:
- Hold the fixes until every lane of a round are in, so every lane scores the same build; applying each taste report as it landed left one round with no viewer or code lane (inferred).
- After applying fixes, run a quick scripted check of every behavior you touched (Playwright: keyboard open and close, a run interrupted mid-replay, a loop after focus) before the next round. Fixes break things.
- Start by re-reading the whole spec and the last round's log and asking of each row whether you'd make that call again. Old work gets revisited, not just nudged.
- Every fix goes into the spec table first, then the file, then a fresh recording.
- Structural findings are allowed. Apply them and keep the before clip, so the user sees both with the reason. A finding that contradicts something the user approved in the key frames becomes a variant beside it, not a replacement.
- After a round that added anything, one line of subtract check.
- Before trusting a builder's scripted "0 ghost frames" or "0 blank", open the sheet at the riskiest instant yourself (the frame mid-handoff, usually around 100ms). A check that measures layout rects misses what moved: one reported 0 while its sheet showed rows printed over rows, because the leavers had lifted 4px into the new slots.

Log every round to `mockups/motion/critique-<motion>.md`: every lane's score, the median, findings applied, structural changes with before and after clips, and findings that lost to a user call with the call they lost to.

**Ranking pass for directions.** For rough directions (a signature moment's, or any round of competing motions), run the same three critics once on each direction's frames, blind to the plan's pick. They rank rather than score, with one line on why and the one change that would most improve each. The code lane runs each direction in a browser before it ranks. Before the user sees them, the lead applies what the lanes agree on and the local craft fixes, draws a split (two critics pulling opposite ways) both ways for the user, and defers a fix every piece shares (a harness bug) to the polish. The user picks from the running artifact (SKILL.md, Directions), the ranking and the lead's lean on each.

A round the user wants to be the last gets the most framing: the planner at max effort with the whole arc (every earlier round, its picks and what lost, Model: planner role), rough clips, the lead's steer, the blind ranking, then that fix pass. Conor once took every lean in one reply ("agree with your takes").

## 5. The user tests it

A finished piece or set goes to the user with every view it lives in already shot: light and dark, 1440, 768 and 390, every surface it appears on, and hover, focus, touch and reduced motion. The lead's plan for the critic loop lists those views up front, so the last round's capture covers them all and the user never has to ask for one.

Post the clip, the prototype link, the last round's median, and anything structural the critics changed (before and after). A lean that changes what a locked still shows (a fill, a rest state, an icon) first gets a search of DESIGN.md and `preferences.md` for a call already recorded on that element, quoted in its row: a final gate's lean made a popover solid against a recorded "likes the glassy feel; don't make it solid", and a one-reply yes took it without that context. The user tests in the browser; their calls win over any critic. Iterate on their notes through the spec, re-record, and re-run one critic round only if the change was structural.

Budget, checked before handing over: throttled Lighthouse, INP, layout shift, idle CPU with everything running. Done when the key frames, the spec, and the clip agree, the critics are past the stop, and the user has said yes.

## 6. Record the decision

The spec table into DESIGN.md as the motion spec at handoff. The clip linked from the surface's Solution Details. The key frames stay on the explorations page. The prototype ships in a PR with fake data.
