"""Chunking: slice a page's units into translator-sized batches.

A chunk is the unit of *work assignment*, not of storage: translations still
land in the per-page unit file once imported.  Each chunk gets

    work/chunks/<name>.txt        English units + glossary + placeholder hints
    work/chunks/<name>.ids.json   the unit ids the chunk covers

and translators write `work/chunks/<name>.zh.json`, which `importer` merges
back.  Splitting is data, not code, so a new page only needs an entry in
SPLITS (or, for small pages, nothing at all — they become a single chunk).
"""
import os
import re

from . import extract
from . import layout

# page -> [(chunk name, (first unit, last unit))].  A None range means "all".
# Ranges are tuned to roughly 1000-1500 English words per chunk.
SPLITS = {
    "Preface.html": [
        ("p01", (0, 28)), ("p02", (28, 60)), ("p03", (60, None)),
    ],
    "Preface/Further_Reading.html": [("p04", None)],
    "Introduction.html": [("p05", None)],
    "Introduction/Literate_Programming.html": [("p06", None)],
    "Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm.html": [
        ("p07", (0, 33)), ("p08", (33, None)),
    ],
    "Introduction/pbrt_System_Overview.html": [
        ("p09", (0, 32)), ("p10", (32, 64)),
        ("p11", (64, 96)), ("p12", (96, None)),
    ],
    "Introduction/How_to_Proceed_through_This_Book.html": [("p13", None)],
    "Introduction/Using_and_Understanding_the_Code.html": [
        ("p14", (0, 33)), ("p15", (33, None)),
    ],
    "Introduction/A_Brief_History_of_Physically_Based_Rendering.html": [("p16", None)],
    "Introduction/Further_Reading.html": [("p17", (0, 40)), ("p18", (40, None))],
    "Introduction/Exercises.html": [("p19", None)],
    # chapter 2 was translated before the book-order pages; keep its names
    "Monte_Carlo_Integration.html": [("c01", None)],
    "Monte_Carlo_Integration/Monte_Carlo_Basics.html": [
        ("c02", (0, 30)), ("c03", (30, None)),
    ],
    "Monte_Carlo_Integration/Improving_Efficiency.html": [
        ("c04", (0, 36)), ("c05", (36, None)),
    ],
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
  distribution 分布                          light transport 光传输
  rendering 渲染                             ray tracing 光线追踪
  participating media 参与介质               pseudo-random number generator (PRNG) 伪随机数生成器
  ray tracing 光线追踪                       path tracing 路径追踪
  rasterization 光栅化                       shading 着色
  BSDF 双向散射分布函数                      BRDF 双向反射分布函数
  radiance 辐射亮度                          irradiance 辐照度
  scene description 场景描述                 camera 相机   film 胶片
  pixel 像素   noise 噪声                    antialiasing 抗锯齿
  bounding volume hierarchy (BVH) 包围体层次结构
  allocator 分配器   thread 线程             unit test 单元测试
  literate programming 文学式编程            code listing 代码清单
  Figure 图   Equation 式   Section 节   Chapter 章   Table 表
"""

# Placeholder payload hints, so a translator knows what {0} stands for.
_SVG_SUBSTITUTIONS = (
    ("left-parenthesis", "("), ("right-parenthesis", ")"),
    ("left-bracket", "["), ("right-bracket", "]"),
    ("StartFraction", "frac"), (" Over ", "/"), ("EndFraction", ""),
    ("sigma-summation", "sum"), ("Underscript", "_"), ("Overscript", "^"),
    ("Endscripts", ""), ("almost-equals", "~="), ("period", "."),
    ("comma", ","), ("greater-than-or-equal-to", ">="),
    ("less-than-or-equal-to", "<="), ("element-of", "in"), ("normal", ""),
)


def describe_tag(tag):
    """One-line human description of a placeholder payload."""
    t = tag.strip()
    if t.startswith("<svg"):
        m = re.search(r"<title[^>]*>(.*?)</title>", t, re.S)
        if not m:
            return "math"
        title = re.sub(r"\s+", " ", m.group(1)).strip()
        for src, dst in _SVG_SUBSTITUTIONS:
            title = title.replace(src, dst)
        return "math: " + re.sub(r"\s+", " ", title)[:90]
    if t.startswith("<button"):
        return "footnote button (kept as-is; its tooltip is a @@S__@@ string)"
    if t.startswith("<script"):
        return "script (kept as-is)"
    if t.startswith("<!--"):
        return "comment"
    if t.startswith("<img"):
        return "image (kept as-is)"
    if t.startswith("<a "):
        href = re.search(r'href="([^"]*)"', t)
        return "link: " + (href.group(1) if href else "")
    return t[:80]


def chunk_names():
    return [(name, page) for page, entries in SPLITS.items() for name, _ in entries]


def chunk_units(page, span, data=None):
    if data is None:
        data = extract.build_page(page)
    units = list(extract.iter_units(data))
    if span is None:
        return units
    start, end = span
    return units[start:end]


def write_chunk(name, page, units):
    os.makedirs(layout.CHUNKS, exist_ok=True)
    words = sum(len(re.sub(r"\{\d+\}", " ", u["en"]).split()) for u in units)
    lines = [
        "== Page: %s" % page,
        "== Chunk %s: %d units, ~%d English words" % (name, len(units), words),
        "",
        GLOSSARY,
        "",
        "Output a JSON object mapping unit id -> Chinese "
        "(see zh_tools/TRANSLATE.md).",
        "",
    ]
    for unit in units:
        lines.append("[%s] %s" % (unit["id"], unit["en"]))
        for i, tag in enumerate(unit["tags"]):
            lines.append("      {%d}: %s" % (i, describe_tag(tag)))
        lines.append("")
    with open(os.path.join(layout.CHUNKS, name + ".txt"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    with open(os.path.join(layout.CHUNKS, name + ".ids.json"), "w",
              encoding="utf-8", newline="\n") as f:
        import json
        json.dump([u["id"] for u in units], f, ensure_ascii=False, indent=1)
    return {"name": name, "page": page, "units": len(units), "words": words}


def write_all_chunks(prefix=None):
    """Write every chunk file; `prefix` limits to names starting with it."""
    written = []
    for page, entries in SPLITS.items():
        for name, span in entries:
            if prefix and not name.startswith(prefix):
                continue
            written.append(write_chunk(name, page, chunk_units(page, span)))
    return written
