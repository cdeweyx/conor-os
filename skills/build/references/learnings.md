# Learnings

Standing mechanics from real runs, read every run. The story behind each line is in `learnings-archive.md`, read only when diagnosing a repeat. Each fold adds mechanics here, history there and process to SKILL.md, and keeps this file under 1,500 words by moving its narrowest lines to the archive.

## Tracker

- When the user answers a gate or decision, or finishes his own part, the next tool call (the turn's first, or mid-turn) moves the issue out of the waiting status (to In Progress, or back to In Design mid design loop) and drops any waiting label, before running what the answer unlocks; the project's Stop hook lists any left behind.
- A blanket yes ("I trust your leans", "your picks") makes every lean it answers the pick, a Final redraw included, never a lean that reverses a call the user made earlier; that one needs his word on the item. One such yes once deferred motion he had approved, and he reversed it.
- A Large issue's split files each part as a sub-issue of the original. A parent issue (a split's original, an epic's surface issue) goes Done once its main sub-issues merge and deploy; follow-ups filed from review finish as their own sub-issues and never hold it open.

## Briefs, reviews and merges

- When the user drops a direction while a fix for it is in flight (a red batch from a feature he then cuts), the revert replaces the fix: close the fix PR unmerged, cancel the issue it served as superseded with his words quoted, and comment on the shipped issues being reverted, which stay Done.
- A finding that contradicts Final is checked against Final, and one about a page's text against its source field (named in the brief) before it's briefed.
- When a re-review finds the same hole one step over in an allowlist or coverage rule the PR opened, stop plugging and narrow the class; a class that predates the PR goes to the follow-up issue (pr-review's `references/rules.md`). A class with product effect goes to the user as "narrow the class" or "one more plug", leaning narrow. A harness-only class (what tests read, what a guard covers) is the lead's to rule and log, unless it changes a protected file (SKILL, When to stop): one issue found the same hole one step over twice, and the lead ruled that no test reads live synced data.
- A surface brief says "if Final, DESIGN.md or the data disagree, stop with a decisions table". The lead appends its rulings and the first implementer's reads to the brief, and a fresh implementer builds from it; one milestone had four such stops and threw away no code.
- Before a ruling on how data is handled (skip a bad row, warn, fail), grep the decision records for that behavior; a ruling once said "skip invalid rows" from an implementer's concern, and a decision record said the opposite.
- A brief for code that commits, pushes, deploys or writes to a live service says the entry point refuses outside CI (`GITHUB_ACTIONS`), pinned by a test, and that the implementer never runs it with real defaults: one suite called the run with its real git runner and pushed to master.
- A reviewer's prompt names the implementer's open calls as raised items to judge with evidence; the review then comes back ruling-ready.
- A mid-milestone issue with no brief gets a groundwork agent (sources, Final, the code's hooks, "Open for the lead"); one draft showed its issue was Large, so the lead split it before dispatch, not after a review.
- When a new test is the fix's proof, the report shows it failing on the old code, with the line: a scale test once passed on the old CSS.
- Before ruling a fix into a stage a full-render golden covers, grep the golden inputs for the affected content: a hit makes a protected golden move certain, so the allowance ask goes out at dispatch, not after the build. One render-pass ruling moved a golden that one grep of the golden inputs would have shown.
- On a guard path, a loosening the lead rules mid-review to cut friction never rides in a fix round: it gets a tech-lead review first or ships as its own issue. One operand resolution rode in round 1, reopened a push to master one step over twice, and was cut at the round limit.

## Git, worktrees and hooks

- Each implementer's pool worktree sits under the main checkout's `.claude/worktrees/`, not the lead's checkout; run its fast check and the merge script from it.
- Once the hook is live, the lead edits docs with Edit/Write or splices from a gitignored file. The hook reads any command text that names a protected file (a heredoc, a commit message, a ledger note) as a write to it, so write around the name.
- The lead runs from a checkout of `main`, since a hook that judges a push by the session's own branch blocks the lead's pushes from anywhere else. Its scratch (briefs, reviews, research, logs) lives in the main checkout's ignored `.build/lead/`, never a Conductor workspace: an archive keeps only `.context`, and archiving the lead's workspace once took every brief mid-run. Lost files come back from the sessions' transcripts (`~/.claude/projects/<workspace>/*.jsonl` outlives an archive) by replaying each Write and Edit.
- A PR that doesn't finish an issue keeps every issue key out of its title and branch, in any linked repo (a lead docs PR, a skill PR, a partial PR like a drill note): Linear closes any issue a merged PR title names. That once closed two open epics. The pool branch is Linear's `gitBranchName`, so push a partial PR's head to a key-free branch before opening it.
- A settings Stop hook fires only when the main session ends a turn, never per subagent, so per-issue checks run explicitly. Commit and push every ledger and doc edit before a turn ends, since the hook runs on whatever tree is there.
- Return or remove a worktree only after every agent using it has reported no running jobs, a background check or budget run included: `return` cleans ignored files, and it once wiped data a running reviewer was reading; another time, removing one broke an implementer's budget run.

## Checks and the machine

- The lead stops only what it started: check a process's command and working directory (`ps -o command= -p <pid>`, `lsof -a -d cwd -p <pid>`) before stopping it. A port near another agent's port isn't evidence it's yours.
- The fast check includes every type check, repo-wide guard test and test-file lint a diff can reach, not only the lint target (the test lint reads unit tests too): the first full runs on review-passed heads once went red on an e2e type error and three allowlist guards.
- Return or remove a PR's worktree in the step that merges it (loop step 9, gated on the script's exit code), and check free disk at session start and before a batch check: each worktree costs about 2 GB, and a full disk fails checks as write errors (36 left behind, ENOSPC).

## Agents

- Past about 300k of lead context, stop dispatching new implementers and drain the ones running, so the handoff's clean break comes before 400k. An agent's report reaches only the session that dispatched it, so as each one finishes, save its report verbatim to `.build/lead/reports/<KEY>.md` and the next lead reviews from files.
- A `worker` can't spawn agents, so a pr-review handed to one runs every lens in one context. For the fresh-context lenses (a one-way door's full set), the lead dispatches each lens and validator itself.
- The lead reads an agent's report for its verdict line (status, Ready or not, the confirmed findings) and leaves the rest on disk until a ruling needs it. Lead sessions were a third of one milestone's tokens.

## The user's look

- When a merge fixes something the user reported, run its batch check and deploy right after that merge, and tell him in chat when it's live, with the live commit. One such fix merged but waited on the batch check; he looked twelve minutes later, still saw the bug, and asked for the status.
