"""Shared helpers for the 4ed-zh translation pipeline.

Everything downstream assumes one thing: the HTML of the source pages is
scanned with a *quote-aware* tag scanner.  PBR's footnote tooltips embed
markup inside `title="…"` (e.g. `title="…<tt>pbrt</tt>…"`), so a naive
`<[^>]*>` regex would split a tag in the middle of an attribute and leak raw
English into the rendered page.  `scan_tags()` below never does that.
"""
import os
import re
import json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "4ed")
DST = os.path.join(ROOT, "4ed-zh")
WORK = os.path.join(ROOT, "zh_tools", "work")

PAGES = [
    "Monte_Carlo_Integration.html",
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html",
    "Monte_Carlo_Integration/Improving_Efficiency.html",
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html",
    "Monte_Carlo_Integration/Transforming_between_Distributions.html",
    "Monte_Carlo_Integration/Further_Reading.html",
    "Monte_Carlo_Integration/Exercises.html",
]


def read(rel):
    with open(os.path.join(SRC, rel), encoding="utf-8") as f:
        return f.read()


def scan_tags(html):
    """Yield (start, end) spans of comments and quote-aware tags."""
    spans = []
    pos = 0
    n = len(html)
    while True:
        lt = html.find("<", pos)
        if lt < 0:
            return spans
        if html.startswith("<!--", lt):
            end = html.find("-->", lt)
            end = n if end < 0 else end + 3
            spans.append((lt, end))
            pos = end
            continue
        i = lt + 1
        quote = None
        while i < n:
            c = html[i]
            if quote:
                if c == quote:
                    quote = None
            elif c in "\"'":
                quote = c
            elif c == ">":
                i += 1
                break
            i += 1
        spans.append((lt, i))
        pos = i


def tokenize(html):
    """Split HTML into a list of ('tag', ...) / ('text', ...) items."""
    items = []
    pos = 0
    for start, end in scan_tags(html):
        if start > pos:
            items.append(("text", html[pos:start]))
        items.append(("tag", html[start:end]))
        pos = end
    if pos < len(html):
        items.append(("text", html[pos:]))
    return items


def find_div_end(s, start):
    """Index just past the </div> closing the <div> that begins at `start`."""
    depth = 0
    for m in re.finditer(r"<div\b|</div\s*>", s[start:]):
        if m.group(0).startswith("</"):
            depth -= 1
            if depth == 0:
                return start + m.end()
        else:
            depth += 1
    raise ValueError("unbalanced div in %r" % s[start:start + 80])


def content_regions(s):
    """(start, end) offsets of the inner HTML of each content column."""
    out = []
    for m in re.finditer(r'<div\b[^>]*class="col-md-10 col-lg-8 pretext-layout-root"', s):
        close = re.compile(r">").search(s, m.end())
        end = find_div_end(s, m.start())
        out.append([close.end(), end - len("</div>")])
    return out


def tag_name(tag):
    m = re.match(r"</?\s*([a-zA-Z][a-zA-Z0-9]*)", tag)
    return m.group(1).lower() if m else ""


def save_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)
