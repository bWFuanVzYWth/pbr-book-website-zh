"""JSON I/O with a stable on-disk shape.

Unit files are reviewed in diffs and occasionally edited by hand, so the
format is fixed: UTF-8, no ASCII escaping, one-space indent, trailing newline.
"""
import json
import os
import tempfile
import time


def save_json(path, obj):
    write_text(path, json.dumps(obj, ensure_ascii=False, indent=1) + "\n")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def read_text(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write_text(path, text):
    """Publish a changed file only after all UTF-8 bytes have been written."""
    contents = text.encode("utf-8")
    try:
        with open(path, "rb") as f:
            if f.read() == contents:
                return
    except FileNotFoundError:
        pass

    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory, prefix=".zhtrans-") as temp_dir:
        temp_path = os.path.join(temp_dir, "output")
        with open(temp_path, "wb") as f:
            f.write(contents)
        # Windows file scanners may briefly lock either side of a rename.
        for delay in (0.05, 0.15, 0.35):
            try:
                os.replace(temp_path, path)
                return
            except PermissionError as exc:
                if getattr(exc, "winerror", None) not in (5, 32, 33):
                    raise
                time.sleep(delay)
        os.replace(temp_path, path)
