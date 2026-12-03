"""Post-processing of rendered pages: URLs and language metadata.

Four rewrites, all idempotent:

1. stylesheet -> /4ed-zh/pbrstyle.css (the Chinese edition adds a CJK stack)
2. <html lang> -> zh-CN
3. an "English" navbar link back to the original page
4. every reference 4ed-zh does not contain -> /4ed/...

(4) is what lets the Chinese edition ship without duplicating the book's
figures: they are byte-identical to 4ed/, so they are simply resolved there.
It also covers references to chapters that are not translated yet.
"""
import os
import posixpath
import re

from . import layout

LINK_RE = re.compile(r'(href|src)="([^"]+)"')
STYLE_URL_RE = re.compile(r"url\((\"|')([^)\"']+)\1\)")
JERI_IMAGE_RE = re.compile(r"image:\s*'([^']+)'")
CSS_URL_RE = re.compile(r"url\((\"|')([^)\"']+)\1\)")
SWITCHER = ('<li class="nav-item"><a class="nav-link" href="/4ed/%s" '
            'title="Read this page in English">English</a></li>\n')

CSS_HREF_FROM = 'href="/4ed/pbrstyle.css"'
CSS_HREF_TO = 'href="/4ed-zh/pbrstyle.css"'
LANG_FROM = '<html lang="en">'
LANG_TO = '<html lang="zh-CN">'
SWITCHER_ANCHOR = '    <span class="navbar-text">&nbsp;&nbsp;</span>\n'

# Corrections for English cross-references whose destination page is wrong.
SOURCE_LINK_FIXES = {
    "Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html": {
        "Further_Reading.html#cite:DisneyMoana":
            "../Processing_the_Scene_Description/Further_Reading.html#cite:DisneyMoana",
    },
    "Shapes/Triangle_Meshes.html": {
        "../Shapes/Exercises.html#ex:shapes-exercise-quadrics":
            "../Shapes/Exercises.html",
    },
}

# Misspelled or outdated fragments recur in links from different chapters.
TARGET_ANCHOR_FIXES = {
    ("Textures_and_Materials.html", "chap:materials"): "chap:texture",
    ("Textures_and_Materials/Material_Interface_and_Implementations.html", "sec:material-implementations"):
        "MaterialImplementations",
    ("Textures_and_Materials/Material_Interface_and_Implementations.html", "sec:dielectric-material"):
        "x1-DielectricMaterial",
    ("Geometry_and_Transformations/Spherical_Geometry.html", "sec:spherical-parameterizations"):
        "sec:equi-area-sphere",
    ("Geometry_and_Transformations/Spherical_Geometry.html", "sec:octahedral-vector"):
        "x3-OctahedralEncoding",
    ("Radiometry,_Spectra,_and_Color/Color.html", "sec:rgb-color-spaces"):
        "sec:standard-color-spaces",
    ("Cameras_and_Film/Film_and_Imaging.html", "sec:film-sensors"):
        "sec:sampling-sensor-response",
    ("Cameras_and_Film/Film_and_Imaging.html", "sec:white-balance"):
        "x2-ChromaticAdaptationandWhiteBalance",
    ("Shapes/Managing_Rounding_Error.html", "sec:ray-quadric-precision"):
        "x5-Reprojection:Quadrics",
    ("Shapes/Managing_Rounding_Error.html", "sec:bounding-intersection-error"):
        "sec:fp-effect-of-xforms",
    ("Processing_the_Scene_Description/Managing_the_Scene_Description.html", "sec:graphics-state"):
        "TrackingGraphicsState",
}


def exists_in_dst(rel_path):
    return os.path.exists(os.path.join(layout.DST, rel_path.replace("/", os.sep)))


def _fallback(url, base, available):
    """Return the /4ed/… form of `url`, or None if 4ed-zh already has it."""
    target, _, frag = url.partition("#")
    if not target:
        return None
    resolved = posixpath.normpath(posixpath.join(base, target)) if base else target
    if available(resolved):
        return None
    return "/4ed/%s%s" % (resolved, ("#" + frag) if frag else "")


def _fix_anchor(url, page, base):
    target, sep, frag = url.partition("#")
    if not sep:
        return url
    if target.startswith(("/4ed/", "/4ed-zh/")):
        resolved = target.split("/", 2)[2]
    elif target.startswith("/"):
        return url
    else:
        resolved = posixpath.normpath(posixpath.join(base, target)) if target else page
    fixed = TARGET_ANCHOR_FIXES.get((resolved.split("?", 1)[0], frag), frag)
    return target + sep + fixed


def rewrite_references(html, page, planned_pages=()):
    """Point every reference 4ed-zh lacks at the English original."""
    base = posixpath.dirname(page)
    corrections = SOURCE_LINK_FIXES.get(page, {})

    def available(target):
        path = target.split("?", 1)[0]
        return path in planned_pages or exists_in_dst(path)

    def link_repl(m):
        attr, url = m.group(1), m.group(2)
        url = corrections.get(url, url)
        if url.startswith(("http://", "https://", "mailto:", "data:")):
            return m.group(0)
        url = _fix_anchor(url, page, base)
        if url.startswith("#"):
            return '%s="%s"' % (attr, url)
        if url.startswith("/"):
            if url.startswith("/4ed/"):
                tail = url[len("/4ed/"):]
                if available(tail.split("#", 1)[0]):
                    return '%s="/4ed-zh/%s"' % (attr, tail)
            return '%s="%s"' % (attr, url)
        fallback = _fallback(url, base, available)
        return '%s="%s"' % (attr, fallback if fallback is not None else url)

    def style_repl(m):
        fallback = _fallback(m.group(2), base, available)
        if fallback is None:
            return m.group(0)
        return "url(%s%s%s)" % (m.group(1), fallback, m.group(1))

    def jeri_repl(m):
        fallback = _fallback(m.group(1), base, available)
        if fallback is None:
            return m.group(0)
        return "image: '%s'" % fallback

    html = LINK_RE.sub(link_repl, html)
    html = STYLE_URL_RE.sub(style_repl, html)
    return JERI_IMAGE_RE.sub(jeri_repl, html)


def rewrite_css_references(css):
    """The stylesheet lives at the site root, so its url()s resolve there."""
    def repl(m):
        url = m.group(2)
        if url.startswith(("http://", "https://", "data:", "/", "#")):
            return m.group(0)
        rel = posixpath.normpath(url)
        if exists_in_dst(rel):
            return m.group(0)
        return "url(%s/4ed/%s%s)" % (m.group(1), rel, m.group(1))
    return CSS_URL_RE.sub(repl, css)


def add_language_link(html, page):
    if 'title="Read this page in English"' in html:
        return html
    if SWITCHER_ANCHOR in html:
        return html.replace(SWITCHER_ANCHOR,
                            SWITCHER_ANCHOR + "    " + SWITCHER % page, 1)
    return html


def postprocess_page(html, page, planned_pages=()):
    html = html.replace(CSS_HREF_FROM, CSS_HREF_TO)
    html = html.replace(LANG_FROM, LANG_TO, 1)
    html = add_language_link(html, page)
    html = rewrite_references(html, page, planned_pages)
    # the language link always points at the English original, never at a
    # same-page reference the rewrite above might have redirected
    return re.sub(r'href="/4ed-zh/([^"]+)" title="Read this page in English"',
                  r'href="/4ed/\1" title="Read this page in English"', html)
