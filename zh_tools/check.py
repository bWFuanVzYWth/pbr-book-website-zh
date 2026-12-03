"""Dry-run validation of a translated chunk file (nothing is written).

usage: python zh_tools/check.py zh_tools/work/chunks/c02.zh.json
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import WORK, PAGES, load_json
from apply import validate, index_units


def main(path):
    idx = index_units()
    payload = load_json(path)
    bad = 0
    warn = 0
    for uid, zh in payload.items():
        if uid not in idx:
            print("!! unknown unit id %r" % uid)
            bad += 1
            continue
        rel, unit = idx[uid]
        problems, warnings = validate(unit["en"], zh, uid)
        for w in warnings:
            print("~~ %s: %s" % (uid, w))
            warn += 1
        for p in problems:
            print("!! %s: %s" % (uid, p))
            print("   en:", unit["en"][:200])
            print("   zh:", zh[:200])
            bad += 1
    print("checked %d units: %d errors, %d warnings" % (len(payload), bad, warn))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1]) else 0)
