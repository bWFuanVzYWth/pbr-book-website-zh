"""Build the 4ed-zh supporting assets.

Figures and opener images are byte-identical to 4ed/, so they are **not**
copied: postprocess.py rewrites those references to /4ed/... instead.  Only
the stylesheet is duplicated, because the Chinese edition adds a CJK font
stack to it.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import SRC, DST

CJK_STACK = ('* {\n  font-family: "Domine", "Noto Serif CJK SC", "Source Han Serif SC",'
             '\n    "Songti SC", "SimSun", "Palatino Linotype", serif;\n}\n')
ORIGINAL_STACK = ('* {\n  font-family: "Domine", "Palatino Linotype", "Book Antiqua",'
                  ' Palatino, serif;\n}\n')
ASSET_EXTS = (".png", ".jpg", ".jpeg", ".svg", ".gif")


def write_css():
    with open(os.path.join(SRC, "pbrstyle.css"), encoding="utf-8") as f:
        css = f.read()
    if ORIGINAL_STACK not in css:
        raise SystemExit("pbrstyle.css font stack changed; update CJK_STACK in site.py")
    css = css.replace(ORIGINAL_STACK, CJK_STACK)
    dst = os.path.join(DST, "pbrstyle.css")
    os.makedirs(DST, exist_ok=True)
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(css)
    print("wrote 4ed-zh/pbrstyle.css")


def prune_duplicates():
    """Remove figure copies that are byte-identical to 4ed/ (they resolve there)."""
    removed = 0
    for root, dirs, files in os.walk(DST):
        for name in files:
            if not name.lower().endswith(ASSET_EXTS):
                continue
            full = os.path.join(root, name)
            rel = os.path.relpath(full, DST)
            orig = os.path.join(SRC, rel)
            if not os.path.exists(orig):
                continue
            if os.path.getsize(full) == os.path.getsize(orig):
                os.remove(full)
                removed += 1
    for root, dirs, files in os.walk(DST, topdown=False):
        if not os.listdir(root) and root != DST:
            os.rmdir(root)
    print("removed %d duplicated assets" % removed)


if __name__ == "__main__":
    write_css()
    prune_duplicates()
