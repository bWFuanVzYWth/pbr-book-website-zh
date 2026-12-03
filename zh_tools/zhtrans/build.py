"""Build steps as importable functions, in dependency order.

Each step is a pure function of the source tree plus the unit files, so the
CLI can run any subset and the tests can call them directly:

    extract_pages()     English page  -> work/<slug>.json   (keeps existing zh)
    translate_strings() chrome/footnotes -> zh_strings
    render_pages()      unit files    -> 4ed-zh/*.html
    ensure_assets()     copy the stylesheet, prune duplicated figures
    postprocess_pages() URLs, lang attribute, English back-link
    apply_typography()  Chinese punctuation and spacing
    write_navigation()  contents.html and index.html
"""
import os

from . import assets
from . import extract
from . import io
from . import layout
from . import postprocess
from . import render
from . import strings
from . import typography


def extract_pages(pages=None, keep_existing=True):
    """Regenerate the unit files from the English source."""
    results = []
    for page in (pages or layout.PAGES):
        data = extract.build_page(page, keep_existing=keep_existing)
        io.save_json(layout.unit_path(page), data)
        results.append((page, extract.stats(data)))
    return results


def translate_strings(pages=None):
    """Fill zh_strings from the chrome/footnote tables."""
    missing = {}
    for page in (pages or layout.PAGES):
        path = layout.unit_path(page)
        data = io.load_json(path)
        page_missing = strings.translate_page_strings(data)
        io.save_json(path, data)
        if page_missing:
            missing[page] = page_missing
    return missing


def render_pages(pages=None):
    """Assemble the Chinese pages."""
    written = []
    for page in (pages or layout.PAGES):
        data = io.load_json(layout.unit_path(page))
        html = render.render_page(data, use_zh=True)
        written.append(render.write_page(page, html))
    return written


def ensure_assets():
    return assets.ensure_assets()


def postprocess_pages(pages=None):
    """Apply URL, language and navigation fixes to the rendered pages."""
    for page in (pages or layout.PAGES):
        path = layout.dst_path(page)
        html = io.read_text(path)
        html = postprocess.postprocess_page(html, page)
        io.write_text(path, html)
    css_path = os.path.join(layout.DST, "pbrstyle.css")
    if os.path.exists(css_path):
        io.write_text(css_path,
                      postprocess.rewrite_css_references(io.read_text(css_path)))
    return True


def apply_typography(pages=None):
    for page in (pages or layout.PAGES):
        path = layout.dst_path(page)
        io.write_text(path, typography.apply_typography(io.read_text(path)))
    return True


def write_navigation():
    """Regenerate contents.html and index.html."""
    from . import navigation
    return navigation.write_all()


def full_build(pages=None):
    """Run every step, then verify the round-trip."""
    from . import verify
    steps = [
        ("extract", lambda: extract_pages(pages)),
        ("strings", lambda: translate_strings(pages)),
        ("render", lambda: render_pages(pages)),
        ("assets", ensure_assets),
        ("postprocess", lambda: postprocess_pages(pages)),
        ("typography", lambda: apply_typography(pages)),
        ("navigation", write_navigation),
    ]
    report = {}
    for name, step in steps:
        report[name] = step()
    report["roundtrip"] = verify.roundtrip_all(pages)
    return report
