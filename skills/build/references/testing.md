# Testing and checks

The one home for how much gets tested, what gates a merge, and how often the slow suite runs. The lead reads it before the first dispatch and when writing a brief. There's one way of working, with no modes: care goes up on guard paths, never on a whole project. The story behind each rule is in `learnings-archive.md`.

## The principles

1. **Waiting costs more than a correction.** `main` may be red for one merge batch. A red batch is bisected and fixed forward, or its culprit reverted.
2. **A test earns its place only where a wrong answer is invisible.** Those are the project's guard paths, named in its `docs/build/README.md`: numbers and grading, a data pipeline, money, access, stored user data. If opening the page would show the bug, the proof is the page, and no test gets written.
3. **Fast tests gate a PR; slow tests run per batch.** The fast check is types, lint (test-file lint and repo-wide guards included) and the unit tests the diff reaches, picked by the project's own selector (its module graph, or the tests beside the changed files where it has none), plus any other static step the project's check names (a design lint, the protected-paths diff), and a load-only pass of each stage it skips (the browser runner's list mode), so a spec that can't even load goes red on the PR, not on the next batch. The full check (every unit test and the browser suite) runs on `main` once per merge batch, alone on the machine.
4. **One merge check, on the merged result.** The merge script runs the fast check on the branch merged with `main` and refuses on a red or a textual conflict. No pass is tied to an exact commit, and another PR's merge never sends a PR back for a check or a review.
5. **Budgets, not growth.** The README holds two wall times with today's numbers beside them: 3 minutes for the fast check and 15 for the full one, unless the project set its own. Over budget means tests get deleted or moved, filed as a Chore that goes ahead of feature work, never a longer check. A green batch over budget still deploys.
6. **Proof is the running product.** The implementer boots the app in its worktree, drives every state the issue names, and puts the screenshots, recording or command output in its report. The reviewer judges that. The user's look after each batch is a test layer too.
7. **One-way doors and guard paths get full care:** tests as the code is written, pr-review's full reviewer set, and a validator on every P0 and P1 (SKILL, When to stop, lists the doors).

## What gets a test

- **On a guard path:** every done criterion, at the lowest layer that shows it, checking real results (a golden, a hand-derived case), never that a mock was called. A flow where a user loses access, money or data gets one browser test.
- **A reported bug, anywhere:** the failing repro first, which stays as its regression test (`references/brief.md`).
- **Everywhere else:** nothing new. The brief's Proof line says how the implementer shows it works.
- **An existing test or spec that reads what the diff changes** (page text or markup a share or SEO spec reads, a served asset's name or path a spec greps for, a status code, redirect or URL a test asserts): the lead greps the tests and specs at dispatch and the brief names them, and the implementer runs every one that asserts the old value on its head (browser specs through the project's lock) before review, since the fast check runs no browser and a miss turns the batch check red. A change that adds DOM to a page (a layer, a wrapper, an element beside a list) runs every spec that visits that page, not only the specs naming the feature, since a page-structure spec reads markup no feature name points to: one change ran every `data-filter` spec and missed `home.spec.ts`'s "nothing in `main` after the list", which turned the batch check red.
- **The smoke set:** one small browser suite per product (every page loads, the main flow completes), capped at about 20 cases, run in the full check.
- **Never:** a test of the harness's own scripts beyond what a guard needs, a test that pins shipped art or copy to its source, a test that reads the wall clock or samples timing, or a new screenshot baseline. A moving element is proven by a recorded strip in the PR, read against its motion spec.
- **Screenshots** are proof in a PR and a drift look at the pre-launch screen sweep (`references/close.md`), never an accepted baseline and never a gate.
- **An existing test the change makes wrong on purpose** is updated or deleted by the implementer and named in its report; the lead copies the name and reason into the brief before review, since a reviewer reads a removed test the brief doesn't name as a P0. On a guard path the brief also names the test that covers what the deleted one did.

## When a check goes red

- **A red the diff explains** goes back to the implementer with the tail.
- **A red the diff doesn't touch** is run once more, alone. Green then means a flake: the lead files it the same turn.
- **A test that flakes twice is deleted or rewritten at a lower layer,** never given a retry, a longer timeout or a serialized run. Ask "the page or the test?" first, since two flakes were real page races.
- **A red batch:** bisect the batch's few commits with the failing target. The culprit's issue reopens, or its squash is reverted with `git revert`. Nothing deploys from a red batch.

## The lock

A project's check script may take a machine lock so runs don't overlap. That's the script's detail, and the skill has one rule for it: a fast check is short enough to wait its turn, and the full check runs alone. When the machine is loaded, the lead starts fewer checks, never a second lock or a retry rule.

## Until a project's scripts catch up

A project whose merge script still asks for more (a recorded pass of a wider check on the exact head, a review-log file on the branch) gets what its script asks, the one case a wider check runs on a branch, and the lead files the script change as a harness issue ahead of feature work. This line goes when every project's script matches principle 4.
