"""Build steps as importable functions, in dependency order.

Each step is a pure function of the source tree plus the unit files, so the
CLI can run any subset and the tests can call them directly:

    extract_pages()     English page  -> work/<slug>.json   (keeps existing zh)
    translate_strings() chrome/footnotes -> zh_strings
    ensure_assets()     copy the stylesheet, prune duplicated figures
    render_pages()      assemble, localize and publish 4ed-zh/*.html
    write_navigation()  contents.html and index.html
"""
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


def render_pages(pages=None, *, finalize=False):
    """Assemble the Chinese pages."""
    pages = pages or layout.PAGES
    planned_pages = set(pages) | {"contents.html", "index.html"}
    written = []
    for page in pages:
        data = io.load_json(layout.unit_path(page))
        html = render.render_page(data, use_zh=True)
        if finalize:
            html = postprocess.postprocess_page(html, page, planned_pages)
            html = typography.apply_typography(html)
        written.append(render.write_page(page, html))
    return written


def ensure_assets():
    return assets.ensure_assets()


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
        ("assets", ensure_assets),
        ("render", lambda: render_pages(pages, finalize=True)),
        ("navigation", write_navigation),
    ]
    report = {}
    for name, step in steps:
        report[name] = step()
    report["roundtrip"] = verify.roundtrip_all(pages)
    return report
