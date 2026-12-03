"""Validation of a translation against its English source.

A translation is only accepted if it cannot damage the page:

* the sequence of element names (open/close) must be unchanged, so tags stay
  balanced and no element is invented or dropped;
* the set of `{n}` placeholders must be unchanged, so no formula, footnote or
  code listing is lost or duplicated;
* no `@@S@@` reference may be introduced that the page does not define;
* the translation must not be empty.

"Leftover English" is a warning, not an error: `<tt>` identifiers, personal
names, book titles and URLs are meant to stay English.  Callers decide how to
surface warnings.
"""
import re

from . import htmlscan as hs
from . import marking

# English that legitimately survives translation.
_ALLOWED_ENGLISH_HINT = re.compile(
    r"(<tt>.*?</tt>|<code.*?</code>|<a\b.*?</a>|https?://\S+)", re.S)


def element_signature(html):
    """Ordered list of element names, so structure changes are detectable."""
    return [hs.tag_name(tag) for tag in
            (m.group(0) for m in re.finditer(r"<[^>]*>", html))
            if hs.tag_name(tag)]


_TAG_OR_PLACEHOLDER = re.compile(r"</?[a-zA-Z][^>]*>|\{\d+\}")


def _literal_tags(marked):
    """The literal tags of a marked string, with placeholders kept symbolic."""
    return _TAG_OR_PLACEHOLDER.findall(marked)


def element_counts(marked):
    """How many of each element a marked unit opens/closes.

    A *multiset* rather than an ordered sequence: Chinese word order routinely
    moves an inline element (a link, an emphasis) relative to the English, and
    that is correct translation, not corruption.  What must not happen is an
    element being dropped, invented or left unbalanced, which `counts` and
    `unbalanced()` between them catch.
    """
    counts = {}
    for tag in _literal_tags(marked):
        name = hs.tag_name(tag)
        if not name:
            continue
        counts[name] = counts.get(name, 0) + 1
    return counts


def unbalanced(marked):
    """Elements whose open/close tags do not nest properly (empty if fine)."""
    stack = []
    for tag in _literal_tags(marked):
        name = hs.tag_name(tag)
        if not name or tag == "{":
            continue
        if hs.is_close(tag):
            if not stack or stack[-1] != name:
                return "unexpected </%s>" % name
            stack.pop()
        else:
            stack.append(name)
    if stack:
        return "unclosed <%s>" % stack[-1]
    return ""


def describe_structure_diff(en, zh):
    """Name the elements whose counts differ, for the translator to fix."""
    a = element_counts(en)
    b = element_counts(zh)
    problems = []
    for name in sorted(set(a) | set(b)):
        if a.get(name, 0) != b.get(name, 0):
            problems.append("%s (source %d, yours %d)"
                            % (name, a.get(name, 0), b.get(name, 0)))
    return "; ".join(problems)


def placeholder_set(marked):
    return set(marking.encode_placeholders(marked))


def _placeholder_counts(marked):
    """How often each placeholder appears (duplication is an error)."""
    counts = {}
    for index in marking.encode_placeholders(marked):
        counts[index] = marked.count("{%d}" % index)
    return counts


def string_refs(marked):
    return set(marking.STRING_PH.findall(marked))


def validate(en, zh, tags, known_strings):
    """Return (errors, warnings) for one unit.

    `en`/`zh` are marked strings; `known_strings` is the set of @@S keys the
    page defines.
    """
    errors = []
    warnings = []

    if not zh or not zh.strip():
        return ["empty translation"], []

    if element_counts(en) != element_counts(zh):
        errors.append("element count changed: " + describe_structure_diff(en, zh))
    elif unbalanced(zh):
        errors.append("tags not nested: " + unbalanced(zh))

    missing = placeholder_set(en) - placeholder_set(zh)
    extra = placeholder_set(zh) - placeholder_set(en)
    if missing:
        errors.append("placeholders dropped: %s" % sorted(missing))
    if extra:
        errors.append("unknown placeholders: %s" % sorted(extra))
    # The set check cannot see duplication, which would render the same
    # formula twice: compare multiplicities as well.
    en_counts = _placeholder_counts(en)
    zh_counts = _placeholder_counts(zh)
    duplicated = {k: v for k, v in zh_counts.items() if en_counts.get(k, 0) != v}
    if duplicated and not (missing or extra):
        errors.append("placeholder count changed: %s" % sorted(duplicated))

    unknown = string_refs(zh) - set(known_strings)
    if unknown:
        errors.append("unknown string refs: %s" % sorted(unknown))

    # Strip the places where English is intentional *before* dropping tags,
    # otherwise `<tt>Foo()</tt>` is already gone and reads as leftover prose.
    plain = marking.PH.sub(" ", marking.STRING_PH.sub(" ", zh))
    plain = _ALLOWED_ENGLISH_HINT.sub(" ", plain)
    plain = re.sub(r"<[^>]*>", " ", plain)
    plain = re.sub(r"&#?\w+;", " ", plain)
    leftover = re.findall(r"[A-Za-z]{3,}(?:\s+[A-Za-z]{3,})*", plain)
    if leftover:
        warnings.append("leftover English: %r" % leftover[:5])

    return errors, warnings


def validate_translation_table(payload, units, known_strings):
    """Validate {unit id: zh} against the page's units.

    Returns (accepted, problems) where problems is a list of
    (unit_id, kind, detail) with kind in {"error", "warning"}.
    """
    accepted = {}
    problems = []
    for uid, zh in payload.items():
        unit = units.get(uid)
        if unit is None:
            problems.append((uid, "error", "unknown unit id"))
            continue
        errors, warnings = validate(unit["en"], zh, unit["tags"], known_strings)
        for w in warnings:
            problems.append((uid, "warning", w))
        if errors:
            for e in errors:
                problems.append((uid, "error", e))
            continue
        accepted[uid] = zh
    return accepted, problems
