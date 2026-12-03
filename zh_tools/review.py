"""Review rendered pages: find leftover English outside <tt>/<code>.

usage: python zh_tools/review.py [--all]
"""
import os
import re
import sys
import glob

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import DST

ALLOWED = set("""pbrt pdf cdf pmf mse bsdf mis ms brdf bssrdf bsdfs prng
sampler sample samplers aliastable samplediscrete samplelinear
nextfloatdown randomwalkintegrator sppmintegrator imgtool bvhlightsampler
sample1d sample2d hammersley sobol halton""".split())


def text_of(html):
    # drop scripts, styles, math, code listings and inline code
    html = re.sub(r"(?s)<script.*?</script>", " ", html)
    html = re.sub(r"(?s)<style.*?</style>", " ", html)
    html = re.sub(r"(?s)<svg.*?</svg>", " ", html)
    html = re.sub(r"(?s)<div class=\"fragmentcode\">.*?</div>", " ", html)
    html = re.sub(r"(?s)<div class=\"fragmentname\">.*?</div>", " ", html)
    html = re.sub(r"(?s)<tt>.*?</tt>", " ", html)
    html = re.sub(r"(?s)<code.*?</code>", " ", html)
    html = re.sub(r"(?s)<li class=\"bibitem\".*?</li>", " ", html)
    return html


def main(pattern):
    files = sorted(glob.glob(os.path.join(DST, "**", "*.html"), recursive=True))
    if pattern:
        files = [f for f in files if pattern in f]
    for f in files:
        html = open(f, encoding="utf-8").read()
        body = html.split("<body>", 1)[-1]
        txt = text_of(body)
        txt = re.sub(r"<[^>]*>", " ", txt)
        txt = re.sub(r"&[a-zA-Z]+;|&#\d+;", " ", txt)
        words = re.findall(r"[A-Za-z][A-Za-z'\-]{2,}", txt)
        bad = [w for w in words if w.lower() not in ALLOWED]
        print("==", os.path.relpath(f, DST), "english words:", len(bad))
        seen = {}
        for w in bad:
            seen[w] = seen.get(w, 0) + 1
        top = sorted(seen.items(), key=lambda kv: -kv[1])[:14]
        print("   ", ", ".join("%s(%d)" % kv for kv in top))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
