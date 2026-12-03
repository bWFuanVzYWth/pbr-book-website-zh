"""Marked-text encoding: the placeholder scheme translators see.

A translatable unit is a run of HTML whose *translatable* parts are prose.
Everything that must survive verbatim is replaced by a placeholder:

    {n}          -> unit["tags"][n]     MathJax <svg>, footnote <button>,
                                        nested <script>/<style>, comments
    @@S<k>@@     -> page["strings"][k]  attribute values, page chrome

The document tags themselves (`<p>`, `<em>`, `<a href>`, `<tt>`) stay literal
so a translator can see and keep the inline structure, and so a reviewer can
diff a translation against the original.

`decode()` is the inverse and asserts that no placeholder is lost or invented;
the round-trip test in tests/ relies on that.
"""
import re

from . import htmlscan as hs

PH = re.compile(r"\{(\d+)\}")
STRING_PH = re.compile(r"@@(S\d+)@@")

# Elements copied through as one opaque placeholder: their contents are code
# or math, never prose.
OPAQUE_ELEMENTS = ("svg", "button", "script", "style")

# Block elements that end a translation unit.  Table cells are included so
# each `<td>` becomes its own unit: cell text is prose and needs translating.
UNIT_BLOCKS = ("p|h1|h2|h3|h4|h5|h6|li|figcaption|ol|ul|div"
               "|table|thead|tbody|tr|th|td")
BLOCK_OPEN = re.compile(r"<(%s)\b" % UNIT_BLOCKS, re.I)
BLOCK_CLOSE = re.compile(r"</(%s)\s*>" % UNIT_BLOCKS, re.I)

# div classes whose whole body is opaque (code listings, display math, and the
# fragment names that label them).
OPAQUE_DIV_CLASSES = ("fragmentcode", "fragmentname", "displaymath")


def collapse_ws(text):
    return re.sub(r"[ \t\r\n]+", " ", text)


def mark(chunk):
    """Encode a prose chunk as (marked_text, tags)."""
    tags = []
    out = []

    def push(html):
        tags.append(html)
        out.append("{%d}" % (len(tags) - 1))

    items = hs.tokenize(chunk)
    i = 0
    while i < len(items):
        kind, val = items[i]
        if kind == "text":
            out.append(val)
            i += 1
            continue
        name = hs.tag_name(val)
        if hs.is_comment(val) or name in OPAQUE_ELEMENTS:
            if hs.is_comment(val):
                push(val)
                i += 1
                continue
            end_index, html = _take_element(items, i, name)
            push(html)
            i = end_index
            continue
        out.append(val)
        i += 1
    return collapse_ws("".join(out)).strip(), tags


def _take_element(items, i, name):
    """Consume a whole element from `items` starting at i; return (i, html)."""
    depth = 0
    buf = []
    while i < len(items):
        kind, val = items[i]
        buf.append(val)
        if kind == "tag":
            n2 = hs.tag_name(val)
            if n2 == name and not hs.is_close(val):
                depth += 1
            elif n2 == name and hs.is_close(val):
                depth -= 1
                if depth == 0:
                    i += 1
                    break
        i += 1
    return i, "".join(buf)


def decode(marked, tags):
    """Splice placeholder payloads back in."""
    def repl(m):
        i = int(m.group(1))
        if i >= len(tags):
            raise KeyError("missing tag %d" % i)
        return tags[i]
    return PH.sub(repl, marked)


def encode_placeholders(marked):
    """Set of placeholder indices used by a marked string."""
    return sorted({int(m.group(1)) for m in PH.finditer(marked)})


def plain_text(marked, tags):
    """Rendered text of a marked string, for word counts and heuristics."""
    def repl(m):
        tag = tags[int(m.group(1))]
        if hs.tag_name(tag) in ("script", "style"):
            return " "
        return re.sub(r"<[^>]*>", "", tag)
    text = PH.sub(repl, marked)
    return STRING_PH.sub(" ", text)


def has_prose(text):
    return re.search(r"[A-Za-z]{2,}", re.sub(r"<[^>]*>", " ", text)) is not None
