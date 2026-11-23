#!/usr/bin/env python3
"""PostToolUse hook: tell a long main session to hand off at its next clean break.

Registered in Claude Code and Codex without a tool matcher. Every call re-reads the whole context, so a lead
session at 700k costs several times one at 150k per turn. In one week,
18 main sessions went past 400k.

It reads the session's transcript tail for the last API call's context
(input + cache read + cache write). Past 400k it adds one line to the model's
context, then again at each further 100k, once per threshold per session.
Subagents are skipped: they're sized by their brief, not handed off.

It never blocks: any error exits 0 with no output, since a missed nudge costs
tokens, not correctness.

Test: echo '{"session_id":"t","transcript_path":"<a main .jsonl>"}' | python3 -I context-nudge.py
"""
import json
import os
import sys

FIRST = 400_000
STEP = 100_000
TAIL_BYTES = 2_000_000


def last_context(path, codex):
    with open(path, "rb") as f:
        f.seek(0, os.SEEK_END)
        f.seek(max(0, f.tell() - TAIL_BYTES))
        lines = f.read().decode("utf-8", "ignore").splitlines()
    for line in reversed(lines):
        try:
            event = json.loads(line)
            if codex:
                payload = event.get("payload", {})
                if event.get("type") != "event_msg" or payload.get("type") != "token_count":
                    continue
                # Codex's input_tokens already includes cached input.
                return payload["info"]["last_token_usage"]["input_tokens"]
            usage = event["message"]["usage"]
        except (AttributeError, ValueError, KeyError, TypeError):
            continue
        return (usage.get("input_tokens", 0)
                + usage.get("cache_read_input_tokens", 0)
                + usage.get("cache_creation_input_tokens", 0))
    return 0


def main():
    data = json.load(sys.stdin)
    path = data.get("transcript_path") or ""
    if data.get("agent_id") or "/subagents/" in path or not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as f:
        header = json.loads(f.readline())
    codex = header.get("type") == "session_meta"
    if codex:
        source = header["payload"].get("source")
        if isinstance(source, dict) and "subagent" in source:
            return
    ctx = last_context(path, codex)
    if ctx < FIRST:
        return
    threshold = FIRST + (ctx - FIRST) // STEP * STEP
    state_dir = os.path.expanduser("~/.claude/state/context-nudge")
    if codex:
        codex_home = os.environ.get("CODEX_HOME") or os.path.expanduser("~/.codex")
        state_dir = os.path.join(codex_home, "state", "context-nudge")
    os.makedirs(state_dir, exist_ok=True)
    state = os.path.join(state_dir, str(data.get("session_id", "unknown")))
    try:
        done = int(open(state).read().strip() or 0)
    except (OSError, ValueError):
        done = 0
    if threshold <= done:
        return
    with open(state, "w") as f:
        f.write(str(threshold))
    note = (f"Context is at {ctx // 1000}k tokens, and every call re-reads all of it. "
            "At the next clean break (no agent mid-run, a merge batch landed, a thread "
            "finished), run the skill pause, then hand off by authoring-skills' "
            "references/handing-off.md: in Conductor, start the next workspace yourself "
            "with the handoff as its first message; elsewhere, post it as one copyable "
            "block. Don't stop work mid-step for this.")
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                             "additionalContext": note}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
