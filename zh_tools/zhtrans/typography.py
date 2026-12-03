"""Chinese typography clean-up, applied to rendered pages only.

Translators write prose; this module normalises the punctuation and spacing a
careful Chinese typesetter would fix, so a whole book does not depend on each
translator's habits:

* western em dashes around a clause become a Chinese double dash (——)
* no space before full-width punctuation, none after an opening one
* no space between two CJK characters

Only text nodes are touched.  Attributes, IDs, MathJax SVGs and code listings
are never rewritten, which is why this runs on the assembled page rather than
on the units.
"""
import re

CJK = r"\u4e00-\u9fff\u3400-\u4dbf"
FULL_PUNCT = "，。；：！？、）」』】》〉…—～·"
OPEN_PUNCT = "（「『【《〈"

TEXT_NODE_RE = re.compile(r">([^<]+)<")
TRAILING_WS_RE = re.compile(
    r"[ \t]+(</p>|</li>|</h[1-6]>|</figcaption>|</span>|</td>|</th>|</div>)")


def fix_text(text):
    """Normalise one text node."""
    if not re.search(r"[%s]" % CJK, text):
        return text

    # an ASCII/entity dash pair used as a parenthetical becomes ——
    text = re.sub(r"&mdash;\s*([^&<]*?)\s*&mdash;", r"——\1——", text)
    text = text.replace("&mdash;", "——")

    text = re.sub(r"\s+([%s])" % FULL_PUNCT, r"\1", text)
    text = re.sub(r"([%s])\s+" % OPEN_PUNCT, r"\1", text)
    text = re.sub(r"([%s])\s+(?=[%s])" % (CJK, CJK), r"\1", text)
    return re.sub(r"[ \t]{2,}", " ", text)


def apply_typography(html):
    """Apply fix_text to every text node of a page body."""
    head, sep, body = html.partition("<body>")
    if not sep:
        return html
    body = TEXT_NODE_RE.sub(lambda m: ">" + fix_text(m.group(1)) + "<", body)
    body = TRAILING_WS_RE.sub(r"\1", body)
    return head + sep + body
