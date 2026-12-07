"""Turn Paper's get_jsx output into write_html HTML, so a board can move between Paper files.

Run: python3 -I jsx2html.py <in.jsx> <out-dir>
Writes <out-dir>/full.html and one file per top-level child (part-0.html, part-1.html, ...).
Handles style={{...}} objects, camelCase SVG attributes and JSX text whitespace.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

src = Path(sys.argv[1]).read_text()
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
src = src.strip()
if src.startswith("("):
    src = src[1:]
if src.endswith(")"):
    src = src[:-1]

VENDOR = {"MozOsxFontSmoothing": "-moz-osx-font-smoothing", "WebkitFontSmoothing": "-webkit-font-smoothing",
          "WebkitBackdropFilter": "-webkit-backdrop-filter"}


def kebab(k):
    return VENDOR.get(k) or re.sub(r"[A-Z]", lambda m: "-" + m.group().lower(), k)


def style_obj(body):
    # body: key: 'value', key: 500, ...  (values never contain unescaped single quotes)
    parts = re.findall(r"(\w+):\s*('(?:[^'\\]|\\.)*'|[-\d.]+)", body)
    css = []
    for k, v in parts:
        v = v[1:-1] if v.startswith("'") else v
        v = v.replace('"', "'")
        css.append(f"{kebab(k)}: {v}")
    return 'style="' + "; ".join(css) + '"'


html = re.sub(r"style=\{\{(.*?)\}\}", lambda m: style_obj(m.group(1)), src, flags=re.S)
SVG_ATTRS = ["strokeWidth", "strokeLinecap", "strokeLinejoin", "fillRule", "clipRule", "strokeMiterlimit",
             "strokeDasharray", "stopColor", "fillOpacity", "strokeOpacity"]
for a in SVG_ATTRS:
    html = html.replace(f" {a}=", f" {kebab(a)}=")
html = re.sub(r"<(div|span)((?:[^<>])*?)\s*/>", r"<\1\2></\1>", html)
html = re.sub(r"\{(-?[\d.]+)\}", r'"\1"', html)  # attr={12} -> "12"


# collapse JSX text whitespace: text between > and < that spans lines
def fix_text(m):
    t = m.group(1)
    if "\n" not in t:
        return m.group(0)
    raw = t.split("\n")
    # Paper's get_jsx puts each text run on its own line, indented two past the closing tag. Strip exactly
    # that indent, so a run's own leading or trailing spaces ("Born ", " and ") survive; plain JSX
    # whitespace rules would drop them, and whiteSpace: pre text then loses its word gaps.
    if len(raw) >= 3 and not raw[0].strip() and not raw[-1].strip():
        ind = len(raw[-1]) + 2
        kept = [ln[ind:] if not ln[:ind].strip() else ln.lstrip() for ln in raw[1:-1]]
        kept = [ln for ln in kept if ln]
        return ">" + " ".join(kept) + "<"
    lines = []
    for i, ln in enumerate(raw):  # JSX rule: whitespace touching a tag on the same line stays
        if i > 0:
            ln = ln.lstrip()
        if i < len(raw) - 1:
            ln = ln.rstrip()
        if ln.strip():
            lines.append(ln)
    joined = " ".join(lines)
    return ">" + joined + "<"


html = re.sub(r">([^<>]*)<", fix_text, html)
# JSX string literals ({' '}, {'    '} before an indented code line, {"…"}) become their text; only
# {' '} was handled once, and a four-space indent came through as literal braces.
html = re.sub(r"\{'([^'{}<>]*)'\}", lambda m: m.group(1), html)
html = re.sub(r'\{"([^"{}<>]*)"\}', lambda m: m.group(1), html)
(out / "full.html").write_text(html)


class Top(HTMLParser):
    VOID = {"img", "br", "hr", "input", "path", "circle", "rect", "line", "polyline", "polygon", "ellipse", "stop"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.depth = 0; self.starts = []

    def handle_starttag(self, tag, attrs):
        if self.depth == 1:
            self.starts.append(self.getpos())
        if tag not in self.VOID:
            self.depth += 1

    def handle_startendtag(self, tag, attrs):
        if self.depth == 1:
            self.starts.append(self.getpos())

    def handle_endtag(self, tag):
        if tag not in self.VOID:
            self.depth -= 1


p = Top(); p.feed(html)
lines = html.split("\n")
offs = [0]
for ln in lines:
    offs.append(offs[-1] + len(ln) + 1)
idx = [offs[l - 1] + c for l, c in p.starts]
close_root = html.rfind("</div>")
bounds = idx + [close_root]
for i in range(len(idx)):
    part = html[bounds[i]:bounds[i + 1]].strip()
    (out / f"part-{i}.html").write_text(part)
    print(i, len(part), part[:120].replace("\n", " "))
