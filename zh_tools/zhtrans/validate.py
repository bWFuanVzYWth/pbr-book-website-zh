"""Validation of a translation against its English source.

A translation is only accepted if it cannot damage the page:

* literal tags and their attributes must survive, with inline nesting and
  block boundaries preserved;
* inline code and fragment names must retain their source spelling;
* the multiset of `{n}` placeholders must be unchanged, so no formula, footnote or
  code listing is lost or duplicated;
* all `@@S@@` references must be preserved and defined by the page;
* the translation must not be empty.

"Leftover English" is a warning, not an error: `<tt>` identifiers, personal
names, book titles and URLs are meant to stay English.  Callers decide how to
surface warnings.
"""
import re
from collections import Counter

from . import htmlscan as hs
from . import marking

# English that legitimately survives translation.
_ALLOWED_ENGLISH_HINT = re.compile(
    r"(<tt>.*?</tt>|<code.*?</code>|<a\b.*?</a>|https?://\S+)", re.S)


_VOID_ELEMENTS = frozenset(
    "area base br col embed hr img input link meta param source track wbr".split()
)
_CODE = re.compile(r"<(tt|code)\b[^>]*>(.*?)</\1>", re.S)
_FRAGMENT_NAME = re.compile(r'<span class="fragmentname">.*?</span>', re.S)


def _literal_tags(marked):
    return [value for kind, value in hs.tokenize(marked) if kind == "tag"]


def _structure(tags):
    """Compare inline nesting relative to the source's block boundaries.

    A unit may be only part of a list or table. Preserve its block-tag
    sequence and compare inline nodes by their ancestor path, allowing
    siblings to move with the Chinese word order.
    """
    boundaries = []
    inline = Counter()
    stack = []
    for tag in tags:
        if marking.BLOCK_OPEN.match(tag) or marking.BLOCK_CLOSE.match(tag):
            boundaries.append(tag)
            stack.clear()
            continue
        name = hs.tag_name(tag)
        inline[len(boundaries), tuple(stack), tag] += 1
        if hs.is_close(tag):
            if stack and name == hs.tag_name(stack[-1]):
                stack.pop()
        elif name and name not in _VOID_ELEMENTS and not tag.endswith("/>"):
            stack.append(tag)
    return boundaries, inline


def validate(en, zh, tags, known_strings):
    """Return (errors, warnings) for one unit.

    `en`/`zh` are marked strings; `known_strings` is the set of @@S keys the
    page defines.
    """
    errors = []
    warnings = []

    if not isinstance(zh, str):
        return ["translation must be a string"], []
    if not zh.strip():
        return ["empty translation"], []
    if en.startswith('<li class="bibitem"'):
        if zh.strip() == en:
            return [], []
        return ["bibliography entry must match the source"], []

    en_tags = _literal_tags(en)
    zh_tags = _literal_tags(zh)
    en_counts = Counter(en_tags)
    zh_counts = Counter(zh_tags)
    if en_counts != zh_counts:
        errors.append("element count or attributes changed: missing %r, extra %r"
                      % (dict(en_counts - zh_counts), dict(zh_counts - en_counts)))
    elif _structure(en_tags) != _structure(zh_tags):
        errors.append("tag nesting or block order changed")
    if Counter(_CODE.findall(en)) != Counter(_CODE.findall(zh)):
        errors.append("inline code changed")
    if Counter(_FRAGMENT_NAME.findall(en)) != Counter(_FRAGMENT_NAME.findall(zh)):
        errors.append("inline fragment name changed")

    en_placeholders = Counter(marking.PH.findall(en))
    zh_placeholders = Counter(marking.PH.findall(zh))
    missing = en_placeholders.keys() - zh_placeholders.keys()
    extra = zh_placeholders.keys() - en_placeholders.keys()
    if missing:
        errors.append("placeholders dropped: %s" % sorted(missing))
    if extra:
        errors.append("unknown placeholders: %s" % sorted(extra))
    if not (missing or extra) and en_placeholders != zh_placeholders:
        errors.append("placeholder count changed")

    refs = Counter(marking.STRING_PH.findall(zh))
    unknown = refs.keys() - set(known_strings)
    if unknown:
        errors.append("unknown string refs: %s" % sorted(unknown))
    elif refs != Counter(marking.STRING_PH.findall(en)):
        errors.append("string refs changed")

    # Strip the places where English is intentional *before* dropping tags,
    # otherwise `<tt>Foo()</tt>` is already gone and reads as leftover prose.
    plain = marking.PH.sub(" ", marking.STRING_PH.sub(" ", zh))
    plain = _FRAGMENT_NAME.sub(" ", plain)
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
