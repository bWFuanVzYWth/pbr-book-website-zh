from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from linkcheck import check_page
from stage_pages import rewrite_urls


class PagesTests(unittest.TestCase):
    def test_project_path_preserves_external_and_relative_urls(self):
        html = (
            '<link href="/fonts.css"><img src="//example.com/image.jpg">'
            '<a href="next.html#section">Next</a>'
            '<style>body {background: url(/cover.jpg)}</style>'
            "<script>scene = {image: '/4ed/scene.exr'};</script>"
        )
        expected = (
            '<link href="/book/fonts.css"><img src="//example.com/image.jpg">'
            '<a href="next.html#section">Next</a>'
            '<style>body {background: url(/book/cover.jpg)}</style>'
            "<script>scene = {image: '/book/4ed/scene.exr'};</script>"
        )
        self.assertEqual(rewrite_urls(Path("page.html"), html, "/book"), expected)
        self.assertEqual(rewrite_urls(Path("page.html"), html, ""), html)

    def test_dynamic_assets_use_project_path(self):
        for path, content, expected in (
            ("search.js", "const ROOT = '/4ed/';", "const ROOT = '/book/4ed/';"),
            ("jeri.min.js", 't.p="/";', 't.p="/book/";'),
            ("exr.worker.js", '__webpack_require__.p = "/";', '__webpack_require__.p = "/book/";'),
            ("site.webmanifest", '{"src": "/icon.png"}', '{"src": "/book/icon.png"}'),
        ):
            with self.subTest(path=path):
                self.assertEqual(rewrite_urls(Path(path), content, "/book"), expected)

    def test_link_checker_rejects_urls_outside_the_site_path(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            page = root / "page.html"
            page.write_text(
                '<p id="anchor"><a href="/book/page.html#anchor">Good</a>'
                '<a href="/page.html#anchor">Broken</a></p>',
                encoding="utf-8",
            )
            self.assertEqual(list(check_page(page, root, "/book")), [
                ("/page.html#anchor", "outside the site path"),
            ])
