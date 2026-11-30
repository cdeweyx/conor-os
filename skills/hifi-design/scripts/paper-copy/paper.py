"""Minimal Paper MCP client over plain HTTP (127.0.0.1:29979/mcp, streamable HTTP + SSE).

Usage as a module:  from paper import call;  call("get_basic_info", {"fileId": ...})
Usage as a CLI:     python3 -I paper.py <tool> '<json args>'   (prints text content)

Every response is scanned for "too large"; call() raises TooLarge when the warning shows,
so the caller can stop (rule: stop if the NEW file trips the size limit).
"""
import json
import sys
import urllib.request

URL = "http://127.0.0.1:29979/mcp"
import os
OLD = os.environ.get("PAPER_READONLY_FILE", "")  # a read-only, over-limit source file: its warning is expected
_sid = None
_id = 0


class TooLarge(Exception):
    pass


def _post(payload):
    global _sid
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if _sid:
        h["mcp-session-id"] = _sid
    req = urllib.request.Request(URL, data=json.dumps(payload).encode(), headers=h, method="POST")
    with urllib.request.urlopen(req, timeout=600) as r:
        sid = r.headers.get("mcp-session-id")
        if sid:
            _sid = sid
        body = r.read().decode()
    if not body.strip():
        return None
    msgs = []
    for line in body.splitlines():
        if line.startswith("data:"):
            msgs.append(json.loads(line[5:].strip()))
    if not msgs and body.strip().startswith("{"):
        msgs = [json.loads(body)]
    for m in msgs:
        if m.get("id") == payload.get("id"):
            return m
    return msgs[-1] if msgs else None


def _init():
    global _id
    _id += 1
    _post({"jsonrpc": "2.0", "id": _id, "method": "initialize",
           "params": {"protocolVersion": "2025-06-18", "capabilities": {},
                      "clientInfo": {"name": "final-move", "version": "1"}}})
    _post({"jsonrpc": "2.0", "method": "notifications/initialized"})


def call(tool, args=None, raw=False, check_large=True):
    """Call a tool; return the joined text content (or the raw result dict)."""
    global _id
    if _sid is None:
        _init()
    _id += 1
    m = _post({"jsonrpc": "2.0", "id": _id, "method": "tools/call",
               "params": {"name": tool, "arguments": args or {}}})
    if m is None:
        raise RuntimeError(f"{tool}: empty response")
    if "error" in m:
        raise RuntimeError(f"{tool}: {m['error']}")
    res = m["result"]
    text = "\n".join(c.get("text", "") for c in res.get("content", []) if c.get("type") == "text")
    if check_large and "too large" in text.lower() and not (OLD and OLD in text[:400]):
        raise TooLarge(f"{tool}: {text[:2000]}")
    if res.get("isError"):
        raise RuntimeError(f"{tool} isError: {text[:2000]}")
    return res if raw else text


if __name__ == "__main__":
    print(call(sys.argv[1], json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}, check_large=False))
