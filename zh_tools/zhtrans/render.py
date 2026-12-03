"""Assembly: turn unit documents back into HTML pages.

`render_page()` is the inverse of `extract.extract_page()`.  Rendering with
`use_zh=False` must reproduce the English source exactly; the round-trip test
asserts that, and it is the pipeline's primary safety net.
"""
import os

from . import layout
from . import marking


def render_page(data, use_zh=True):
    """Assemble HTML from a unit document."""
    strings = dict(data["strings"])
    for key, value in (data.get("zh_strings") or {}).items():
        if key in strings:
            strings[key] = value

    out = []
    for part in data["parts"]:
        if part["t"] == "raw":
            out.append(part["h"])
            continue
        for block in part["blocks"]:
            if block["t"] == "raw":
                out.append(block["h"])
            else:
                text = block["zh"] if (use_zh and block.get("zh")) else block["en"]
                out.append(marking.decode(text, block["tags"]))
    return fill_strings("".join(out), strings)


def fill_strings(html, strings):
    def repl(m):
        key = m.group(1)
        if key not in strings:
            raise KeyError("undefined string placeholder %s" % key)
        return strings[key]
    return marking.STRING_PH.sub(repl, html)


def write_page(page, html):
    path = layout.dst_path(page)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return path


def missing_strings(data):
    """@@S keys still lacking a Chinese value."""
    zh = data.get("zh_strings") or {}
    return [k for k in data["strings"] if k not in zh]
