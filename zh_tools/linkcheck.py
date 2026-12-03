"""Check local links, assets and HTML anchors in the generated site."""
from functools import lru_cache
from html import unescape
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit

from zhtrans import htmlscan, layout, postprocess

ROOT = Path(layout.REPO_ROOT)


@lru_cache(maxsize=None)
def anchors(path):
    html = path.read_text(encoding="utf-8")
    return {
        unescape(value)
        for kind, tag in htmlscan.tokenize(html)
        if kind == "tag"
        for attr in ("id", "name")
        if (value := htmlscan.get_attr(tag, attr)) is not None
    }


def check_page(page):
    source = page.relative_to(ROOT).as_posix()
    html = page.read_text(encoding="utf-8")
    urls = {url for _, url in postprocess.LINK_RE.findall(html)}
    urls.update(url for _, url in postprocess.STYLE_URL_RE.findall(html))
    urls.update(postprocess.JERI_IMAGE_RE.findall(html))
    for url in sorted(urls):
        target = urlsplit(urljoin("/" + source, unescape(url)))
        if target.scheme or target.netloc:
            continue
        path = ROOT / unquote(target.path.lstrip("/"))
        if path.is_dir():
            path /= "index.html"
        if not path.is_file():
            yield url, "missing file"
        elif target.fragment and path.suffix == ".html":
            if unquote(target.fragment) not in anchors(path):
                yield url, "missing anchor"


def main():
    pages = sorted(Path(layout.DST).rglob("*.html"))
    if not pages:
        print("No generated pages. Run zh_tools/run.py build first.")
        return 1
    bad = 0
    for page in pages:
        for url, detail in check_page(page):
            print("BROKEN", page.relative_to(ROOT), "->", url, detail)
            bad += 1
    print("checked %d pages, broken links: %d" % (len(pages), bad))
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main())
