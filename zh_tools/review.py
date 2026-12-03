"""Audit saved translation units and locate English left in the prose."""
import argparse
import sys

from zhtrans import extract, io, layout, validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pattern", nargs="?", help="substring of the page path")
    parser.add_argument("--all", action="store_true", help="review every page")
    args = parser.parse_args()

    errors = 0
    for page in layout.PAGES:
        if args.pattern and not args.all and args.pattern not in page:
            continue
        data = io.load_json(layout.unit_path(page))
        units = {u["id"]: u for u in extract.iter_units(data) if u.get("zh")}
        payload = {uid: unit["zh"] for uid, unit in units.items()}
        _, problems = validate.validate_translation_table(payload, units, data["strings"])
        print("==", page, "(%d translated units)" % len(units))
        for uid, kind, detail in problems:
            print("   %s %s: %s" % (kind, uid, detail))
            errors += kind == "error"
    print("errors:", errors)
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
