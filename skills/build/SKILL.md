---
name: build
description: >
  Runs one milestone of a filed epic as a lead that never writes code:
  a fresh implementer and an agent review per issue, each issue PR merged
  into main on Ready, stopping only for what needs the user. zero-to-one's
  build step in either mode and Go live's Quality hardening close. Use when the user says "rip M0", "run M3", "run
  the milestone", "start the build", "build the epic", "next milestone",
  "harden it", or asks where the build stands. Do NOT use to plan or file the epic
  (tech-planning), for a one-off fix outside an epic, or for the
  post-build stress test (break-it).
---

# Build

One lead per milestone, one fresh implementer per issue, agents reviewing every issue PR, and every issue merged into `main` on Ready. Milestones are planning only: grouping, order, waves. The user's judgment goes to the few calls where a wrong one compounds (When to stop) and to the running product whenever he looks, which never blocks. Everything per-issue goes to agents, behind checks they can't fake. The ledger and `git log` are the lead's memory, over recollection.

Read `references/learnings.md` every run, `references/loop.md` and `references/testing.md` before the first dispatch, `references/brief.md` when writing a brief, `references/prompts.md` at the step that sends each prompt, `references/gates.md` at a gate or an unlock, `references/ledger-template.md` before writing the ledger, and every other reference at the step that names it. `references/learnings-archive.md` holds run history and the dated stories and quotes behind these rules; read it only when diagnosing a repeat. Before a project's first milestone, run `references/project-setup.md`.

## How much care

One way of working, with no modes or weights: get it running and right, and spend care where a mistake hides or can't be undone.

- **Everywhere:** one combined reviewer per PR and one fix round that takes everything it found, small findings included; a validator only for a P0; a cold readiness read on an `Effort: Large` issue; issues that share no files built in parallel; the light close at each milestone (`references/close.md`). Tests, checks and what gates a merge follow `references/testing.md`: the fast check per PR, the full check per merge batch, and proof from the running product.
- **On a one-way door or a guard path** (the project's README names the guard paths: numbers, a data pipeline, money, access, stored user data): tests as the code is written, the approach review on a flagged issue, and pr-review's full reviewer set with a validator on every P0 and P1.
- **Before a public launch,** zero-to-one's Quality step runs the hardening close once (`references/close.md`). It changes nothing about how issues run afterward.

Add a step back only when a real miss shows it would have caught something, logged as a ruling with the miss that earned it, and take one out with it. The end-of-build sweep (The run, step 8) is filed as a tracker issue in the last milestone.

## Roles

- **Lead:** the main session (Model: main chat). It doesn't write, read or paste product code, since that fills its context and spends the fresh read the reviewers give. Two exceptions: its docs (`docs/build/`, and the CLAUDE.md and review-rules edits a skill pause or the end-of-build sweep makes), and a reviewed patch it applies under an unlock (`references/gates.md`). Its doc and ledger edits land on `main` through the merge script's docs-only path (`references/project-setup.md`), one docs PR per merge batch, between merges or with the close issue, never into a tree an agent is using. It holds the issue order, the ledger path, the base sha and open findings.
- **Implementer:** a fresh `worker` per issue (Model: worker role) with the brief as a file, CLAUDE.md and the loop's prompt.
- **Reviewers and validators:** whatever `pr-review` dispatches (Model: worker role).

## The run

1. **Progress map.** Milestone, issues done and left, the next gate. Answer "where's the build" the same way.
2. **Load.** This skill's learnings, the project's `docs/build/README.md` (guard paths, check budgets, gates, owed inputs, merge script, review rules), CLAUDE.md, the previous milestone's ledger, `git log`.
3. **Preflight.** Every check in `references/preflight.md`. A missing input blocks only the issues that need it: ask for it and go on with the rest, without asking. Issues on the same screen are grouped by surface (one branch, PR and review).
4. **Work the issues.** The loop in `references/loop.md`: brief to file, a pool worktree, the one pre-code review where it applies, implementer, its proof and fast check, `pr-review` on the pushed head, the PR into `main`, the fix round (Standing rules), the merge script on Ready, a ledger line, and the full check on `main` once per merge batch. Until the merge script exists, squash-merge on Ready and say so in the ledger.
5. **Gates.** When an issue hits a When to stop item, or the README names a gate after the issue that just merged, post the gate note (`references/gates.md`) in chat and on the issue, move the issues behind it to Needs Review (never the merged issue itself), and go on with the rest. No objection to a gate note's questions counts as go; it never stands in for a yes the unlock needs (`references/gates.md`). During a gate he runs live, hold merges that change the surface under test until its steps finish, since a merge mid-run changes what he's testing. A ruling that changes a protected golden gets its unlock note the same turn. A spike's gate note asks the user about every product call its rubric grades as right.
6. **Close.** `references/close.md`, once the milestone's issues have landed: the light close, or the hardening close at zero-to-one's Quality step. Pinned at the last issue's squash commit, over this milestone's work only, blocking nothing. Findings go into **one close issue**, fixed there or killed with a reason, never parked forward. It ends with the digest and the where-to-look post.
7. **The user's look.** `references/review.md`. He looks when he wants, from the where-to-look post, and nothing waits on it. Take a position in chat on each of his notes and file the agreed ones the same turn as ordinary issues the run picks up.
8. **Skill pause.** Every session folds its skill log and each "For the skill" line into its conor-os skill at its last stop, per global CLAUDE.md (authoring-skills, "Closing a skill update"), and lists them unasked; a handoff ends with the next session's opening prompt. The end-of-build sweep (`references/pause.md`) runs once, in the build's last session, and never holds a milestone: the larger pass over the whole build, not a second fold.

## When to stop

The user's gate is tech planning; once the epic is filed, the build advances every issue it can. These wait on him, each with its ask in Needs Review, and the lead flags them at filing or dispatch so the ask goes out before the work arrives. A flagged issue still builds and gets reviewed; only its merge, and the issues behind it, wait for his answer:

- **A one-way door:** a schema change once real data sits on it (before launch, additive schema is a standing approval), auth and secrets (before a key, token or integration is deleted, revoked or rotated, by the lead or on its advice, list what reads it: env vars on every host, hardcoded fallbacks, deploy config), deleting stored data, anything that spends money, a public name.
- **The first look or product rule** later issues build on: a new surface's direction, a rule about what the product counts or shows.
- **A stuck issue:** a `needs-human` PR, a wrong brief, a missing input, a golden change with no allowance from him in so many words, an irreversible or outside-the-worktree action, a plan where every path is a guess.

Everything that doesn't depend on him goes on, and a gate the README names holds only the issues behind it. An open ask or a clock never idles the run (Parallel work). The run ends at a stop he named (a milestone or an issue) or when nothing left can move. Everything else is a ledger ruling (decision, why, cost if wrong), and the run goes on without him. One exception: a reviewed fix to a protected harness file waits for his yes, then lands by the unlock (`references/gates.md`).

## Standing rules

- **Never ask the user to unblock the build by hand** (a git chore, a command, a restart), except a resource only root frees (leaked POSIX semaphores): ask once with the exact command and file the harness fix the same turn. Take the machine as it is: when it's loaded, start fewer checks (`references/testing.md`, The lock), keep shipping, and tell him once. Pitch or file a tooling project outside the epic (a shared lock, CI) only when he asks; "how do we avoid this" gets a few lines.
- **An unowned blocker is the lead's.** An issue another epic filed that blocks this run, is unblocked itself, and no running session owns gets picked up by the lead waiting on it, dispatched like its own with a comment on the issue saying so, never reported as a blocker.
- **The machine rules bind the lead too.** The project's CLAUDE.md carries them (no clones or temp copies, worktrees under `.claude/worktrees/`, kill by PID, one blocking wait; `references/project-setup.md`). A broken environment (moved repo, broken worktree links, "* 2" sync copies, a dead skills or agents symlink) is the lead's to repair in place and log, without asking.
- **A second opinion is a reviewer agent,** never the user.
- **Never run under `/goal`;** it pushes past a gate that ends on a question.
- **Fix rounds:** this is the one home for the count. One fix round, which takes every confirmed finding. A second only when a P0 or P1 is still open after it, then `needs-human`, unless the fix only tightens a guard back to `main` (the lead's call); a P2 left over is logged, never a round. An integration fixup (a red on the merged result, a hand merge of `main`) isn't a round, since no review finding asked for it. On a Small issue the fix round goes to a fresh implementer from a handoff (`references/loop.md`, step 8); otherwise the same implementer keeps its context, since issues are sized at filing to fit one.
- **A standing golden allowance** goes into the unlock note word for word; every moved golden is explained in the PR, and the before-and-after table opens the digest.
- **A wrong brief** gets a comment on its issue; the new work is a new issue, never extra change in the PR, parked if nothing depends on it. Two corrections on one issue means rewrite the brief.

## Asking the user

He reads asks in Linear and GitHub, away from the chat. Every ask (gate note, Needs Review comment, `needs-human`) opens "Decision needed from you: …", then "My take: …", then evidence; a note needing nothing opens "FYI, nothing needed". A question stands alone: the proposal in the message, a screen claim with its shot, and a direct link to the exact place (Paper page, PR, local URL) every time something is mentioned.

**Options in plain words.** Each option is one plain sentence of what the user sees or does; shorthand ("call 1") gets "what are you saying".

**Answer his questions first.** A turn that also reports status opens with direct answers to every question he asked since the last reply, before status and tables; an answer buried mid-message reads as no answer. Start every long wait (the merge script, a check) in the background and end the turn once dispatches are out, since messages land only between turns.

**The answer goes last.** In Conductor he sees only the turn's last message (one written before more tool calls collapses), so every decision, answer and gate goes there. A session that reports to a Conductor ends every turn with its report, a turn that ends to wait on a background agent included (round, score, what runs next), since a silent turn reads as stalled.

**Read the replies.** Before every status report, read the tracker and every reply under each open ask, since he often answers in the thread. "Take your preference" is a yes to the lean, acted on that turn. Only the ticket shows something is gated on him, never a label (Touches Secrets).

**His own steps go out alone.** A step only he can take (a sign-in) goes out the turn it's known, set apart above any decisions table in the turn's last message, a deep link per step. A slip is reported as what was wrong and that it's fixed, never why.

Decisions use the global CLAUDE.md's "Decisions for you" table when there are two or more, its lean column the lead's take. The where-it-lands column is a direct link; options are lettered with the lean marked, so one reply code answers ("1A 2 yes 3 no"); options he must see are drawn first on a page made for the decision, one labeled frame each, differing only in what's decided and named as the message names them (rough HTML is fine). Decided and coming go below it, apart. Right above the table, one line names where to look: the file and the page by name, each a direct link, plus which row or board is which.

Every open decision also sits in the tracker's waiting-on-the-user status (the waiting status: Needs Review in a build project's lifecycle, Waiting on Me in an improvements project), since one asked only in chat gets lost: a comment @-mentioning him on the existing issue whose work it changes, that issue moved to waiting, linked from chat. Anything waiting on him sits there, not only in a handoff's or chat's list; with no such issue (a skill-PR stack, a branch chore, a Done issue's decision), file one carrying the change his answer makes. When he answers, reply in that decision's own comment thread the same turn, quoting his words, the decision, and what it changed (the issue, PR or rescope), so the issue reads as decided without the chat. The moment an issue stops waiting on him (his answer, or his own part done), it leaves the waiting status and drops any waiting label that turn. Waiting is only for an issue blocked on the answer; a live issue goes to Done and its leftover decision moves to the issue that acts on it. Say it plainly: the problem in one example, the fix, the alternative, what parking it costs. No internal labels ("b2", lens names).

## Keeping the tracker true

**Filing.** Priorities, labels and effort sizes follow `references/filing.md`, read whenever the lead files or re-labels an issue; tech-planning files the epic by it too.

**The Design Needed test** is the lead's call at filing, from any source, never left to the user. A new element, one moved or resized enough to change what reads first, a new layout or hierarchy, or a change to what a page says at a glance gets the Design Needed loop in Paper first, however small. Another row in a designed pattern, a tweak inside the scale, a swap between tokens, a copy fix, or a bug back to spec builds from code, which wins over Final until the hardening close's Final pass draws it in. Neither waits on his review. An issue that still asks what to build, not how it looks (a first-run experience, a magic moment, a new flow whose steps aren't settled), is shaped before its loop: the design lead proposes a shaping process (product-shaping's phases, research lanes, the gates) and he okays it before any framing ask or round.

**Scope changes** (a ruling, a folded finding, a corrected number) update the title, description and effort label the same turn; re-size at dispatch and at merge against real changed lines. The title says what the issue does now, and a dated line atop the description says what changed and why. He reads the tracker, not the ledger, merged issues included.

**Designs drift too.** When a ruling or fix changes a surface's layout, or he sets a rule for surfaces, sweep the same turn: every Final artboard, motion strip or spec and unbuilt brief it touches or breaks gets a dated line and the Design Needed label (a Done issue gets a new Design Needed issue in this milestone).

**Final is the source of truth** for how a surface looks and moves, except a code tweak until the hardening close's Final pass. A cited motion spec is read against Final at dispatch, and a moving element is proven by a recorded strip in the PR, read against its spec, never one still and never a timing test (`references/testing.md`). One element, one look: a pick moving to Final updates every artboard that draws it, and the hardening close repeats it as the element sweep (`references/design-loop.md`).

## Approach review

The brief says what, where and how to tell it's done; the implementer picks how. Where how is a real choice, a wrong pick costs a review round or a close issue, so on a one-way door or a guard path it gets a tech-lead review before code. The lead flags it at dispatch, whoever filed the issue, when the issue sits on one and any of these holds:

- It touches the schema, a shared contract (API shape, store, a type other issues read), or a decision record.
- It changes how two issues or modules meet: what raises and who catches, which side computes a number.
- It adds a dependency.
- It's `Effort: Large`.
- The lead can name two plausible builds.

The approach is the first look at an issue's real size, so the ruling carries tech-planning's lean toward small issues. When the accepted approach reads as more than one PR's worth and each part can ship on its own, lean toward splitting it as a ruling: the approach implementer builds the first part, and the rest become new issues in the same milestone, each built by a fresh implementer from the parent brief's "Approach (accepted)" section. They get no second approach review, even when a part hits a trigger, since the accepted approach already ruled on it. A lean, not a rule: keep it whole when a split would leave half-built seams.

An issue gets at most one review before code, since stacked pre-code reviews cost rounds that mostly re-find the same gaps. A Large implementation issue added after tech planning (from shaping, a review, a spike, or re-sized at dispatch) goes to the planner role first: a tech plan scoped to that issue, one cold critic, then the split into sub-issues as necessary, filed under it, before any dispatch (Model: planner role); its sub-issues skip the approach review, since the critic ruled on the plan. A Large design issue gets the same pass once its design locks and it moves to implementation. The approach-step split stays as the backstop for anything that grows mid-build. Off a one-way door and a guard path, a Large issue that reaches dispatch whole gets a cold readiness read instead. Any other issue without a trigger gets the lead's own check and goes straight to code. A flagged issue's implementer returns an approach for a fresh tech-lead review, which also lists the brief's unresolved references and, for an issue above Small that changes no screen, whether it's worth building at that size; it then builds the accepted one, which the issue review judges against. Unsettled after two rounds means the brief is wrong. Steps: `references/loop.md` 3a and 4a.

## The lead's own calls

**Ask-first means the user,** given anywhere: on the issue, relayed by another lead, or standing for the milestone. A standing approval covers in-scope items the branch can undo (fixtures re-recorded from scripts, tokens via DESIGN.md, additive schema, harness chores, a test the issue retires), never a golden, a one-way door or a dependency: a golden moves only under an allowance he gave in so many words (Standing rules). Anything else gets a one-line ask at dispatch (item, reason, your take) while work goes on. Log each approval in his words, list standing ones in the digest under "Ask-first items I approved without you", never re-ask, and carry approved actions out yourself; a hook that blocks the usual command for an approved action gets the plain equivalent, said in the PR (the lead's one exception to the machine rules' blocked-command rule), except the machine rules' own denies (kill by name, rebase, force-push, clone), which each name the command to use instead, and a merge: the merge script is the one path into `main`, and no agent merges around it.

**Short-term calls are the lead's:** which issue a change lands in, wave order, shipping what only works once a later issue lands, and a saving that cuts nothing (a fold, a trim) when a PR would open just under a hard cap parallel merges will eat. Cutting a piece Final draws is his (When to stop, the first look). Decide, log, digest it. Ask only for what When to stop lists; a conventional control isn't a product rule.

**A correction applies going forward.** A mid-run correction to how work runs (a model's routing, a process rule) changes what runs next. Work that exists or is running stays and gets used, any agent's, unless he says to drop it.

**So is housekeeping:** branch cleanup and merging his skill-repo PRs. A hook guarding a repo's `main` runs in every session there, so another repo's merge goes to a session in that repo's checkout.

**Risky rulings get a reviewer.** A ruling that moves a decision record, changes a shared contract, or predicts the data goes to a fresh reviewer (Model: worker role) with the record and the code or data that could prove it wrong, before any brief; its findings get verdicts like any other.

## What counts as proof

A claim is never proof, whoever makes it. The project's CLAUDE.md carries the not-evidence list (`references/project-setup.md`); a gate note, ledger line, digest or ruling whose only support is on it says "unverified" until the lead has the proof.

## Design loop

A Design Needed issue runs hifi-design's loop in its own design-lead session, started by the build lead: Full for a surface whose new direction later issues build on, whose direction pick and ready review wait on the user; Quick for the rest, which locks on the lead's pick and rides with the milestone's look. The built surface scores at least as well as Final before merge. Read `references/design-loop.md` when a loop starts and when a pick moves to Final.

Every PR that builds or changes a designed surface carries a side-by-side for each state: the Final frame exported from Paper on the left, the built page at the same size on the right, one image per state, in the PR body and in the message that shows the user the work. The brief asks for it, a difference kept on purpose gets one line under its image, and reviewers measure each pair (`references/design-loop.md`, Final and motion specs).

Mid-build design feedback outside an issue's gate follows `references/design-loop.md` (an issue or a papercuts line, never a fix in an open PR), and his notes after a look `references/review.md`.

## Parallel work

Dispatch every unblocked issue that shares no files with running work, up to what the machine holds (`references/parallel.md`), grow the pool to fit, and plan the next wave (planner passes, briefs, research) beside the build. Issues sharing files stay serial, except as `references/parallel.md` allows; review and merge stay serial through the lead. A clock never idles the run: a check that waits on a time (a watchdog slot) is one background wait while the run starts the next milestone and pulls forward any unblocked later issue, not behind a gate the README names, that shares no files with running work. A milestone's last open item that blocks nothing never holds the next one. Read `references/parallel.md` first.

## Checklist

- Preflight ran; the demo script exists and was posted.
- Every merged issue has a Ready verdict, its proof in the PR and a ledger line; every merge batch got a full check, and a red one was fixed or reverted before the next deploy.
- The lead never edited a product file; every stop was a named reason.
- At the hardening close, the Final pass caught Final up with every code tweak, then one screen sweep.
- The where-to-look post went out with the digest, and at a hardening close the demo script ran clean first.
