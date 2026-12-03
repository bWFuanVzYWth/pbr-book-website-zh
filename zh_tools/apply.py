"""Import chunk translations back into the work files.

usage: python zh_tools/apply.py <chunk>.json [<chunk>.json ...]

Each file maps unit id -> marked Chinese HTML.  Units are validated (tag
structure, placeholder set, string refs) before their "zh" field is stored.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import WORK, PAGES, load_json, save_json

SLUG = {rel: rel.replace("/", "__").replace(".html", "") for rel in PAGES}


def depth_signature(html):
    """Sequence of tag names in document order (open/close)."""
    return [m.group(1).lower() for m in re.finditer(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)", html)]


def ph_set(text):
    return sorted(int(m.group(1)) for m in re.finditer(r"\{(\d+)\}", text))


def validate(en, zh, uid):
    """Return (problems, warnings).  Problems block the import."""
    problems = []
    warnings = []
    if depth_signature(en) != depth_signature(zh):
        problems.append("tag structure changed")
    if ph_set(en) != ph_set(zh):
        problems.append("placeholder set changed %r vs %r" % (ph_set(en), ph_set(zh)))
    if not set(re.findall(r"@@S\d+@@", zh)) <= set(re.findall(r"@@S\d+@@", en)):
        problems.append("unknown string refs")
    if not zh.strip():
        problems.append("empty translation")
    # English inside <tt>/<code> is intentional; elsewhere it is suspicious
    probe = re.sub(r"(?s)<(tt|code)\b.*?</\1>", " ", zh)
    probe = re.sub(r"<[^>]*>|@@S\d+@@|&\w+;|&#\d+;|\{\d+\}", " ", probe)
    leftover = re.findall(r"[A-Za-z]{3,}(?:\s+[A-Za-z]{3,})*", probe)
    if leftover:
        warnings.append("leftover English: %r" % leftover[:5])
    return problems, warnings


def index_units():
    idx = {}
    for rel in PAGES:
        data = load_json(os.path.join(WORK, SLUG[rel] + ".json"))
        for part in data["parts"]:
            if part["t"] != "region":
                continue
            for b in part["blocks"]:
                if b["t"] == "unit":
                    idx[b["id"]] = (rel, b)
    return idx


def main(paths):
    idx = index_units()
    bad = 0
    applied = {}
    for path in paths:
        payload = load_json(path)
        for uid, zh in payload.items():
            if uid not in idx:
                print("!! unknown unit id", uid, "in", path)
                bad += 1
                continue
            rel, unit = idx[uid]
            problems, warnings = validate(unit["en"], zh, uid)
            if warnings:
                print("~~ %s (%s): %s" % (uid, rel, "; ".join(warnings)))
            if problems:
                bad += 1
                print("!! %s (%s): %s" % (uid, rel, "; ".join(problems)))
                print("   en:", unit["en"][:180])
                print("   zh:", zh[:180])
                continue
            applied.setdefault(rel, {})[uid] = zh
    for rel, mapping in applied.items():
        p = os.path.join(WORK, SLUG[rel] + ".json")
        data = load_json(p)
        n = 0
        for part in data["parts"]:
            if part["t"] != "region":
                continue
            for b in part["blocks"]:
                if b["t"] == "unit" and b["id"] in mapping:
                    b["zh"] = mapping[b["id"]]
                    n += 1
        save_json(p, data)
        print("applied %3d/%3d units -> %s" % (n, len(mapping), rel))
    if bad:
        print("problems:", bad)
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1:]) else 0)
