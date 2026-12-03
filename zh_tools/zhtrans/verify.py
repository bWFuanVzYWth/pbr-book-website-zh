"""Verification: does the pipeline preserve the English source exactly?

`roundtrip()` re-renders each page with its English units and compares it to
the file in 4ed/.  Anything other than equality means the extraction lost,
reordered or re-escaped something, and every other guarantee in this package
is void.  This is what makes it safe to run the build on a live translation.

The comparison normalises only whitespace, because the extractor collapses
runs of spaces inside prose and restores the original whitespace around
units verbatim; no markup, attribute or identifier is normalised.
"""
import re

from . import layout
from . import io
from . import extract
from . import render


def normalize(html):
    """Whitespace-insensitive comparison key; markup stays significant."""
    html = re.sub(r"[ \t\r\n]+", " ", html)
    html = re.sub(r">\s+<", "><", html)
    return html.strip()


def roundtrip_page(page):
    """Return (page, equal, detail) for one page."""
    data = extract.build_page(page, keep_existing=False)
    produced = render.render_page(data, use_zh=False)
    expected = io.read_text(layout.src_path(page))
    if normalize(produced) == normalize(expected):
        return page, True, ""
    detail = first_difference(expected, produced)
    return page, False, detail


def first_difference(expected, produced):
    """A short, human-readable description of where two pages diverge."""
    a = normalize(expected)
    b = normalize(produced)
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    lo = max(0, i - 100)
    return ("at offset %d\n  expected: %r\n  produced: %r"
            % (i, a[lo:i + 160], b[lo:i + 160]))


def roundtrip_all(pages=None):
    pages = pages or layout.PAGES
    return [roundtrip_page(page) for page in pages]


def coverage():
    """Per page: how many units and chrome strings are translated."""
    rows = []
    for page in layout.PAGES:
        data = io.load_json(layout.unit_path(page))
        stats = extract.stats(data)
        rows.append({"page": page, **stats})
    return rows
