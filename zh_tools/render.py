"""Reassemble the Chinese pages from the work files.

For every translatable unit the Chinese text ("zh") replaces the English
("en"): {n} placeholders are replaced by their tag payload and @@S<k>@@ by
the translated string table.  Raw parts are copied verbatim, so all IDs,
hrefs, MathJax SVGs and code listings are preserved exactly.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import WORK, DST, PAGES, load_json

PH = re.compile(r"\{(\d+)\}")


def fill(marked, tags):
    def repl(m):
        i = int(m.group(1))
        if i >= len(tags):
            raise KeyError("missing tag %d in unit" % i)
        return tags[i]
    return PH.sub(repl, marked)


def fill_strings(html, strings):
    return re.sub(r"@@(S\d+)@@", lambda m: strings[m.group(1)], html)


def render_page(data, zh_strings=None, use_zh=True):
    strings = dict(data["strings"])
    if zh_strings:
        for key, val in zh_strings.items():
            if key in strings:
                strings[key] = val
    out = []
    for part in data["parts"]:
        if part["t"] == "raw":
            out.append(part["h"])
            continue
        for b in part["blocks"]:
            if b["t"] == "raw":
                out.append(b["h"])
            else:
                text = b["zh"] if (use_zh and b.get("zh")) else b["en"]
                out.append(fill(text, b["tags"]))
    return fill_strings("".join(out), strings)


def main():
    for rel in PAGES:
        slug = rel.replace("/", "__").replace(".html", "")
        data = load_json(os.path.join(WORK, slug + ".json"))
        html = render_page(data, data.get("zh_strings"))
        target = os.path.join(DST, rel)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("wrote", os.path.relpath(target), len(html))


if __name__ == "__main__":
    main()
