"""Copy the fourth edition and its shared assets into a Pages artifact."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess

from zhtrans.layout import REPO_ROOT


SITE_DIRS = ("4ed", "4ed-zh", "fontawesome-free-5.15.3-web", "pretext")
ROOT_ASSET_TYPES = {
    ".css", ".ico", ".jpg", ".js", ".map", ".mem", ".png",
    ".svg", ".ttf", ".webmanifest", ".xml",
}
ROOT_ASSET_NAMES = {"404.html", "LICENSE.txt"}
PAGES_SIZE_LIMIT = 1_000_000_000

# The book embeds assets as HTML attributes, CSS URLs and Jeri image URLs.
# A protocol-relative URL beginning with // is already independent of the site.
ROOT_URL = re.compile(
    r'''(\b(?:src|href)\s*=\s*["']|["']src["']\s*:\s*["']|'''
    r'''\burl\(\s*["']?|\bimage:\s*["']|\bimport\s*\(\s*["'])/(?!/)'''
)
JERI_PUBLIC_PATH = re.compile(r'(\b[\w$]+\.p\s*=\s*")/(")')
JERI_BUNDLES = {"jeri.js", "jeri.min.js", "exr.worker.js"}
LANDING = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="refresh" content="0; url=4ed-zh/contents.html">
  <title>基于物理的渲染（第 4 版）</title>
</head>
<body>
  <p><a href="4ed-zh/contents.html">阅读中文版</a></p>
  <p><a href="4ed/contents.html" lang="en">Read the original English edition</a></p>
</body>
</html>
"""


def normalize_base_path(value):
    """Accept the project path reported by configure-pages or an empty path."""
    if value and not re.fullmatch(r"/(?:[\w.-]+/)*[\w.-]+/?|/", value, re.ASCII):
        raise argparse.ArgumentTypeError("expected a site path such as /pbr-book-website-zh")
    if any(part in {".", ".."} for part in value.split("/")):
        raise argparse.ArgumentTypeError("site path cannot contain . or .. segments")
    return value.rstrip("/")


def tracked_site_paths(root):
    output = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    for name in output.decode("utf-8").split("\0"):
        if not name:
            continue
        path = Path(name)
        if path.parts[0] in SITE_DIRS or (
            len(path.parts) == 1
            and (path.suffix in ROOT_ASSET_TYPES or path.name in ROOT_ASSET_NAMES)
        ):
            yield path


def rewrite_urls(path, content, base_path):
    if path == Path("404.html"):
        content = content.replace('href="/3ed-2018/pbrstyle.css"', 'href="/4ed/pbrstyle.css"')
    if path.suffix in {".html", ".css", ".xml", ".webmanifest"}:
        return ROOT_URL.sub(lambda m: m[1] + base_path + "/", content)
    if path == Path("search.js"):
        return content.replace("const ROOT = '/4ed/';", f"const ROOT = '{base_path}/4ed/';")
    if str(path) in JERI_BUNDLES:
        return JERI_PUBLIC_PATH.sub(lambda m: m[1] + base_path + "/" + m[2], content)
    return content


def stage_site(root, destination, base_path):
    paths = list(tracked_site_paths(root))
    size = sum((root / path).stat().st_size for path in paths)
    if size > PAGES_SIZE_LIMIT:
        raise ValueError(f"Site files total {size:,} bytes, above the 1 GB Pages limit")
    if destination.exists() and any(destination.iterdir()):
        raise ValueError(f"Destination is not empty: {destination}")
    destination.mkdir(parents=True, exist_ok=True)

    for path in paths:
        source = root / path
        target = destination / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix in {".html", ".css", ".xml", ".webmanifest"} or (
            str(path) in JERI_BUNDLES | {"search.js"}
        ):
            content = rewrite_urls(path, source.read_text(encoding="utf-8"), base_path)
            target.write_text(content, encoding="utf-8", newline="\n")
        else:
            shutil.copyfile(source, target)
    (destination / "index.html").write_text(LANDING, encoding="utf-8", newline="\n")
    print(f"Staged {len(paths) + 1} files ({size / 1_000_000:.1f} MB before URL rewriting)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--base-path", default="", type=normalize_base_path)
    args = parser.parse_args()
    try:
        stage_site(Path(REPO_ROOT), args.destination, args.base_path)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
