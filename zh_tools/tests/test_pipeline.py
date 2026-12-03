"""Tests for the translation toolchain.

Run from the repository root:

    python -m unittest discover -s zh_tools/tests -t zh_tools

The tests target the parts that silently corrupt output when they break:
tag scanning, attribute parsing with nested markup, and the round-trip.
"""
import os
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS not in sys.path:
    sys.path.insert(0, TOOLS)

from zhtrans import htmlscan as hs          # noqa: E402
from zhtrans import marking                 # noqa: E402
from zhtrans import verify                  # noqa: E402
from zhtrans import validate                # noqa: E402
from zhtrans import layout                  # noqa: E402
from zhtrans import importer, io, postprocess, strings  # noqa: E402


class TestScanTags(unittest.TestCase):
    def test_markup_inside_attribute_is_one_tag(self):
        html = '<button title="see <tt>pbrt</tt> for details">x</button>'
        tags = [html[a:b] for a, b in hs.scan_tags(html)]
        self.assertEqual(tags[0], '<button title="see <tt>pbrt</tt> for details">')
        self.assertEqual(tags[1], "</button>")

    def test_nested_quotes_in_attribute(self):
        # The inner <a href="…"> reopens and closes the quote, but it is
        # inside the button's tag, so the whole thing is still one tag.
        html = '<button title="see <a href="x.html">x</a> now">y</button>'
        tags = [html[a:b] for a, b in hs.scan_tags(html)]
        self.assertEqual(len(tags), 2)
        self.assertEqual(tags[0],
                         '<button title="see <a href="x.html">x</a> now">')
        self.assertEqual(tags[1], "</button>")

    def test_comment_is_one_span(self):
        html = "a<!-- x > y -->b"
        spans = hs.scan_tags(html)
        self.assertEqual(html[spans[0][0]:spans[0][1]], "<!-- x > y -->")


class TestAttributes(unittest.TestCase):
    def test_attr_value_with_nested_markup(self):
        tag = '<button title="see <tt>pbrt</tt> and <a href="x">y</a>">'
        self.assertEqual(hs.get_attr(tag, "title"),
                         'see <tt>pbrt</tt> and <a href="x">y</a>')

    def test_replace_attr_is_lossless(self):
        tag = '<button class="b" title="see <tt>pbrt</tt>">'
        replaced = hs.tag_with_attr(tag, "title", "PLACEHOLDER")
        self.assertEqual(replaced, '<button class="b" title="PLACEHOLDER">')

    def test_roundtrip_identity(self):
        tag = '<a href="a.html" title="x <b>y</b>">'
        value = hs.get_attr(tag, "title")
        self.assertEqual(hs.tag_with_attr(tag, "title", value), tag)

    def test_missing_attribute(self):
        self.assertIsNone(hs.get_attr('<a href="x">', "title"))
        self.assertIsNone(hs.tag_with_attr('<a href="x">', "title", "y"))


class TestMarking(unittest.TestCase):
    def test_svg_becomes_one_placeholder(self):
        marked, tags = marking.mark('<p>a<svg><title>x</title></svg>b</p>')
        self.assertEqual(marked, '<p>a{0}b</p>')
        self.assertEqual(len(tags), 1)

    def test_decode_is_inverse_of_mark(self):
        html = '<p>a<svg>x</svg>b <em>c</em></p>'
        marked, tags = marking.mark(html)
        self.assertEqual(marking.decode(marked, tags), html)

    def test_plain_text_keeps_text_of_inline_payloads(self):
        # A placeholder is transparent for word counting: an inline <tt>…</tt>
        # contributes its text, so the heuristic sees the same words a reader
        # would.  Only scripts are blanked.
        marked, tags = marking.mark('<p>a<svg><title>x</title></svg>b</p>')
        self.assertEqual(marking.plain_text(marked, tags), "<p>axb</p>")

    def test_plain_text_blanks_scripts(self):
        marked, tags = marking.mark('<p>a<script>var x = 1;</script>b</p>')
        self.assertEqual(marking.plain_text(marked, tags), "<p>a b</p>")


class TestValidation(unittest.TestCase):
    def test_rejects_translation_of_an_inline_fragment_name(self):
        en = '<p>See <span class="fragmentname">Generate <tt>Ray</tt> sample</span>.</p>'
        zh = '<p>参见 <span class="fragmentname">生成 <tt>Ray</tt> 样本</span>。</p>'
        errors, _ = validate.validate(en, zh, [], {})
        self.assertIn("inline fragment name changed", errors)

    tags = ["<svg>x</svg>"]

    def test_accepts_faithful_translation(self):
        en = "<p>See {0}.</p>"
        zh = "<p>参见 {0}。</p>"
        errors, _warnings = validate.validate(en, zh, self.tags, {"S1"})
        self.assertEqual(errors, [])

    def test_rejects_dropped_placeholder(self):
        en = "<p>See {0}.</p>"
        zh = "<p>参见。</p>"
        errors, _ = validate.validate(en, zh, self.tags, {"S1"})
        self.assertTrue(any("dropped" in e for e in errors))

    def test_rejects_changed_structure(self):
        en = "<p>See {0}.</p>"
        zh = "<div>参见 {0}。</div>"
        errors, _ = validate.validate(en, zh, self.tags, {"S1"})
        self.assertTrue(any("element count" in e for e in errors))

    def test_accepts_reordered_inline_elements(self):
        # Chinese word order can move sibling inline elements.
        en = '<p>see <a href="x">the docs</a> and <tt>Foo()</tt></p>'
        zh = "<p>请参见 <tt>Foo()</tt>，详见 <a href=\"x\">文档</a></p>"
        errors, _ = validate.validate(en, zh, [], set())
        self.assertEqual(errors, [])

    def test_rejects_unbalanced_tags(self):
        # Dropping a close tag changes the element counts, which is caught.
        en = "<p><em>x</em></p>"
        zh = "<p><em>x</p>"
        errors, _ = validate.validate(en, zh, [], set())
        self.assertTrue(any("count" in e for e in errors))

    def test_rejects_crossed_tags_with_matching_counts(self):
        en = "<p><em><i>x</i></em></p>"
        zh = "<p><em><i>x</em></i></p>"
        errors, _ = validate.validate(en, zh, [], set())
        self.assertTrue(any("nesting" in e for e in errors))

    def test_rejects_changed_link_target(self):
        en = '<p><a href="#source">x</a></p>'
        zh = '<p><a href="#changed">x</a></p>'
        errors, _ = validate.validate(en, zh, [], set())
        self.assertTrue(any("attributes" in e for e in errors))

    def test_accepts_html_shorthand_fragments(self):
        # A unit is a fragment: HTML lets <li>/<p> end implicitly, and a list's
        # closing </ul> lands in the last item's unit.  Counts match, so this
        # must be accepted even though naive nesting analysis would object.
        en = "<li> <tt>base</tt>: header files. </ul>"
        zh = "<li> <tt>base</tt>：头文件。 </ul>"
        errors, _ = validate.validate(en, zh, [], set())
        self.assertEqual(errors, [])

    def test_rejects_unknown_string_ref(self):
        en = "<p>See {0}.</p>"
        zh = "<p>参见 {0} @@S9@@。</p>"
        errors, _ = validate.validate(en, zh, self.tags, {"S1"})
        self.assertTrue(any("string refs" in e for e in errors))

    def test_rejects_empty(self):
        errors, _ = validate.validate("<p>x</p>", "   ", [], set())
        self.assertEqual(errors, ["empty translation"])

    def test_code_identifiers_do_not_trigger_warnings(self):
        en = "<p>Call <tt>SampleDiscrete()</tt> {0}.</p>"
        zh = "<p>调用 <tt>SampleDiscrete()</tt> {0}。</p>"
        errors, warnings = validate.validate(en, zh, self.tags, set())
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_accepts_reordered_placeholders(self):
        # Chinese word order legitimately moves formulas around; the
        # placeholder *set* must match, not their order.
        en = "<p>the sphere {0} around {1} scaled by {2}</p>"
        zh = "<p>围绕 {1} 的球面 {0} 再乘以 {2}</p>"
        errors, _ = validate.validate(en, zh, ["a", "b", "c"], set())
        self.assertEqual(errors, [])

    def test_rejects_duplicated_placeholder(self):
        # A formula appearing twice where the source has it once means the
        # translator duplicated markup; the set check cannot see that, so
        # counts are compared too.
        en = "<p>see {0}</p>"
        zh = "<p>见 {0}{0}</p>"
        errors, _ = validate.validate(en, zh, ["a"], set())
        self.assertTrue(any("count" in e or "duplicated" in e for e in errors))

    def test_leftover_english_is_a_warning(self):
        en = "<p>hello world there</p>"
        zh = "<p>hello world there</p>"
        errors, warnings = validate.validate(en, zh, [], set())
        self.assertEqual(errors, [])
        self.assertTrue(warnings)


class TestFootnotes(unittest.TestCase):
    def test_matches_wrapped_source_without_changing_inline_markup(self):
        en = ("Both steps use &omega;<sub>i</sub> instead of\n    "
              "&omega;<sub>i</sub><sup>(k)</sup> to improve the smoothness of the interpolation.")
        self.assertEqual(strings.lookup(en),
                         "为了使插值更加平滑，这两步都用 &omega;<sub>i</sub> 代替 &omega;<sub>i</sub><sup>(k)</sup>。")

    def test_translates_footnote_with_intact_embedded_formulae(self):
        svg = [f"<svg><title>{i}</title></svg>" for i in range(4)]
        en = ("Note that these are coefficients to the equation %s and not "
              "%s, %s, and %s plane coefficients.") % tuple(svg)
        zh = strings.lookup(en)
        self.assertEqual(zh, "这些是方程 %s 的系数，与平面系数 %s、%s 和 %s 含义不同。" % tuple(svg))


class TestPageStrings(unittest.TestCase):
    def test_derives_navigation_labels_from_chapter_and_section_titles(self):
        self.assertEqual(strings.lookup("Sampling and Reconstruction / Halton Sampler"),
                         "采样与重建 / Halton 采样器")
        self.assertEqual(strings.lookup("(Previous: Sobol&rsquo; Samplers)"),
                         "（上一页：Sobol 采样器）")


class TestIO(unittest.TestCase):
    def test_keeps_previous_file_when_replacement_fails(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "translation.json"
            io.save_json(path, {"unit": "旧译"})
            with patch.object(io.os, "replace", side_effect=OSError("destination unavailable")):
                with self.assertRaises(OSError):
                    io.save_json(path, {"unit": "新译"})
            self.assertEqual(io.load_json(path), {"unit": "旧译"})
            self.assertEqual(list(path.parent.iterdir()), [path])


class TestImport(unittest.TestCase):
    def test_incomplete_chunk_does_not_write_accepted_units(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "p13.zh.json"
            io.save_json(path, {"proceed-u1": "<h2>1.4 如何阅读本书</h2>"})
            with patch.object(importer, "apply_units") as apply_units:
                report = importer.import_chunks([path])
        apply_units.assert_not_called()
        entry = report["Introduction/How_to_Proceed_through_This_Book.html"]
        self.assertEqual(entry["applied"], 0)
        self.assertIn(("proceed-u2", "error", "missing from chunk p13"),
                      entry["problems"])


class TestPostprocess(unittest.TestCase):
    def test_new_pages_link_to_each_other_before_the_first_write(self):
        html = '<a href="Later.html#example">1</a><a href="Unavailable.html">2</a>'
        with patch.object(postprocess, "exists_in_dst", return_value=False):
            rendered = postprocess.rewrite_references(
                html, "Chapter/First.html", {"Chapter/Later.html"})
        self.assertIn('href="Later.html#example"', rendered)
        self.assertIn('href="/4ed/Chapter/Unavailable.html"', rendered)

    def test_anchor_alias_applies_to_relative_and_root_relative_links(self):
        target = "Radiometry,_Spectra,_and_Color/Color.html"
        old = "#sec:rgb-color-spaces"
        new = "#sec:standard-color-spaces"
        html = ('<a href="../{0}{1}">1</a><a href="/4ed/{0}{1}">2</a>'
                '<a href="Other.html{1}">3</a>').format(target, old)
        with patch.object(postprocess, "exists_in_dst", return_value=True):
            rendered = postprocess.rewrite_references(html, "Cameras_and_Film/Film_and_Imaging.html")
        self.assertIn('href="../%s%s"' % (target, new), rendered)
        self.assertIn('href="/4ed-zh/%s%s"' % (target, new), rendered)
        self.assertIn('href="Other.html%s"' % old, rendered)


@unittest.skipUnless(os.path.isdir(layout.SRC), "English source not present")
class TestRoundTrip(unittest.TestCase):
    def test_source_contents_covers_registered_book_pages(self):
        pages = set(layout.book_pages())
        self.assertTrue(set(layout.PAGES).issubset(pages))
        self.assertIn("Index_of_Identifiers.html", pages)
        for page in pages:
            self.assertTrue(os.path.isfile(layout.src_path(page)), page)

    def test_every_page_round_trips(self):
        for page, ok, detail in verify.roundtrip_all():
            with self.subTest(page=page):
                self.assertTrue(ok, detail)

    def test_normalize_ignores_whitespace_only(self):
        self.assertEqual(verify.normalize("<p>a  b</p>"), verify.normalize("<p>a b</p>"))
        self.assertNotEqual(verify.normalize("<p>a</p>"), verify.normalize("<div>a</div>"))


if __name__ == "__main__":
    unittest.main()
