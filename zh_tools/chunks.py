"""Regenerate the translator-facing chunk files from the work files.

usage: python zh_tools/chunks.py

Writes zh_tools/work/chunks/cNN.txt (English units + placeholder hints) and
cNN.ids.json (the unit ids each chunk covers), so a translation round can be
split across several people or agents.  Place translations in cNN.zh.json and
import them with zh_tools/apply.py.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import WORK, PAGES, load_json, save_json

CHUNK_DIR = os.path.join(WORK, "chunks")

SPLITS = {
    "Monte_Carlo_Integration.html": [("c01", None)],
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html": [("c02", (0, 30)), ("c03", (30, 999))],
    "Monte_Carlo_Integration/Improving_Efficiency.html": [("c04", (0, 36)), ("c05", (36, 999))],
    "Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html": [("c06", None)],
    "Monte_Carlo_Integration/Transforming_between_Distributions.html": [("c07", None)],
    "Monte_Carlo_Integration/Further_Reading.html": [("c08", None)],
    "Monte_Carlo_Integration/Exercises.html": [("c09", None)],
}

GLOSSARY = """\
Terminology (use consistently):
  Monte Carlo integration 蒙特卡洛积分        estimator 估计量
  random variable 随机变量                   sample 样本；sampling 采样
  probability mass function (PMF) 概率质量函数
  probability density function (PDF) 概率密度函数
  cumulative distribution function (CDF) 累积分布函数
  expected value 期望值                      variance 方差
  mean squared error (MSE) 均方误差           standard deviation 标准差
  unbiased 无偏的                            consistent 一致的
  integrand 被积函数                         integral 积分
  stratified sampling 分层采样               stratum / strata 层
  importance sampling 重要性采样             multiple importance sampling (MIS) 多重重要性采样
  balance heuristic 平衡启发式               power heuristic 幂启发式
  canonical uniform random variable 规范均匀随机变量
  inversion method 逆变换法                  alias method 别名法
  Jacobian 雅可比式                          marginal density function 边缘密度函数
  conditional probability 条件概率           joint probability 联合概率
  independence / independent 独立性/独立的   distribution 分布
  light transport 光传输                     rendering 渲染
  participating media 参与介质               ray tracing 光线追踪
  pseudo-random number generator (PRNG) 伪随机数生成器
  Figure 图   Equation 式   Section 节   Chapter 章
"""


def hint(tag):
    t = tag.strip()
    if t.startswith("<svg"):
        m = re.search(r"<title[^>]*>(.*?)</title>", t, re.S)
        if m:
            s = re.sub(r"\s+", " ", m.group(1)).strip()
            for a, b in (("left-parenthesis", "("), ("right-parenthesis", ")"),
                         ("left-bracket", "["), ("right-bracket", "]"),
                         ("StartFraction", "frac"), (" Over ", "/"),
                         ("EndFraction", ""), ("sigma-summation", "sum"),
                         ("Underscript", "_"), ("Overscript", "^"),
                         ("Endscripts", ""), ("almost-equals", "~="),
                         ("period", "."), ("comma", ","),
                         ("greater-than-or-equal-to", ">="),
                         ("less-than-or-equal-to", "<="),
                         ("element-of", "in"), ("normal", "")):
                s = s.replace(a, b)
            return "math: " + re.sub(r"\s+", " ", s)[:90]
        return "math"
    if t.startswith("<button"):
        m = re.search(r'title="([^"]*)"', t, re.S)
        if m:
            return "footnote button (kept as-is; its tooltip is a @@S__@@ string): " \
                   + re.sub(r"\s+", " ", m.group(1))[:90]
        return "footnote button"
    if t.startswith("<script"):
        return "script (kept as-is)"
    if t.startswith("<!--"):
        return "comment"
    if t.startswith("<a "):
        m = re.search(r'href="([^"]*)"', t)
        return "link: " + (m.group(1) if m else "")
    return t[:80]


def unit_block(b):
    lines = ["[%s] %s" % (b["id"], b["en"])]
    for i, tag in enumerate(b["tags"]):
        lines.append("      {%d}: %s" % (i, hint(tag)))
    return "\n".join(lines)


def main():
    os.makedirs(CHUNK_DIR, exist_ok=True)
    for rel in PAGES:
        slug = rel.replace("/", "__").replace(".html", "")
        data = load_json(os.path.join(WORK, slug + ".json"))
        units = [b for p in data["parts"] if p["t"] == "region"
                 for b in p["blocks"] if b["t"] == "unit"]
        for name, span in SPLITS[rel]:
            subset = units if span is None else units[span[0]:span[1]]
            if not subset:
                continue
            words = sum(len(re.sub(r"\{\d+\}", " ", b["en"]).split()) for b in subset)
            body = ["== Page: %s" % rel,
                    "== Chunk %s: %d units, ~%d English words" % (name, len(subset), words),
                    "", GLOSSARY, "",
                    "Output a JSON object mapping unit id -> 中文 (see zh_tools/TRANSLATE.md).",
                    ""]
            for b in subset:
                body.append(unit_block(b))
                body.append("")
            with open(os.path.join(CHUNK_DIR, name + ".txt"), "w",
                      encoding="utf-8", newline="\n") as f:
                f.write("\n".join(body))
            save_json(os.path.join(CHUNK_DIR, name + ".ids.json"), [b["id"] for b in subset])
            print("%s %-56s units=%3d words=%5d" % (name, rel, len(subset), words))


if __name__ == "__main__":
    main()
