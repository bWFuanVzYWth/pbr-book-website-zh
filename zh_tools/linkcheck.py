"""Check local links, assets and HTML anchors in the generated site."""
import argparse
from functools import lru_cache
from html import unescape
from pathlib import Path
import sys
from urllib.parse import unquote, urljoin, urlsplit

from stage_pages import normalize_base_path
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


def check_page(page, root=ROOT, base_path=""):
    source = base_path + "/" + page.relative_to(root).as_posix()
    html = page.read_text(encoding="utf-8")
    urls = {url for _, url in postprocess.LINK_RE.findall(html)}
    urls.update(url for _, url in postprocess.STYLE_URL_RE.findall(html))
    urls.update(postprocess.JERI_IMAGE_RE.findall(html))
    for url in sorted(urls):
        target = urlsplit(urljoin(source, unescape(url)))
        if target.scheme or target.netloc:
            continue
        if target.path != base_path and not target.path.startswith(base_path + "/"):
            yield url, "outside the site path"
            continue
        path = root / unquote(target.path[len(base_path):].lstrip("/"))
        if path.is_dir():
            path /= "index.html"
        if not path.is_file():
            yield url, "missing file"
        elif target.fragment and path.suffix == ".html":
            if unquote(target.fragment) not in anchors(path):
                yield url, "missing anchor"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, help="check a staged site at this path")
    parser.add_argument("--base-path", default="", type=normalize_base_path)
    args = parser.parse_args()
    root = args.root or ROOT
    pages = sorted((root / "4ed-zh").rglob("*.html"))
    if not pages:
        print("No generated pages. Run zh_tools/run.py build first.")
        return 1
    if args.root:
        pages.extend(root / name for name in ("index.html", "404.html"))
    bad = 0
    for page in pages:
        for url, detail in check_page(page, root, args.base_path):
            print("BROKEN", page.relative_to(root), "->", url, detail)
            bad += 1
    print("checked %d pages, broken links: %d" % (len(pages), bad))
    return int(bad > 0)


if __name__ == "__main__":
    sys.exit(main())
