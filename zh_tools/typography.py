"""Chinese typography cleanup for the rendered pages.

Only text nodes (content between tags) are touched, so attributes, IDs,
MathJax SVGs and code listings stay byte-identical.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import DST, PAGES

CJK = r"\u4e00-\u9fff\u3400-\u4dbf"
FULL_PUNCT = "，。；：！？、）」』】》〉…—～·"

TEXT_RE = re.compile(r">([^<]+)<")


def fix_text(t):
    if not re.search(r"[%s]" % CJK, t):
        return t
    # em dash pairs -> Chinese double dash
    t = re.sub(r"&mdash;\s*([^&<]*?)\s*&mdash;", r"——\1——", t)
    t = t.replace("&mdash;", "——")
    # no space before full-width punctuation
    t = re.sub(r"\s+([%s])" % FULL_PUNCT, r"\1", t)
    # no space after opening full-width punctuation
    t = re.sub(r"([（「『【《〈])\s+", r"\1", t)
    # no space between two CJK characters
    t = re.sub(r"([%s])\s+(?=[%s])" % (CJK, CJK), r"\1", t)
    # collapse duplicates introduced above
    t = re.sub(r"[ \t]{2,}", " ", t)
    return t


def strip_trailing_ws(html):
    return re.sub(r"[ \t]+(</p>|</li>|</h[1-6]>|</figcaption>|</span>)", r"\1", html)


def main():
    for rel in PAGES:
        path = os.path.join(DST, rel)
        with open(path, encoding="utf-8") as f:
            html = f.read()
        head, sep, body = html.partition("<body>")
        body = TEXT_RE.sub(lambda m: ">" + fix_text(m.group(1)) + "<", body)
        body = strip_trailing_ws(body)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(head + sep + body)
        print("typography", rel)


if __name__ == "__main__":
    main()
