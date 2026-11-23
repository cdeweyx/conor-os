# Story file

The one document every launch asset is cut from. Write it before anything moves; the board of stills and the voice-over are made from it, and the user's yes covers all three (SKILL, step 4). Kiln's rules after two agent-made launch videos ([write-up](https://kiln.tech/blog/we_made_our_launch_video_in_claude_code), [videowright](https://github.com/scosman/videowright)): audio leads, one component per beat, a video style guide on top of the brand guide.

## Template

```markdown
# <Product> launch story

One point: <the landing page's idea sentence, verbatim or tightened>
Audience: <who, and what they already know>
Hero moment: <the five seconds where the product does the thing nobody else does>
Structure: <from the selector below, and the viewer question it answers>
Length: <45-90s; up to 3 min when the proof needs it (a multi-step workflow), with the reason>  Channels: <X, YouTube, PH, email, store>
Voice: <synthetic voice name and speed | captions only>

## Beats

Rows shown for a problem-first opening; the structure sets the middle beats.

| # | Start-end | Says (VO or caption) | Shows | Product state |
|---|---|---|---|---|
| 0 | 0.0-3.0 | <the problem, the hero moment, or the finished result; never the logo> | <first frame> | <fixture/state> |
| 1 | ... | <setup: the pain in the user's words, quoted from MESSAGE.md's Their words when it exists> | ... | ... |
| 2 | ... | <turn: the hero moment, full screen, real speed> | ... | ... |
| 3 | ... | <payoff: what they get, one number if there is one> | ... | ... |
| end | last 3-5s | <the one action, the URL> | mark, URL | - |

## Video style guide
- Type: <display and caption faces from DESIGN.md, caption size at 1080 wide>
- Color: <ground, ink, accent from DESIGN.md; what the accent marks>
- Motion: <the motion tokens; cut vs move rule; how UI enters>
- Sound: <music or none, level under VO, each cue (music hit, sound effect) and the transcript timestamp it lands on>

## Derivatives
- Clips: <beat -> clip, one feature each, under 10s>
- Stills: <three frames by timestamp, light and dark>
- PH gallery: <which frames, in order; image 1 is the thumbnail test>
- OG card: <frame or layout>
```

## Pick the structure

Pick by the question the viewer brings, not by what the last video did. Hiten Shah's [playbook](https://docs.google.com/document/d/18jpuStgJUqbx-A5M_IGDLT98gNThoRh0D3C0k7sgRJs/edit) sorted eight of the fourteen films he tore down this way:

| Viewer question | Structure | Example |
|---|---|---|
| What useful result do I get? | Inputs converge into one output | Granola Briefs |
| How does it work? | One real task, start state to changed state | Linear Diffs |
| How fast can I get there? | Shortest truthful path to a familiar finished state | Cursor Origin |
| What does it improve? | The same source, raw then treated | CleanShot Studio Mode |
| How does the whole process connect? | One piece of work followed end to end, stages labeled | Notion Ship OS |
| How different is it? | Two runs side by side, same start, honest speed | OpenAI Ultrafast |
| What happens during real work? | Live activity becomes an artifact | Claude Meetings |
| Which capabilities matter? | One distinct outcome per card | Firecrawl Job Tools |

Any structure opens one of three ways: on the finished result, then the path (outcome-first); on the pain (problem-first); or inside the product (guided task). A side-by-side or a chart states its conditions on screen; a metaphor never poses as a measurement.

## Rules for the beats

- **The first three seconds carry it.** Open on the problem in the user's words, the hero moment itself, or the finished result, per the structure. Feeds autoplay muted, so the frame has to read without sound. The mark goes at the end.
- **Three to five beats between the opening and the end card, set by the structure.** Problem-first is setup, turn, payoff. Every beat answers the viewer's question or sets up the answer; one that doesn't is a second point, so cut it or make it its own clip.
- **The hero moment plays at real speed, full frame, and holds.** Speed-ups and cursor zooms around it are fine; the moment itself is the proof. It stays on screen until its decisive text reads at phone size, and every second spent reaching it has to earn its place. A polished cut that spends its time on setup and navigation and rushes the payoff is the common failure.
- **One component per beat.** Each beat is its own composition, so a re-cut moves a block, not a timeline.
- **Timing comes from the voice-over.** Transcribe the recorded VO with word timestamps (HyperFrames' `/media-use`, or faster-whisper with `word_timestamps=True`) and set each beat's start and end from them. Captions come from the same transcript.
- **Sound sits on the same timestamps.** Every music hit and sound effect lands on a transcript timestamp or a beat boundary, never placed by ear after the picture locks. With a track, measure its beats and cut against them. If the audio has no shape with your eyes closed, it isn't done.
- **The end card is the landing page's one action.** Same verb, same URL.

## A worked example

```markdown
One point: Your invoices, written from the hours you already tracked.
Audience: Freelancers who build invoices by hand from a timesheet.
Hero moment: A pasted timesheet becomes six finished invoices in under a second.
Structure: Short path to success, opened problem-first (how fast can I get this month's invoices out?)
Length: 60s  Channels: X, YouTube, PH  Voice: Kokoro af_heart, 1.0x

| # | Start-end | Says | Shows | Product state |
| 0 | 0.0-3.2 | "Every month ends with an hour of invoicing." | A spreadsheet of hand-copied hours, a red cell | none (stock-free still) |
| 1 | 3.2-15.8 | "You paste the month's hours..." | The invoice screen, cursor pasting the timesheet | empty invoice |
| 2 | 15.8-38.0 | "...412 hours, six clients, in under a second." | Invoices filling in, full frame, real speed | fixture: march-timesheet |
| 3 | 38.0-54.5 | "Six invoices, ready to send. Back to work." | The invoice total, the one number held | same |
| end | 54.5-60.0 | "Try it free." | Mark, URL | - |
```
