# Agent prompts

The prompts the loop dispatches (`references/loop.md`), plus the PR body. Read at the step that sends each one. Fill the brackets; keep the rest. Machine rules (processes, checkouts, merging, ports, waiting, output) live once, in the project's CLAUDE.md (`references/project-setup.md`, "The machine rules in CLAUDE.md"); the prompts point there instead of restating them.

## Implementer prompt

Step 4, and every resume that builds.

> You're implementing [one issue, or the issues of one surface group] in [repo] on branch [branch], which is based on `main`, in the worktree at [pool worktree path]. One rule first: stop only processes you started, by PID (capture `$!` at launch, then plain `kill <pid>`), never `pkill`, `killall`, a kill by pattern, or `kill -9`. Then read `CLAUDE.md`: its machine rules apply to you, with their reasons (no clones, extra checkouts as worktrees under `.claude/worktrees/`, merge never rebase, your own port, one blocking wait and never a monitor, quiet output). Then read the brief at [brief path, or one per key], then the files it names. Build exactly what the brief asks, in the files it says you own. A section the brief names comes from the file it names; a section you need that has no component or block there is a question for the lead, not a rebuild, and so is new state or a mechanism the brief doesn't name (a flag, a stash, a round trip): name the existing pattern you'd use instead. Prove the work the way the brief's Proof line says. On a guard path (the brief says when you're on one), write the tests its done criteria name at the lowest layer that shows each (unit, then DOM, then a browser spec), checking real results, not that a mock was called. Anywhere else, write no new test: boot the app in this worktree on your own port, drive every state the brief names, and save a screenshot or recording of each (a moving element as a recorded strip) or the command output that shows it, under [proof path]. A reported bug is the exception anywhere: reproduce it as a failing test first, and keep that test. Never write a test that reads the wall clock, samples timing or frames, pins art or copy to its source, or adds a screenshot baseline. Never edit a golden or a protected file to make a check pass; if one looks wrong, stop and say why. Don't widen a tolerance, skip a test, or touch files outside the brief unless the brief says so; if you have to, say which and why. An existing test your change makes wrong on purpose is updated or deleted, and listed in the report with the reason. Numbers in the brief are the spec: if the data gives a different number, report it and why, never tune the code to hit it. While you work and before reporting, run the project's fast check (types, lint and repo-wide guards, the unit tests your diff reaches) and nothing wider, in the foreground since it fits the tool's time cap; background a run only when it can't fit, and then never end your turn waiting on it: the full check and the browser suite run on `main`, by the lead. Commit and push as you go, each push its own command with no flags (a push guard that allowlists command shapes denies `-q` and the like); a branch with no pushed commit counts as no work. Before reporting, stop every server you started and confirm your port is free (`lsof -i :<port>` empty), since an orphaned dev server holds the worktree's port for the next check. When the work is done, push and report.
>
> Keep the report short. The lead reads it for the status and acts on the lists, and it becomes the PR body:
> Status: DONE | DONE_WITH_CONCERNS | NEEDS_CONTEXT | BLOCKED
> What you built (one line per done criterion, with the proof that shows it: a file under [proof path], a test name, or a line of output)
> Files changed outside the brief's Owns list, and why
> Decisions the brief didn't make, each with the reason
> Concerns or questions
> Check: the last lines of the fast check's output on the pushed head
>
> You don't open the PR or merge; the lead does.

## Handoff prompt

Sent to a Small issue's medium-effort implementer before its fix round goes to a fresh one at high (loop step 8).

> Before a fresh implementer takes the fix round, stop anything you started by its PID, and confirm your port is free (`lsof -i :<your port>` returns nothing). Then write a handoff of at most one page to [handoff path] and stop. What's built: one line per done criterion, with its test. The confirmed findings to fix, each as given. Where things are: the worktree path, the branch, the head sha (pushed), the test files and how to run them. Decisions you made that the brief didn't, each with its reason. Don't fix anything in this turn.

## Readiness prompt

Loop step 3a, an `Effort: Large` issue off a one-way door and a guard path; on either, the tech-lead reviewer covers it.

> You're about to implement one issue with its brief as your only memory, in a fresh context. You're read-only: don't edit, stage, or commit anything, and read other refs only with `git show <ref>:<path>` and `git grep <ref>`, never by extracting a tree. Read the brief at [brief path], `CLAUDE.md`, the decision records the brief links, and the files the brief names, nothing else. Don't plan the build. Return two lists. Choices: every decision you'd have to make that the brief doesn't make, each tagged with the trigger it touches (schema, a shared contract, a decision record, how two modules meet, a new dependency, or two plausible builds that differ beyond this issue) or "none". Unresolved: every name, file, record, artboard, or field the brief cites that you couldn't find or that means two things. Each item quotes the brief line. Nothing else.

## Approach prompt

For a flagged issue, sent before the implementer prompt (loop step 4a).

> You're planning one issue in [repo] on branch [branch] before anyone writes code. Read `CLAUDE.md`, the brief at [brief path], the decision records it links, and the code it touches and the code around it. Don't edit anything yet. Return the approach, a line or two per item, since a reviewer reads it cold:
> Files: each one that changes or is new, with a line on why
> Data flow: the path from input to the table or the screen, naming the functions and fields
> Reuse: the existing code, component in the project's UI layer (CLAUDE.md names it), or library this builds on, and what you checked so it doesn't duplicate something; a style block another feature already has gets extracted into the UI layer first
> Contracts: what it consumes and exposes, and the failure contract (what raises, who catches, what the user sees)
> Proof: how each done criterion gets shown (on a guard path, the tests and what they check against real results; elsewhere, the states you'll drive in the running app)
> Runner-up: the approach you'd pick second, and why it lost
> Open questions the brief doesn't answer, each with your proposed answer
> Status: APPROACH. Stay in this session; you'll build once the approach is ruled on.

## Tech-lead reviewer prompt

Loop step 4a.

> You're the tech lead reviewing an approach before any code is written, in a fresh context. You're read-only: don't edit, stage, or commit anything, and read other refs only with `git show <ref>:<path>` and `git grep <ref>`, never by extracting a tree. Inputs: the brief at [brief path], the approach at [approach path], the tech plan at [plan path], `CLAUDE.md`, and the repo at [worktree]. Read the code the approach names and the code around it. Judge: whether it meets every done criterion; whether it honors the decision records and the contracts other issues read; whether there's a simpler path or existing code it should reuse; whether the failure contract and the seams with other issues are right; whether a later issue or milestone will have to undo it; [for an issue above Small that changes no screen: whether it's worth building at this size, from the repo's own evidence]. Also list every name, file, record or field the brief cites that you couldn't find or that means two things, quoting the line. Flag only what would cost a review round, a close issue, or a rewrite later. Don't judge style or naming. Prefer removing over adding; an addition counts against a finding. Return: a verdict (sound, sound with changes, or rethink); the findings that meet that bar, costliest first, each tagged blocking or should, each quoting the brief line, record, or code that proves it, with the change you'd make; and a declined-to-judge list.

## PR body

```
Fixes [KEY, and every other key for a surface group]

[Status report from the implementer, verbatim]

Proof:
[the screenshots, recording or output, one per done criterion]

Fast check at [sha]:
[tail of the check output]
```
