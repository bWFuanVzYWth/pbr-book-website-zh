"""Importing translator output, and exporting untranslated strings.

Translator output is `work/chunks/<name>.zh.json`, a mapping from unit id to
translated marked HTML.  `import_chunks()` validates every unit and merges the
accepted ones into the per-page unit file, which is the source of truth.

Validation errors reject a unit; warnings (leftover English from `<tt>`,
names, URLs) are reported but accepted.  Nothing is written unless the whole
payload parses and every id resolves, so a partial import cannot silently
drop work.
"""
import json
import os

from . import extract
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
    for part in data["parts"]:
        if part["t"] != "region":
            continue
        for block in part["blocks"]:
            if block["t"] == "unit" and block["id"] in accepted:
                block["zh"] = accepted[block["id"]]
    io.save_json(layout.unit_path(page), data)
    return data


def import_chunks(paths, dry_run=False):
    """Import a batch of chunk files.

    Returns a report: {page: {"applied": n, "problems": [...]}}.
    """
    report = {}
    for path in paths:
        with open(path, encoding="utf-8") as f:
            payload = json.load(f)
        # a chunk may cover one page; find it from the file name
        name = os.path.basename(path).split(".")[0]
        page = page_for_chunk(name)
        if page is None:
            report.setdefault("?", {"applied": 0,
                                    "problems": [(name, "error", "unknown chunk")]})
            continue
        data = extract.build_page(page)
        accepted, problems = import_payload(payload, page, data)
        entry = report.setdefault(page, {"applied": 0, "problems": []})
        entry["problems"].extend(problems)
        if not dry_run and accepted:
            apply_units(page, accepted, data)
        entry["applied"] += len(accepted)
    return report


def page_for_chunk(name):
    from .chunking import SPLITS
    for page, entries in SPLITS.items():
        for chunk_name, _span in entries:
            if chunk_name == name:
                return page
    return None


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
