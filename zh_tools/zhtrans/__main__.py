"""Command line entry point.

    python -m zhtrans build [--pages ...]     full pipeline + round-trip check
    python -m zhtrans extract                 regenerate unit files
    python -m zhtrans strings                 refresh chrome/footnote strings
    python -m zhtrans render                  assemble pages only
    python -m zhtrans chunks [--prefix p]     write translator-facing chunks
    python -m zhtrans check <chunk.zh.json>   validate without importing
    python -m zhtrans apply <chunk.zh.json>   validate and import
    python -m zhtrans verify                  round-trip check only
    python -m zhtrans status                  translation coverage
    python -m zhtrans book-status             coverage against the source contents
    python -m zhtrans strings-todo            list untranslated chrome strings
"""
import argparse
import json
import os
import sys

from . import build
from . import chunking
from . import importer
from . import extract
from . import io
from . import layout
from . import verify


def cmd_build(args):
    report = build.full_build(args.pages or None)
    for page, stats in report["extract"]:
        print("%-66s units=%3d words=%5d zh=%3d"
              % (page, stats["units"], stats["words"], stats["translated"]))
    if report["strings"]:
        print("\n!! untranslated chrome strings:")
        for page, missing in report["strings"].items():
            for key, value in missing.items():
                print("   %s %s: %r" % (page, key, value[:100]))
    print("\nrender ->", len(report["render"]), "pages")
    bad = [r for r in report["roundtrip"] if not r[1]]
    for page, ok, detail in report["roundtrip"]:
        print("%-4s %s" % ("OK" if ok else "FAIL", page))
        if not ok:
            print("     " + detail)
    return 1 if bad else 0


def cmd_extract(args):
    for page, stats in build.extract_pages(args.pages or None):
        print("%-66s units=%3d words=%5d zh=%3d"
              % (page, stats["units"], stats["words"], stats["translated"]))
    return 0


def cmd_strings(args):
    missing = build.translate_strings(args.pages or None)
    if not missing:
        print("all chrome strings translated")
        return 0
    for page, entries in missing.items():
        for key, value in entries.items():
            print("%s %s: %r" % (page, key, value[:120]))
    return 1


def cmd_render(args):
    for path in build.render_pages(args.pages or None):
        print("wrote", os.path.relpath(path, layout.REPO_ROOT))
    return 0


def cmd_chunks(args):
    for info in chunking.write_all_chunks(args.prefix):
        print("%-6s %-62s units=%3d words=%5d"
              % (info["name"], info["page"], info["units"], info["words"]))
    return 0


def _report(result, action):
    bad = 0
    for page, entry in result.items():
        if page != "?":
            print("%-62s %s %d" % (page, action, entry["applied"]))
        for unit_id, kind, detail in entry["problems"]:
            print("   %s %s: %s" % ("!!" if kind == "error" else "~~", unit_id, detail))
            if kind == "error":
                bad += 1
    return bad


def cmd_check(args):
    result = importer.import_chunks(args.paths, dry_run=True)
    bad = _report(result, "validated")
    print("errors:", bad)
    return 1 if bad else 0


def cmd_apply(args):
    result = importer.import_chunks(args.paths, dry_run=False)
    bad = _report(result, "applied")
    print("errors:", bad)
    return 1 if bad else 0


def cmd_verify(args):
    bad = 0
    for page, ok, detail in verify.roundtrip_all(args.pages or None):
        print("%-4s %s" % ("OK" if ok else "FAIL", page))
        if not ok:
            print("     " + detail)
            bad += 1
    return 1 if bad else 0


def cmd_status(args):
    total = 0
    done = 0
    for row in verify.coverage():
        total += row["units"]
        done += row["translated"]
        flag = "" if row["translated"] == row["units"] else "  <-- incomplete"
        print("%-66s %3d/%3d units  %2d/%2d strings%s"
              % (row["page"], row["translated"], row["units"],
                 row["zh_strings"], row["strings"], flag))
    pct = 100.0 * done / total if total else 0.0
    print("\n%d/%d units translated (%.1f%%)" % (done, total, pct))
    return 0 if done == total else 1


def cmd_book_status(args):
    chapters = {}
    pages = layout.book_pages()
    if not pages:
        print("No book pages found in the source contents.")
        return 1
    for page in pages:
        chapter = os.path.splitext(page.split("/", 1)[0])[0]
        completed, total = chapters.get(chapter, (0, 0))
        path = layout.unit_path(page)
        if page in layout.PAGE_KEYS and os.path.isfile(path):
            stats = extract.stats(io.load_json(path))
            if stats["translated"] == stats["units"] and stats["zh_strings"] == stats["strings"]:
                completed += 1
        chapters[chapter] = completed, total + 1
    for chapter, (completed, total) in chapters.items():
        print("%-48s %d/%d pages" % (chapter, completed, total))
    done = sum(completed for completed, _ in chapters.values())
    print("\n%d/%d book pages translated" % (done, len(pages)))
    return int(done != len(pages))


def cmd_strings_todo(args):
    missing = importer.export_missing_strings()
    if not missing:
        print("no missing chrome strings")
        return 0
    for value, where in missing.items():
        print("- %s\n    %s" % (json.dumps(value, ensure_ascii=False), where[0]))
    print("\n%d missing" % len(missing))
    return 1


def main(argv=None):
    parser = argparse.ArgumentParser(prog="zhtrans",
                                     description="PBR Chinese translation toolchain")
    sub = parser.add_subparsers(dest="command", required=True)

    def add_pages(p):
        p.add_argument("--pages", nargs="*", default=None,
                       help="limit to these page paths (default: all)")

    p = sub.add_parser("build", help="run every step and verify")
    add_pages(p)
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("extract", help="regenerate unit files from the source")
    add_pages(p)
    p.set_defaults(func=cmd_extract)

    p = sub.add_parser("strings", help="refresh chrome/footnote translations")
    add_pages(p)
    p.set_defaults(func=cmd_strings)

    p = sub.add_parser("render", help="assemble the Chinese pages")
    add_pages(p)
    p.set_defaults(func=cmd_render)

    p = sub.add_parser("chunks", help="write translator-facing chunk files")
    p.add_argument("--prefix", default=None)
    p.set_defaults(func=cmd_chunks)

    for name, func, text in (("check", cmd_check, "validate a translation file"),
                             ("apply", cmd_apply, "validate and import translations")):
        p = sub.add_parser(name, help=text)
        p.add_argument("paths", nargs="+")
        p.set_defaults(func=func)

    p = sub.add_parser("verify", help="round-trip check against the source")
    add_pages(p)
    p.set_defaults(func=cmd_verify)

    p = sub.add_parser("status", help="translation coverage")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("book-status", help="page coverage against the entire book")
    p.set_defaults(func=cmd_book_status)

    p = sub.add_parser("strings-todo", help="list untranslated chrome strings")
    p.set_defaults(func=cmd_strings_todo)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
