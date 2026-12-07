# Learnings

Standing mechanics from real runs, read every run. The story behind each line is in `learnings-archive.md`, read only when diagnosing a repeat. The pause adds mechanics here, history there and process to SKILL.md, and keeps this file under 1,500 words by moving its narrowest lines to the archive.

## Tracker

- When the user answers a gate or decision, the next tool call after the answer arrives (the turn's first, or mid-turn) moves the issue out of the waiting status (to In Progress), before running what the answer unlocks; the project's Stop hook lists any left behind.
- Before every status report, not once a session, the lead re-reads the tracker: each issue's state, and the reply threads under every open ask (the user often answers there, not in chat). A "what's blocked" once listed asks already answered in Linear, and an answer that landed six minutes after the lead's read went unseen through three reports.
- A blanket yes ("I trust your leans", "your picks") makes every lean it answers the pick, a Final redraw included, never a lean that reverses a call the user made earlier; that one needs his word on the item. One such yes once deferred motion he had approved, and he reversed it.

## Briefs, reviews and merges

- A finding that contradicts Final is checked against Final before it goes to the implementer.
- When a re-review finds the same hole one step over in an allowlist or coverage rule, stop plugging: take "narrow the class" or "one more plug" to the user, leaning narrow.
- A surface brief says "if Final, DESIGN.md or the data disagree, stop with a decisions table". The lead appends its rulings and the first implementer's reads to the brief, and a fresh implementer builds from it; one milestone had four such stops and threw away no code.
- Before a ruling on how data is handled (skip a bad row, warn, fail), grep the decision records for that behavior; a ruling once said "skip invalid rows" from an implementer's concern, and a decision record said the opposite.
- A brief for code that commits, pushes, deploys or writes to a live service says the entry point refuses outside CI (`GITHUB_ACTIONS`), pinned by a test, and that the implementer never runs it with real defaults: one suite called the run with its real git runner and pushed to master.
- Run a researcher fact lane for each next-wave brief while the current PR reviews: both lanes once read their issue as Large, so both split before any implementer started, at no wall-clock cost.
- The review-log line lands after the stamp whenever review and stamp run side by side, so a merge script that wants it at the stamped head charges every PR a second full check (49 s plus the lock wait). Fix the script, not the order (`project-setup.md`).
- A reviewer's prompt names the implementer's open calls as raised items to judge with evidence; the review then comes back ruling-ready.
- A mid-milestone issue with no brief gets a groundwork agent (sources, Final, the code's hooks, "Open for the lead"); one draft showed its issue was Large, so the lead split it before dispatch, not after a review.
- When a new test is the fix's proof, the report shows it failing on the old code, with the line: a scale test once passed on the old CSS.
- A Large issue's split files each part as a sub-issue of the original, which closes when its parts are Done.
- A re-review's smallest sound fix to a test tool that later issues use as acceptance becomes its own issue blocking them, so the parent merges now and the later issues pick up the fix by merging `main`.
- Before ruling a fix into a stage a full-render golden covers, grep the golden inputs for the affected content: a hit makes a protected golden move certain, so the allowance ask goes out at dispatch, not after the build. One render-pass ruling moved a golden that one grep of the golden inputs would have shown.

## Git, worktrees and hooks

- Each implementer's pool worktree sits under the main checkout's `.claude/worktrees/`, not the lead's checkout, and holds its own check stamp; run the check and the merge script from it.
- Once the hook is live, the lead edits docs with Edit/Write or splices from a gitignored file. The hook reads any command text that names a protected file (a heredoc, a commit message, a ledger note) as a write to it, so write around the name.
- The lead runs from a checkout of `main`, since a hook that judges a push by the session's own branch blocks the lead's pushes from anywhere else. Its scratch (briefs, reviews, research, logs) lives in the main checkout's ignored `.build/lead/`, never a Conductor workspace: an archive keeps only `.context`, and archiving the lead's workspace once took every brief mid-run. Lost files come back from the sessions' transcripts (`~/.claude/projects/<workspace>/*.jsonl` outlives an archive) by replaying each Write and Edit; one recovery restored 520 files that way.
- A PR that doesn't finish an issue keeps every issue key out of its title and branch, in any linked repo (a lead docs PR, a skill PR, a partial PR like a drill note): Linear closes any issue a merged PR title names. That once closed two open epics, a skill PR closed an issue at its design lock with its build still owed, and a drill note PR closed an issue before its gate. The pool branch is Linear's `gitBranchName`, so push a partial PR's head to a key-free branch before opening it.
- A settings Stop hook fires only when the main session ends a turn, never per subagent, so per-issue checks run explicitly. Commit and push every ledger and doc edit before a turn ends, since the hook runs on whatever tree is there.
- Return a pool worktree only after every agent reading it has reported: `return` cleans ignored files, and it once wiped data a running reviewer was reading.

## Checks and the machine

- The lead stops only what it started: check a process's command and working directory (`ps -o command= -p <pid>`, `lsof -a -d cwd -p <pid>`) before stopping it. A port near another agent's port isn't evidence it's yours.
- Implementers never run `playwright install` against the shared browser cache: one did after a disk-full stall, and with the cache's `.links` folder gone it pruned every other project's browsers. A missing browser is a report to the lead.
- An implementer runs every type check, repo-wide guard test and test-file lint its diff can reach before reporting, not only the lint target (the test lint reads unit tests too: a wall-clock read in one cost an issue a stamp): the first full runs on review-passed heads once went red on an e2e type error and three allowlist guards, a stamp each.
- An interaction-time test (INP) on a loaded machine flakes on an absolute cap: timings come in 8 ms steps and load adds 20 to 30. Take medians against a baseline with the feature's script blocked, cap the added cost two steps clear, and run it in the budget project outside the check.
- Check free disk at session start and before a batch check: each pool worktree costs about 1.8 GB, and a full disk fails checks as e2e write errors. Remove idle pool worktrees on merged branches first.

## Agents

- Past about 300k of lead context, stop dispatching new implementers and drain the ones running, so the handoff's clean break comes before 400k. One lead hit 400k with seven agents in flight and wrapped them mid-step: one implementer had read for five minutes and written nothing, and a flake fixer lost its repro run.
- A `worker` can't spawn agents, so a pr-review handed to one runs every lens in one context. For the fresh-context lenses (a one-way door's full set), the lead dispatches each lens and validator itself.
- The planner role can't spawn agents, so the lead dispatches the cold critic a Large issue's planner pass calls for, on the plan doc.

## The user's look
