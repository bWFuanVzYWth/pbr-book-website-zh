"""Importing translator output, and exporting untranslated strings.

Translator output is `work/chunks/<name>.zh.json`, a mapping from unit id to
translated marked HTML.  `import_chunks()` validates every unit and merges the
accepted ones into the per-page unit file, which is the source of truth.

Each chunk must cover its assigned units. Validate the entire batch before
writing anything, then merge each affected page once. Warnings about retained
English prose are reported without blocking the import.
"""
import json
import os

from . import extract
from . import chunking
from . import layout
from . import validate
from . import io


def units_by_id(data):
    return {unit["id"]: unit for unit in extract.iter_units(data)}


def known_string_keys(data):
    return set(data["strings"])


def import_payload(payload, page, data=None):
    """Validate one chunk payload against `page`; return (accepted, problems)."""
    if data is None:
        data = extract.build_page(page)
    units = units_by_id(data)
    return validate.validate_translation_table(
        payload, units, known_string_keys(data))


def apply_units(page, accepted, data=None):
    """Merge accepted translations into the unit document and save it."""
    if data is None:
        data = extract.build_page(page)
    for unit in extract.iter_units(data):
        if unit["id"] in accepted:
            unit["zh"] = accepted[unit["id"]]
    io.save_json(layout.unit_path(page), data)
    return data


def _unique_keys(pairs):
    payload = {}
    for key, value in pairs:
        if key in payload:
            raise ValueError("duplicate JSON key %r" % key)
        payload[key] = value
    return payload


def import_chunks(paths, dry_run=False):
    """Import a batch of chunk files.

    Returns a report: {page: {"applied": n, "problems": [...]}}.
    """
    report = {}
    pages = {}
    pending = {}
    for path in paths:
        name = os.path.basename(path).split(".")[0]
        page, span = _chunk_location(name)
        entry = report.setdefault(page or "?", {"applied": 0, "problems": []})
        problems = entry["problems"]
        if page is None:
            problems.append((name, "error", "unknown chunk"))
            continue
        try:
            with open(path, encoding="utf-8-sig") as f:
                payload = json.load(f, object_pairs_hook=_unique_keys)
            if not isinstance(payload, dict):
                raise ValueError("expected a JSON object mapping unit id to translation")
        except (OSError, ValueError) as exc:
            problems.append((name, "error", str(exc)))
            continue
        if page not in pages:
            pages[page] = extract.build_page(page)
        data = pages[page]
        units = {u["id"]: u for u in chunking.chunk_units(page, span, data)}
        for uid in sorted(units.keys() - payload.keys()):
            problems.append((uid, "error", "missing from chunk " + name))
        accepted, issues = validate.validate_translation_table(
            payload, units, known_string_keys(data))
        problems.extend(issues)
        page_pending = pending.setdefault(page, {})
        for uid, zh in accepted.items():
            if uid in page_pending and page_pending[uid] != zh:
                problems.append((uid, "error", "conflicting translations in batch"))
            page_pending[uid] = zh
    if any(kind == "error" for entry in report.values()
           for _, kind, _ in entry["problems"]):
        return report
    for page, accepted in pending.items():
        if not dry_run:
            apply_units(page, accepted, pages[page])
        report[page]["applied"] = len(accepted)
    return report


def _chunk_location(name):
    for page, entries in chunking.SPLITS.items():
        for chunk_name, span in entries:
            if chunk_name == name:
                return page, span
    return None, None


def export_missing_strings():
    """Return {english: [where]} for chrome strings still lacking Chinese."""
    missing = {}
    for page in layout.PAGES:
        data = io.load_json(layout.unit_path(page))
        zh = data.get("zh_strings") or {}
        for key, value in data["strings"].items():
            if key not in zh:
                missing.setdefault(value, []).append("%s:%s" % (layout.slug(page), key))
    return missing
