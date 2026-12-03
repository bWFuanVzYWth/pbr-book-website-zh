"""Round-trip check: rendering the English work file must reproduce the source."""
import difflib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import SRC, WORK, PAGES, read, load_json
from render import render_page


def norm(s):
    s = re.sub(r"[ \t\r\n]+", " ", s)
    s = re.sub(r">\s+<", "><", s)
    return s.strip()


def main():
    bad = 0
    for rel in PAGES:
        slug = rel.replace("/", "__").replace(".html", "")
        data = load_json(os.path.join(WORK, slug + ".json"))
        got = norm(render_page(data, use_zh=False))
        want = norm(read(rel))
        if got == want:
            print("OK   ", rel)
            continue
        bad += 1
        print("DIFF ", rel, len(got), len(want))
        a = want.split("><")
        b = got.split("><")
        n = 0
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
            if tag == "equal":
                continue
            n += 1
            if n > 5:
                break
            print("  [%s]" % tag)
            print("   want:", " ".join(a[i1:i2])[:300])
            print("   got :", " ".join(b[j1:j2])[:300])
    print("pages with diff:", bad)
    return bad == 0


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
