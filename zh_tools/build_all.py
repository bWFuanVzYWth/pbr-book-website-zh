"""Run the whole 4ed-zh pipeline in order.

usage: python zh_tools/build_all.py

Steps
  1. build.py      split 4ed/Monte_Carlo_Integration* into work units
                   (existing translations are carried over by unit id)
  2. strings_zh.py translate the page chrome + footnote tooltips
  3. render.py     splice translations back into 4ed-zh/*.html
  4. site.py       copy the figures/CSS the pages reference
  5. postprocess.py  zh-CN lang, English link, link fixups
  6. typography.py   Chinese punctuation / spacing cleanup
  7. toc.py        contents.html + index.html
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = ["build.py", "strings_zh.py", "render.py", "site.py",
         "postprocess.py", "typography.py", "toc.py"]


def main():
    for step in STEPS:
        print("=== %s" % step)
        r = subprocess.run([sys.executable, os.path.join(HERE, step)],
                           cwd=os.path.dirname(HERE))
        if r.returncode:
            print("!! %s failed" % step)
            return r.returncode
    print("=== verify_roundtrip.py")
    return subprocess.run([sys.executable, os.path.join(HERE, "verify_roundtrip.py")],
                          cwd=os.path.dirname(HERE)).returncode


if __name__ == "__main__":
    sys.exit(main())
