"""Splitting an English page into translation units.

Output document (zhtools/work/<slug>.json):

    {
      "page": "Preface.html",
      "parts": [ {"t": "raw",    "h": "<verbatim html>"},
                 {"t": "region", "blocks": [block, ...]} ],
      "strings":    {"S0": "Preface"},          # chrome/attribute text, English
      "zh_strings": {"S0": "前言"}               # same keys, Chinese
    }

    block := {"t": "raw",  "h": "<verbatim html>"}
           | {"t": "unit", "id": "pref-u3", "en": "<marked>", "zh": "",
              "tags": ["<svg …>", ...]}

Only `zh` and `zh_strings` are ever written by a translator; the rest is
regenerated from the English source.  Rebuilding keeps existing translations
by unit id, so editing the source or the page list never loses work.
"""
import os
import re

from . import htmlscan as hs
from . import layout
from . import marking

# Attributes whose text is prose and therefore translatable.  Note that
# `title` is where the footnote bodies live, nested markup and all.
TRANSLATABLE_ATTRS = ("title", "placeholder", "aria-label", "alt")


class StringStore:
    """Deduplicated table of non-prose strings (chrome, attributes)."""

    def __init__(self):
        self.strings = {}
        self._rev = {}

    def placeholder(self, text):
        text = text.strip()
        if text not in self._rev:
            key = "S%d" % len(self.strings)
            self.strings[key] = text
            self._rev[text] = key
        return "@@%s@@" % self._rev[text]

    def known(self, key):
        return key in self.strings


def blank_attributes(html, store):
    """Replace prose attribute values with @@S@@ placeholders."""
    def fix_tag(tag):
        if tag.startswith("</") or tag.startswith("<!") or hs.is_comment(tag):
            return tag
        for name in TRANSLATABLE_ATTRS:
            spans = hs.attr_spans(tag)
            if name not in spans:
                continue
            start, end = spans[name]
            value = tag[start:end]
            if not re.search(r"[A-Za-z]{2,}", re.sub(r"<[^>]*>|&#?\w+;", " ", value)):
                continue
            tag = hs.tag_with_attr(tag, name, store.placeholder(value))
        return tag

    out = []
    pos = 0
    for start, end in hs.scan_tags(html):
        out.append(html[pos:start])
        out.append(fix_tag(html[start:end]))
        pos = end
    out.append(html[pos:])
    return "".join(out)


def blank_jeri_titles(html, store):
    """Jeri viewer captions live in an inline script: title: '…'."""
    return re.sub(r"title: '([^']*)'",
                  lambda m: "title: '%s'" % store.placeholder(m.group(1)), html)


def blank_chrome_text(html, store):
    """Replace text nodes outside content columns with @@S@@ placeholders."""
    out = []
    pos = 0
    skip = False
    for start, end in hs.scan_tags(html):
        chunk = html[pos:start]
        out.append(chunk if skip else _blank_text(chunk, store))
        tag = html[start:end]
        out.append(tag)
        name = hs.tag_name(tag)
        if name in ("script", "style"):
            skip = not hs.is_close(tag)
        pos = end
    chunk = html[pos:]
    out.append(chunk if skip else _blank_text(chunk, store))
    return "".join(out)


def _blank_text(chunk, store):
    if not chunk.strip():
        return chunk
    if not re.search(r"[A-Za-z]{2,}", re.sub(r"&#?\w+;", " ", chunk)):
        return chunk
    lead = chunk[:len(chunk) - len(chunk.lstrip())]
    trail = chunk[len(chunk.rstrip()):]
    return lead + store.placeholder(chunk.strip()) + trail


def split_region(inner, next_id):
    """Split one content column into raw blocks and translatable units."""
    blocks = []
    pos = 0
    for m in re.finditer(r"<div\b[^>]*>", inner):
        if m.start() < pos:
            continue
        cls = hs.get_attr(m.group(0), "class") or ""
        if not any(c in cls.split() for c in marking.OPAQUE_DIV_CLASSES):
            continue
        end = hs.find_div_end(inner, m.start())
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
    """Split prose HTML at block boundaries into units."""
    units = []
    current = []

    def flush():
        html = "".join(current)
        current.clear()
        if not html:
            return
        m = re.match(r"(\s*)(.*?)(\s*)$", html, re.S)
        lead, core, trail = m.group(1), m.group(2), m.group(3)
        if lead:
            units.append({"t": "raw", "h": lead})
        if core:
            marked, tags = marking.mark(core)
            if marking.has_prose(marking.plain_text(marked, tags)):
                units.append({"t": "unit", "h": marked, "en": marked,
                              "zh": "", "tags": tags})
            else:
                units.append({"t": "raw", "h": core})
        if trail:
            units.append({"t": "raw", "h": trail})

    for kind, val in hs.tokenize(chunk):
        if kind == "text":
            current.append(val)
            continue
        if marking.BLOCK_CLOSE.match(val):
            current.append(val)
            flush()
            continue
        if marking.BLOCK_OPEN.match(val):
            flush()
            current.append(val)
            continue
        current.append(val)
    flush()
    return units


def extract_page(page):
    """Parse one English page into the unit document."""
    with open(layout.src_path(page), encoding="utf-8") as f:
        html = f.read()

    store = StringStore()
    regions = hs.content_regions(html)
    next_id = [1, layout.PAGE_KEYS[page]]

    parts = []
    pos = 0
    for start, end in regions:
        parts.append({"t": "raw", "h": html[pos:start]})
        parts.append({"t": "region", "start": start, "end": end})
        pos = end
    parts.append({"t": "raw", "h": html[pos:]})

    for part in parts:
        if part["t"] == "raw":
            part["h"] = blank_jeri_titles(blank_attributes(part["h"], store), store)
            continue
        seg = html[part["start"]:part["end"]]
        seg = blank_jeri_titles(blank_attributes(seg, store), store)
        part["blocks"] = split_region(seg, next_id)
        del part["start"], part["end"]

    for part in parts:
        if part["t"] == "raw":
            part["h"] = blank_chrome_text(part["h"], store)

    return {"page": page, "parts": parts, "strings": store.strings,
            "zh_strings": {}}


def previous_translation(page):
    """Load (unit id -> zh, strings -> zh) from an existing unit file."""
    path = layout.unit_path(page)
    if not os.path.exists(path):
        return {}, {}, {}
    import json
    with open(path, encoding="utf-8") as f:
        prev = json.load(f)
    units = {}
    for part in prev.get("parts", []):
        if part["t"] != "region":
            continue
        for b in part["blocks"]:
            if b["t"] == "unit" and b.get("zh"):
                units[b["id"]] = b["zh"]
    previous_strings = prev.get("strings", {})
    zh_strings = {k: v for k, v in (prev.get("zh_strings") or {}).items()
                  if k in previous_strings}
    return units, previous_strings, zh_strings


def build_page(page, keep_existing=True):
    """Extract a page, carrying over translations whose units are unchanged."""
    data = extract_page(page)
    if not keep_existing:
        return data
    units, prev_strings, zh_strings = previous_translation(page)
    for part in data["parts"]:
        if part["t"] != "region":
            continue
        for block in part["blocks"]:
            if block["t"] == "unit" and block["id"] in units:
                block["zh"] = units[block["id"]]
    # Only keep a chrome string if its English source is byte-identical:
    # otherwise the translation refers to text that has since changed.
    data["zh_strings"] = {
        key: zh for key, zh in zh_strings.items()
        if key in data["strings"] and data["strings"][key] == prev_strings.get(key)
    }
    return data


def iter_units(data):
    for part in data["parts"]:
        if part["t"] != "region":
            continue
        for block in part["blocks"]:
            if block["t"] == "unit":
                yield block


def stats(data):
    units = list(iter_units(data))
    return {
        "units": len(units),
        "words": sum(len(re.sub(r"\{\d+\}", " ", u["en"]).split()) for u in units),
        "translated": sum(1 for u in units if u.get("zh")),
        "strings": len(data["strings"]),
        "zh_strings": len(data.get("zh_strings") or {}),
    }
