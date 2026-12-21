# Model routing

Which model does which job, and how the skills act on it. Written against Fable 5.2 and Opus 5.5; the revision log at the end records each change. Revisit when a new model ships, when credit pricing changes, or when a step keeps failing in a way the table doesn't predict.

Sweep filed for: claude-fable-5-2, claude-opus-5-5

## The rule

Opus 5.5 is the default for everything. Fable 5.2 runs research (audit lanes included) and planning, plus one exception, a Fable designer, which draws only art: an art surface may get up to two Fable polish rounds after two Opus rounds, and only when Conor allows it for that piece, spawned as general-purpose with the model alias set to Fable, since the worker role pins Opus and the planner never draws. A UI surface (a row, a card, a page, a control) is Opus-only, whatever a brief says. Sessions and subagents don't run Sonnet or Haiku to save money; a product's own API calls are a separate choice.

| Role | Model | Effort | Used for |
|---|---|---|---|
| Main chat | Opus 5.5 | high; medium while iterating, low in a tight loop | Shaping, design, copy, build, every conversation with the user |
| `researcher` agent | Fable 5.2 | medium; high, set on the spawn, for an open research lane that feeds a gate | One research lane: a big or vague corpus, many calls, a report back. Also one audit lane in a fan-out (a packet in, findings in the reply, no web), with `worker` agents applying the fixes, or the lane itself in its own files when the packet allows |
| `planner` agent | Fable 5.2 | high | Tech planning and architecture: a biased approach, the tech plan draft, the revisions between critic rounds. A design round's plan, at hifi-design's direction rounds only (a direction not yet picked; never polish or feedback inside a picked one, except a joint polish's first rev when the user asks): the lead's packet and live inspiration turned into the designers' direction, resumed across rounds |
| `critic` agent | Opus 5.5 | medium | Fresh-context critique of one artifact: a screenshot against a scorecard or DESIGN.md, or a tech plan from one panel seat. Read only, so it can't list a folder: name every file by absolute path or point it at an index file |
| `worker` agent | Opus 5.5 | high (build's Small-issue implementers start at medium; their fix rounds run at high) | Any other delegated task: checks, generation, a bounded edit, and reading a shared repo, skill or article against ours (Importing), which is judgment, not a big corpus |

## How the skills use it

- Skills name roles, never models. "Spawn three critic agents", not "spawn Opus". The role definitions live in `agents/` at the repo root and are symlinked into `~/.claude/agents/`. A model change is an edit to the legend and the agent files; the skills don't move.
- Every role file in `agents/` pins the full model ID (`claude-fable-5-2`, `claude-opus-5-5`), never an alias. Alias use has two cases: global CLAUDE.md's fallback, a general-purpose agent when a role isn't registered in the session, and the Fable art designer above; each checks the ID the agent reports. An alias moves on its own, so a new model would arrive unnoticed, and it can also lag: on launch day `fable` still resolved to 5.1 (Claude Code 2.1.319); it resolved to `claude-fable-5-2` by 2.1.345 (December 2026). After any pin change, spawn the role, or run `claude --model <id> -p "Reply with your exact model ID only."`, and check the answer. A pin that no sweep covers fails `skill-budget.py` (authoring-skills, When a model ships).
- Every subagent pins a role. An unpinned subagent inherits the session model and effort, which is how a Fable session quietly spends Fable credits on critics.
- The main chat model is set by the human in the chat's model picker, so a step that wants a different main model says so in a `Model:` line. Grep `Model:` across skills to find every routing instruction.
- Tech planning is the one step that wants Fable doing the main work. The chat stays on Opus and the `planner` agent drafts the doc, which keeps the conversation in one place.

## Fan-out budgets

"Use Fable generously" means narrow lanes, sized to what they'll find. A fan-out of audit or check lanes (hifi-design's cross-surface pass) keeps each lane small and the set no wider than its yield. This is a calibration, not a cap: spend on doing the work well (gates, blind panels, verifiers on risky fixes) is fine, and wide waves of near-identical lanes aren't. One pass ran 31 Fable audit lanes for about 4.5M and got 17 fixes worth drawing.

- **A small first wave, then widen on yield.** Run the lanes most likely to find something first, read their yield per lane, and add lanes only where that wave left a hole and its yield justifies more. A lane that only gives a first pass a second witness waits until the first pass found something.
- **A scripted packet per lane.** Only its slice of the data and the spec sections its lens needs, no web research, findings returned in the reply, opening with counts, for the lead to save. A lane never opens the whole dump or another lane's files.
- **Budgets in counts, never tokens.** Cap stills, crops and tool calls. A lane told a token figure stops on its own estimate and leaves its packet unread; tokens are the lead's measure, read from each run's total.
- **A pilot sets the figures.** Two or three lanes run first, and the lead resets the caps and per-lane figures from them before the rest launch. Measure fixed text by a real read, not characters over four: lanes ran about 1.2 times their packet estimates, and one spec read at 27k tokens against a 17.6k estimate.
- **Log tokens and yield per lane.** The merge flags high-cost, low-yield lanes, and that flag decides whether the next wave runs, in this pass and the next. A lane at its cap returns its unread list to one continuation lane; a second overrun is split, never extended.

## Effort facts

- When a step falls short, escalate in this order: add a check that verifies the work, then raise effort one level, then move up a model at a lower effort. Anthropic's model guide calls the check "more cost effective and adds less latency than changing effort levels," and starts everyday engineering on Opus at medium, then high.
- The researcher pins medium (many lanes in parallel, breadth over depth), and an open research lane that feeds a gate (product-research, tech-planning's spike) is spawned at high, since Anthropic's Fable 5.2 guide starts research at high and audit packets are the well-specified case it puts at medium; the planner runs high (few runs, one-way doors that compound into the build).
- Opus defaults to medium. The main chat runs it at high, lowered while iterating, set in the chat's effort control. Don't push Opus to xhigh or max as a stand-in for Fable: Anthropic's Opus 5.5 guidance keeps both for work with a measured gain, and turns there run much longer.
- Fable's delegation follows the harness more than the effort level. With a minimal tool for starting subagents it rarely starts one; in a harness whose prompts invite delegation, like Claude Code, it delegates readily, and at xhigh and max 5.2 also spawns self-review subagents, which 5.1 didn't ([Fable 5.2 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#set-expectations-for-subagents)). Pinning sets a subagent's model, not how many get spawned, so the planner and researcher files say not to spawn.
- Fable 5.2 takes the critic panel's verdicts without arguing. One tech plan had the planner apply all 26 of the lead's verdicts across two rounds, none reargued, and the re-review found every round-1 blocker addressed. The 5.1-era note that Fable at high argued with feedback is retired.

- Cost is mostly context re-read, not thinking: every call re-reads the whole context, so a session's cost grows with roughly the square of its length. Build keeps implementers small by chunking issues. Main sessions get a nudge instead: `scripts/context-nudge.py`, a PostToolUse hook in `~/.claude/settings.json`, tells a main session past 400k (then each further 100k) to hand off at its next clean break. Subagents are skipped.

## Evidence behind the rule

From a research pass across Anthropic docs, X, HN, Reddit, blogs, and YouTube in September 2026:

- Anthropic's own guidance: Opus 5.5 stays the default for most workloads, and Fable 5.2 is for work where Opus at a higher effort still falls short.
- "Plan with Fable, execute with Opus" is the most repeated pattern. Fable earns its credits on architecture and on vague research over a large corpus, where it reads more and goes deeper.
- Design and screenshot reading favor Opus. Copy favors Opus for clarity; Fable is fine for long exec-audience drafts. Neither is a good editor.
- Pixel-art stamps are the one place a run found Fable drawing better: two Opus rounds on a pixel-art footer scene came out "clean but plain" next to the Fable-drawn hero art at 8x, and the scores went flat; Conor put Fable on the last round, which drew specific buildings and lifted the gold comparison from 5 to 6. One case, a watch item: retest when either model ships.

## Prices and the 5.2 update

From the launch post and a second-source check in November 2026:

- Per token, Fable costs twice what Opus does. Fable 5.2 is $8 in / $40 out per MTok, a 20% cut from 5.1's $10 / $50 ([TNW](https://thenextweb.com/news/claude-fable-5-2-mythos-5-2-anthropic-launch-price)). Opus 5.5 is $4 / $20 ([Finout](https://www.finout.io/blog/claude-opus-5.5-pricing-2026-what-anthropics-new-flagship-actually-costs)).
- Cache reads are the exception: $0.20 per MTok on both models (Anthropic's migration guide, December 2026). Cache writes still cost double on Fable ($10 against $5 for 5 minutes, $16 against $8 for an hour). A long lane's cost is mostly context re-read (Effort facts), so its Fable premium is under 2x, and the gap sits in output and thinking tokens.
- Anthropic's [launch post](https://www.anthropic.com/claude-fable-and-mythos-5-2) claims Fable 5.2 at high matches Opus 5.5 on agentic coding at about half the cost per task. That comparison runs Opus at its highest effort, which we never use. Against Opus at high there's no data, so a model swap on cost grounds needs our own token counts first.
- Fable 5.2 leads Opus 5.5 on every benchmark in the post except the preference-judged one (AA-Briefcase Elo, Opus 1800 to 1785). That fits the rule: Fable where depth and search pay, Opus for judgment, feedback, and anything the user reads.
- Never call a model cheaper from a vendor's per-task chart. Check list prices from a second source and the effort the chart compared.

## Revision log

- First version. Default flipped from Fable to Opus. Four roles defined.
- Critic widened to documents for tech-planning's panel; the author (planner, Fable) and the critics (Opus) run on different models on purpose, since homogeneous review can't improve a plan.
- Fable 5.2. Researcher and planner pin `claude-fable-5-2`; planner moves to high. Added prices; the 5.1-era claim that Opus matched Fable at a fifth of the cost is history, not current evidence.
- Anthropic's model-choice guide reviewed by a three-advisor panel. Models and the never-Sonnet-or-Haiku rule kept; build's Small-issue implementers start at medium; the escalation order added; the two main-chat rows merged.
- Researcher told to finish its lane through ordinary failures. Anthropic's Fable 5.2 guide: at medium effort the model ends turns early with a list of what's left, and the researcher runs at medium with nobody to say continue.
- Critic and worker pin `claude-opus-5-5` instead of the `opus` alias, so an Opus release is an edit too. `skill-budget.py` fails any pin missing from the "Sweep filed for" line.
- Model notes retested against the Fable 5.2 guide in the model sweep. Dropped the three with no 5.2 source (the 11x effort dial, Claude Code defaulting Fable to medium, Fable overshooting limits); reworded the spawning note to the harness cause the guide gives; dated the arguing note as a watch item; dropped the Fable-window option for tech planning. The per-token price check dates from when a vendor's per-task chart (Opus at max effort) was read as Fable 5.2 being cheaper.
- The design planner runs at direction rounds only, by Conor's preference. In six days, 60 design-planner runs cost $548 on Fable, 20 of them framing polish or feedback inside a picked direction.
- Researcher widened to audit lanes in a fan-out, with workers applying fixes, and Fan-out budgets added. Conor: "Use fable generously for auditing", then "Make sure fable lanes are focused and dont eat up our entire token budget".
- Fan-outs sized to yield, a small first wave widened on yield per lane (31 lanes, about 4.5M, 17 canvas fixes). Conor: don't spin up 30 Fable lanes again, then "you can do fan outs but not like that. This isn't a hard rule. Just a data point that what we did was ridiculously expensive for the return."
- 5.1 audit. No pin, setting, alias or skill still runs Fable 5.1. Retired the last 5.1-only note (Fable arguing with feedback) on a tech plan where the 5.2 planner applied all 26 verdicts; confirmed the `fable` alias now resolves to 5.2.
- Audit against Anthropic's Opus 5.5 and Fable 5.2 migration guide. Replaced the unsourced claim that Opus at max scored below medium with the guide's line on xhigh and max; dropped the two 5.1-era evidence lines; added that cache reads cost the same on both models.
- Audit on Fable 5.2 lanes (seven, by area, Anthropic's prompt-audit method in the packet). Conor: "use Fable to do a full audit of our OS", then "The other tickets can use Opus", so a shared idea's read runs on `worker`. Lanes return findings in their reply, since the harness refused subagent writes of findings files into `.context/`.
- Audit decisions, all on Conor's yes to the leans: the researcher keeps its medium pin, and open research lanes that feed a gate spawn at high; the model sweep's packet carries Anthropic's prompt-audit method.
