"""Split the English PBR chapter 2 into translatable pieces.

For every page we write zh_tools/work/<slug>.json:

  {
    "page":  "Monte_Carlo_Integration/Monte_Carlo_Basics.html",
    "parts": [ {"t": "raw",    "h": <verbatim html>},
               {"t": "region", "blocks": [block, ...]}, ... ],
    "strings":   {"S0": "Monte Carlo: Basics", ...},
    "zh_strings": {"S0": "蒙特卡洛：基础", ...}
  }

block := {"t": "raw",  "h": <verbatim html>}
       | {"t": "unit", "id": "basics-u12", "en": <marked html>,
          "zh": "", "tags": [...]}

"marked html" keeps the document tags but replaces

  * MathJax <svg>…</svg> runs, footnote <button>…</button> runs, nested
    <script>/<style> and comments by {n} placeholders (payload "tags"),
  * attribute strings and page chrome text by @@S<k>@@ placeholders.

render.py splices everything back, so a translator only ever sees prose plus
placeholders.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import (SRC, WORK, PAGES, read, content_regions, tokenize,
                       find_div_end, save_json, tag_name)

OPAQUE_CLASSES = ("fragmentcode", "fragmentname", "displaymath")
BLOCKS = "p|h1|h2|h3|h4|h5|h6|li|figcaption|ol|ul|div"
BLOCK_OPEN = re.compile(r"<(%s)\b" % BLOCKS, re.I)
BLOCK_CLOSE = re.compile(r"</(%s)\s*>" % BLOCKS, re.I)
ATTR_TARGETS = ("title", "placeholder", "aria-label", "alt")
PAGE_KEYS = {
    "Monte_Carlo_Integration.html": "ch2",
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html": "basics",
    "Monte_Carlo_Integration/Improving_Efficiency.html": "eff",
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html": "invert",
    "Monte_Carlo_Integration/Transforming_between_Distributions.html": "trans",
    "Monte_Carlo_Integration/Further_Reading.html": "reading",
    "Monte_Carlo_Integration/Exercises.html": "exerc",
}


def collapse(t):
    return re.sub(r"[ \t\r\n]+", " ", t)


class Store:
    def __init__(self):
        self.strings = {}
        self.rev = {}

    def placeholder(self, text):
        text = text.strip()
        if text not in self.rev:
            key = "S%d" % len(self.strings)
            self.strings[key] = text
            self.rev[text] = key
        return "@@%s@@" % self.rev[text]


def _attr_re(name):
    return re.compile(r'\b%s="([^"]*)"' % name)


def blank_attrs(html, store):
    """Replace translatable attribute values by placeholders, tag by tag."""
    from zh_common import scan_tags

    def fix_tag(tag):
        if tag.startswith("</") or tag.startswith("<!--"):
            return tag
        for name in ATTR_TARGETS:
            pattern = re.compile(r'\b%s="([^"]*)"' % name)

            def repl(m):
                value = m.group(1)
                if not re.search(r"[A-Za-z]{2,}",
                                 re.sub(r"<[^>]*>|&#?\w+;", " ", value)):
                    return m.group(0)
                return '%s="%s"' % (name, store.placeholder(value))

            tag = pattern.sub(repl, tag)
        return tag

    out = []
    pos = 0
    for start, end in scan_tags(html):
        out.append(html[pos:start])
        out.append(fix_tag(html[start:end]))
        pos = end
    out.append(html[pos:])
    return "".join(out)


def blank_jeri_titles(html, store):
    return re.sub(r"title: '([^']*)'",
                  lambda m: "title: '%s'" % store.placeholder(m.group(1)), html)


def blank_text_nodes(html, store):
    """Replace chrome text (outside tags/scripts) by placeholders."""
    out = []
    pos = 0
    skip = False
    for start, end in __import__("zh_common").scan_tags(html):
        chunk = html[pos:start]
        if not skip:
            out.append(transform(chunk, store))
        else:
            out.append(chunk)
        tok = html[start:end]
        out.append(tok)
        name = tag_name(tok)
        if name in ("script", "style") and not tok.startswith("</"):
            skip = True
        elif name in ("script", "style") and tok.startswith("</"):
            skip = False
        pos = end
    chunk = html[pos:]
    out.append(chunk if skip else transform(chunk, store))
    return "".join(out)


def transform(chunk, store):
    if not chunk.strip():
        return chunk
    if not re.search(r"[A-Za-z]{2,}", re.sub(r"&#?\w+;", " ", chunk)):
        return chunk
    lead = chunk[:len(chunk) - len(chunk.lstrip())]
    trail = chunk[len(chunk.rstrip()):]
    return lead + store.placeholder(chunk.strip()) + trail


def mark(chunk):
    """Turn a prose chunk into (marked_html, tags)."""
    toks = []
    out = []

    def push(html):
        toks.append(html)
        out.append("{%d}" % (len(toks) - 1))

    items = tokenize(chunk)
    i = 0
    while i < len(items):
        kind, val = items[i]
        if kind == "text":
            out.append(val)
            i += 1
            continue
        name = tag_name(val)
        if val.startswith("<!--"):
            push(val)
            i += 1
            continue
        if name in ("svg", "button", "script", "style"):
            depth = 0
            buf = []
            while i < len(items):
                k2, v2 = items[i]
                buf.append(v2)
                if k2 == "tag":
                    n2 = tag_name(v2)
                    if n2 == name and not v2.startswith("</"):
                        depth += 1
                    elif n2 == name and v2.startswith("</"):
                        depth -= 1
                        if depth == 0:
                            i += 1
                            break
                i += 1
            push("".join(buf))
            continue
        out.append(val)
        i += 1
    return collapse("".join(out)).strip(), toks


def plain_of(marked, tags):
    def repl(m):
        tok = tags[int(m.group(1))]
        if tag_name(tok) in ("script", "style"):
            return " "
        return re.sub(r"<[^>]*>", "", tok)
    t = re.sub(r"\{(\d+)\}", repl, marked)
    return re.sub(r"@@S\d+@@", " ", t)


def has_prose(text):
    return re.search(r"[A-Za-z]{2,}", re.sub(r"<[^>]*>", " ", text)) is not None


def split_region(inner, next_id):
    blocks = []
    pos = 0
    for m in re.finditer(r"<div\b[^>]*>", inner):
        if m.start() < pos:
            continue
        mc = re.search(r'class="([^"]*)"', m.group(0))
        if not mc or not any(c in mc.group(1).split() for c in OPAQUE_CLASSES):
            continue
        end = find_div_end(inner, m.start())
        if inner[pos:m.start()].strip():
            blocks.extend(split_prose(inner[pos:m.start()]))
        blocks.append({"t": "raw", "h": inner[m.start():end]})
        pos = end
    if inner[pos:].strip():
        blocks.extend(split_prose(inner[pos:]))
    for b in blocks:
        if b["t"] == "unit":
            b["id"] = "%s-u%d" % (next_id[1], next_id[0])
            next_id[0] += 1
    return blocks


def split_prose(chunk):
    units = []
    cur = []

    def flush():
        nonlocal cur
        html = "".join(cur)
        cur = []
        if not html:
            return
        m = re.match(r"(\s*)(.*?)(\s*)$", html, re.S)
        lead, core, trail = m.group(1), m.group(2), m.group(3)
        if lead:
            units.append({"t": "raw", "h": lead})
        if core:
            marked, tags = mark(core)
            if not has_prose(plain_of(marked, tags)):
                units.append({"t": "raw", "h": core})
            else:
                units.append({"t": "unit", "h": marked, "en": marked,
                              "zh": "", "tags": tags})
        if trail:
            units.append({"t": "raw", "h": trail})

    for kind, val in tokenize(chunk):
        if kind == "text":
            cur.append(val)
            continue
        low = val.lower()
        if BLOCK_CLOSE.match(low):
            cur.append(val)
            flush()
            continue
        if BLOCK_OPEN.match(low):
            flush()
            cur.append(val)
            continue
        cur.append(val)
    flush()
    return units


def build_page(rel):
    html = read(rel)
    regions = content_regions(html)

    store = Store()
    next_id = [1, PAGE_KEYS[rel]]
    parts = []
    prev = 0
    for start, end in regions:
        parts.append({"t": "raw", "h": html[prev:start]})
        parts.append({"t": "region", "start": start, "end": end})
        prev = end
    parts.append({"t": "raw", "h": html[prev:]})

    for part in parts:
        if part["t"] == "raw":
            part["h"] = blank_jeri_titles(blank_attrs(part["h"], store), store)
            continue
        seg = html[part["start"]:part["end"]]
        seg = blank_jeri_titles(blank_attrs(seg, store), store)
        part["blocks"] = split_region(seg, next_id)
        del part["start"], part["end"]

    for part in parts:
        if part["t"] == "raw":
            part["h"] = blank_text_nodes(part["h"], store)

    return {"page": rel, "parts": parts, "strings": store.strings,
            "zh_strings": {}}


def main():
    grand = 0
    for rel in PAGES:
        data = build_page(rel)
        slug = rel.replace("/", "__").replace(".html", "")
        path = os.path.join(WORK, slug + ".json")
        # keep translations from a previous build if the units are unchanged
        old = {}
        if os.path.exists(path):
            try:
                prev = __import__("zh_common").load_json(path)
                for part in prev.get("parts", []):
                    if part["t"] != "region":
                        continue
                    for b in part["blocks"]:
                        if b["t"] == "unit":
                            old[b["id"]] = b.get("zh", "")
            except Exception:
                old = {}
        kept = 0
        for part in data["parts"]:
            if part["t"] != "region":
                continue
            for b in part["blocks"]:
                if b["t"] == "unit":
                    z = old.get(b["id"], "")
                    if z:
                        b["zh"] = z
                        kept += 1
        save_json(path, data)
        units = [b for p in data["parts"] if p["t"] == "region"
                 for b in p["blocks"] if b["t"] == "unit"]
        words = sum(len(plain_of(b["h"], b["tags"]).split()) for b in units)
        grand += words
        print("%-58s units=%3d words=%5d strings=%3d kept=%3d"
              % (rel, len(units), words, len(data["strings"]), kept))
    print("total words:", grand)


if __name__ == "__main__":
    main()
