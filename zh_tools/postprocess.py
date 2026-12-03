"""Idempotent page post-processing for 4ed-zh.

Runs after render.py:
  1. point the stylesheet at /4ed-zh/pbrstyle.css
  2. mark the pages as zh-CN
  3. add an "English" link in the navbar back to the original page
  4. rewrite references that 4ed-zh does not contain to /4ed/... —
     this covers links to untranslated chapters *and* figures/opener images,
     which are byte-identical to the originals and therefore not duplicated
"""
import os
import posixpath
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import SRC, DST, PAGES

LINK_RE = re.compile(r'(href|src)="([^"]+)"')
STYLE_URL_RE = re.compile(r"url\((\"|')([^)\"']+)\1\)")
JERI_IMG_RE = re.compile(r"image:\s*'([^']+)'")
SWITCHER = ('<li class="nav-item"><a class="nav-link" href="/4ed/%s" '
            'title="Read this page in English">English</a></li>\n')
CSS_URL_RE = re.compile(r"url\((\"|')([^)\"']+)\1\)")


def exists_in_dst(path):
    return os.path.exists(os.path.join(DST, path.replace("/", os.sep)))


def _fallback(url, base):
    """Return the /4ed/... form of `url` when 4ed-zh does not have it."""
    target, _, frag = url.partition("#")
    if not target:
        return None
    resolved = posixpath.normpath(posixpath.join(base, target)) if base else target
    if exists_in_dst(resolved):
        return None
    return "/4ed/%s%s" % (resolved, ("#" + frag) if frag else "")


def rewrite_links(html, page_rel):
    base = posixpath.dirname(page_rel)

    def repl(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith(("http://", "https://", "mailto:", "#", "data:")):
            return m.group(0)
        if url.startswith("/"):
            if url.startswith("/4ed/"):
                tail = url[len("/4ed/"):]
                if exists_in_dst(tail.split("#")[0].split("?")[0]):
                    return '%s="/4ed-zh/%s"' % (attr, tail)
            return m.group(0)
        new = _fallback(url, base)
        return m.group(0) if new is None else '%s="%s"' % (attr, new)

    html = LINK_RE.sub(repl, html)

    # inline style="background-image: url(...)" and Jeri's image: '…'
    def style_repl(m):
        new = _fallback(m.group(2), base)
        if new is None:
            return m.group(0)
        return "url(%s%s%s)" % (m.group(1), new, m.group(1))

    def jeri_repl(m):
        new = _fallback(m.group(1), base)
        if new is None:
            return m.group(0)
        return "image: '%s'" % new

    html = STYLE_URL_RE.sub(style_repl, html)
    return JERI_IMG_RE.sub(jeri_repl, html)


def rewrite_css_urls(css, css_rel):
    """The stylesheet lives at the site root, so relative URLs resolve there."""
    def repl(m):
        url = m.group(2)
        if url.startswith(("http://", "https://", "data:", "/", "#")):
            return m.group(0)
        rel = posixpath.normpath(posixpath.join(posixpath.dirname(css_rel), url))
        if exists_in_dst(rel):
            return m.group(0)
        return "url(%s/4ed/%s%s)" % (m.group(1), rel, m.group(1))
    return CSS_URL_RE.sub(repl, css)


def main():
    css_path = os.path.join(DST, "pbrstyle.css")
    if os.path.exists(css_path):
        with open(css_path, encoding="utf-8") as f:
            css = f.read()
        new = rewrite_css_urls(css, "pbrstyle.css")
        if new != css:
            with open(css_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(new)
            print("rewrote css url() references")

    for rel in PAGES:
        path = os.path.join(DST, rel)
        with open(path, encoding="utf-8") as f:
            html = f.read()
        html = html.replace('href="/4ed/pbrstyle.css"', 'href="/4ed-zh/pbrstyle.css"')
        html = html.replace('<html lang="en">', '<html lang="zh-CN">', 1)
        if 'title="Read this page in English"' not in html:
            anchor = '    <span class="navbar-text">&nbsp;&nbsp;</span>\n'
            if anchor in html:
                html = html.replace(anchor, anchor + "    " + SWITCHER % rel, 1)
        html = rewrite_links(html, rel)
        # the switcher always points back at the English original
        html = re.sub(r'href="/4ed-zh/([^"]+)" title="Read this page in English"',
                      r'href="/4ed/\1" title="Read this page in English"', html)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("post-processed", rel)


if __name__ == "__main__":
    main()
