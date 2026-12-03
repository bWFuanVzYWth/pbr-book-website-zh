"""Check that every local href/src in the rendered pages resolves."""
import re
import sys
import urllib.request

BASE = "http://127.0.0.1:8123/"
PAGES = ["4ed-zh/contents.html", "4ed-zh/Monte_Carlo_Integration.html"] + [
    "4ed-zh/Monte_Carlo_Integration/" + n for n in [
        "Monte_Carlo_Basics.html", "Improving_Efficiency.html",
        "Sampling_Using_the_Inversion_Method.html",
        "Transforming_between_Distributions.html", "Further_Reading.html",
        "Exercises.html"]]

bad = 0
for p in PAGES:
    html = urllib.request.urlopen(BASE + p).read().decode("utf-8")
    urls = set(re.findall(r'(?:href|src)="([^"]+)"', html))
    for u in sorted(urls):
        if u.startswith(("http", "#", "data:", "mailto:")):
            continue
        if u.startswith("/"):
            full = BASE + u.lstrip("/")
        else:
            full = BASE + p.rsplit("/", 1)[0] + "/" + u
        try:
            urllib.request.urlopen(full).getcode()
        except Exception as e:
            print("BROKEN", p, "->", u, e)
            bad += 1
print("broken links:", bad)
sys.exit(1 if bad else 0)
