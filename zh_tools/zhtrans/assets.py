"""Site assets: the chapter figures and the Chinese stylesheet.

The book's figures are byte-identical to 4ed/, so the Chinese edition does
not duplicate them: postprocess.py resolves those references to /4ed/…
Instead, this module maintains the two files 4ed-zh genuinely needs:

* pbrstyle.css, the book stylesheet with a CJK font stack; and
* any asset that is *not* identical to the English original (none today, but
  the check is here so a future localized figure is not silently dropped).
"""
import filecmp
import os
import shutil

from . import layout

ORIGINAL_FONT_STACK = (
    '* {\n  font-family: "Domine", "Palatino Linotype", "Book Antiqua",'
    ' Palatino, serif;\n}\n')
CJK_FONT_STACK = (
    '* {\n  font-family: "Domine", "Noto Serif CJK SC", "Source Han Serif SC",'
    '\n    "Songti SC", "SimSun", "Palatino Linotype", serif;\n}\n')
ASSET_EXTENSIONS = (".png", ".jpg", ".jpeg", ".svg", ".gif", ".webp")


def write_stylesheet():
    """Write 4ed-zh/pbrstyle.css with a CJK font stack prepended."""
    src = os.path.join(layout.SRC, "pbrstyle.css")
    with open(src, encoding="utf-8") as f:
        css = f.read()
    if ORIGINAL_FONT_STACK not in css:
        raise SystemExit(
            "pbrstyle.css font stack changed upstream; update "
            "ORIGINAL_FONT_STACK/CJK_FONT_STACK in zhtrans/assets.py")
    css = css.replace(ORIGINAL_FONT_STACK, CJK_FONT_STACK)
    os.makedirs(layout.DST, exist_ok=True)
    with open(os.path.join(layout.DST, "pbrstyle.css"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write(css)
    return os.path.join(layout.DST, "pbrstyle.css")


def sync_localized_assets():
    """Copy assets that differ from 4ed/ (none currently) and prune stale ones.

    Figures identical to the original are deliberately *not* copied; the
    post-processor rewrites their references to /4ed/… so the repository does
    not carry a second copy of the book's images.
    """
    copied = []
    for root, _dirs, files in os.walk(layout.DST):
        for name in files:
            if not name.lower().endswith(ASSET_EXTENSIONS):
                continue
            full = os.path.join(root, name)
            rel = os.path.relpath(full, layout.DST)
            original = os.path.join(layout.SRC, rel)
            if not os.path.exists(original):
                continue
            if filecmp.cmp(full, original, shallow=False):
                os.remove(full)
                copied.append(("pruned", rel))
    for root, dirs, files in os.walk(layout.DST, topdown=False):
        if not os.listdir(root) and root != layout.DST:
            os.rmdir(root)
    return copied


def ensure_assets():
    write_stylesheet()
    return sync_localized_assets()
