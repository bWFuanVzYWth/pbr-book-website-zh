"""HTML scanning primitives.

Three things in this book's markup defeat naive regular expressions, and all
three are load-bearing for a faithful translation:

1. **Markup inside attribute values.**  Footnote bodies live in
   `title="…<tt>pbrt</tt>…"` and contain `<a href="…">`.  A `[^>]*` tag matcher
   cuts the tag in half mid-attribute, and a `"([^"]*)"` value matcher stops at
   the first inner quote.  Both leak raw English into the rendered page.

2. **Nested quotes re-entering.**  Inside such an attribute a `"` closes the
   *inner* tag's attribute, not the outer one.  Quotes therefore only count
   once nesting depth returns to zero.

3. **Object replacement characters.**  Nothing here, but worth stating: the
   reader assumes UTF-8 and the book uses U+FFFD nowhere, so a stray one means
   we mangled a byte range.

`scan_tags()` and `attr_spans()` are the only sanctioned ways to walk markup;
everything else in the package calls them.
"""
import re

NAME_RE = re.compile(r"([A-Za-z_:][-A-Za-z0-9_:.]*)")


def scan_tags(html):
    """Yield (start, end) spans of every comment and tag, quote-aware."""
    spans = []
    pos = 0
    n = len(html)
    while True:
        lt = html.find("<", pos)
        if lt < 0:
            return spans
        if html.startswith("<!--", lt):
            end = html.find("-->", lt)
            end = n if end < 0 else end + 3
            spans.append((lt, end))
            pos = end
            continue
        i = lt + 1
        quote = None
        while i < n:
            c = html[i]
            if quote:
                if c == quote:
                    quote = None
            elif c in "\"'":
                quote = c
            elif c == ">":
                i += 1
                break
            i += 1
        spans.append((lt, i))
        pos = i


def tokenize(html):
    """Split HTML into [('tag', text) | ('text', text)] items."""
    items = []
    pos = 0
    for start, end in scan_tags(html):
        if start > pos:
            items.append(("text", html[pos:start]))
        items.append(("tag", html[start:end]))
        pos = end
    if pos < len(html):
        items.append(("text", html[pos:]))
    return items


def tag_name(tag):
    """Lowercase element name of a tag, or '' for comments."""
    m = re.match(r"</?\s*([a-zA-Z][a-zA-Z0-9]*)", tag)
    return m.group(1).lower() if m else ""


def is_close(tag):
    return tag.startswith("</")


def is_comment(tag):
    return tag.startswith("<!--")


# --------------------------------------------------------------------------
# attributes
# --------------------------------------------------------------------------

def _read_value(body, i):
    """Read one attribute value at `i`.

    Returns (value_start, value_end, next_index); the span excludes quotes.
    Inner `<…>` raises the nesting depth so nested markup stays whole."""
    n = len(body)
    while i < n and body[i] in " \t\r\n":
        i += 1
    if i < n and body[i] in "\"'":
        quote = body[i]
        start = i + 1
        i = start
        depth = 0
        while i < n:
            c = body[i]
            if c == "<":
                depth += 1
            elif c == ">" and depth > 0:
                depth -= 1
            elif c == quote and depth == 0:
                return start, i, i + 1
            i += 1
        return start, n, n
    start = i
    while i < n and body[i] not in " \t\r\n>":
        i += 1
    return start, i, i


def attr_spans(tag):
    """Return {lowercase name: (start, end)} offsets of values within `tag`."""
    if tag.startswith("</") or tag.startswith("<!") or tag.startswith("<?"):
        return {}
    body = tag[1:]
    out = {}
    i = 0
    n = len(body)
    while i < n:
        while i < n and body[i] in " \t\r\n/":
            i += 1
        m = NAME_RE.match(body, i)
        if not m:
            break
        name = m.group(1).lower()
        i = m.end()
        while i < n and body[i] in " \t\r\n":
            i += 1
        if i >= n or body[i] != "=":
            continue
        start, end, i = _read_value(body, i + 1)
        out.setdefault(name, (start + 1, end + 1))    # +1 skips the leading "<"
    return out


def get_attr(tag, name):
    span = attr_spans(tag).get(name.lower())
    return None if span is None else tag[span[0]:span[1]]


def tag_with_attr(tag, name, value):
    """Return `tag` with one attribute value replaced; formatting preserved."""
    span = attr_spans(tag).get(name.lower())
    if span is None:
        return None
    return tag[:span[0]] + value + tag[span[1]:]


# --------------------------------------------------------------------------
# nesting helpers
# --------------------------------------------------------------------------

DIV_RE = re.compile(r"<div\b|</div\s*>")


def find_div_end(html, start):
    """Index just past the </div> that closes the <div> at `start`."""
    depth = 0
    for m in DIV_RE.finditer(html, start):
        if m.group(0).startswith("</"):
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
    raise ValueError("unbalanced <div> at %r" % html[start:start + 80])


def find_element_end(html, start, name):
    """Index just past the matching close tag of the element at `start`."""
    pattern = re.compile(r"<%s\b|</%s\s*>" % (name, name))
    depth = 0
    for m in pattern.finditer(html, start):
        if m.group(0).startswith("</"):
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
    raise ValueError("unbalanced <%s> at %r" % (name, html[start:start + 80]))


CONTENT_COLUMN_RE = re.compile(
    r'<div\b[^>]*class="col-md-10 col-lg-8 pretext-layout-root"')


def content_regions(html):
    """(start, end) offsets of the inner HTML of each content column."""
    out = []
    for m in CONTENT_COLUMN_RE.finditer(html):
        close = html.index(">", m.end() - 1) + 1
        end = find_div_end(html, m.start())
        out.append([close, end - len("</div>")])
    return out
