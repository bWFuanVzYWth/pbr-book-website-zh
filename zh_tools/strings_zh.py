"""Chinese UI / chrome / footnote strings shared by the chapter-2 pages."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zh_common import WORK, PAGES, load_json, save_json

STRING_ZH = {
    # site chrome
    "Search": "搜索",
    "Search the book": "搜索本书",
    "Monte Carlo Integration": "蒙特卡洛积分",
    "Monte Carlo: Basics": "蒙特卡洛：基础",
    "Improving Efficiency": "提高效率",
    "Sampling Using the Inversion Method": "使用逆变换法采样",
    "Transforming between Distributions": "分布之间的变换",
    "Further Reading": "延伸阅读",
    "Exercises": "习题",
    "Physically Based Rendering:": "Physically Based Rendering：",
    "Physically Based Rendering: From Theory To Implementation":
        "Physically Based Rendering: From Theory To Implementation",
    "Matt Pharr, Wenzel Jakob, and Greg Humphreys.": "Matt Pharr、Wenzel Jakob、Greg Humphreys 著。",
    "Purchase a printed copy:": "购买纸质版：",
    "Next:": "下一页：",
    "(Previous: Exercises)": "（上一页：习题）",
    "(Previous: Monte Carlo Integration)": "（上一页：蒙特卡洛积分）",
    "(Previous: Monte Carlo: Basics)": "（上一页：蒙特卡洛：基础）",
    "(Previous: Improving Efficiency)": "（上一页：提高效率）",
    "(Previous: Sampling Using the Inversion Method)": "（上一页：使用逆变换法采样）",
    "(Previous: Further Reading)": "（上一页：延伸阅读）",
    "(Previous: Transforming between Distributions)": "（上一页：分布之间的变换）",
    "Monte Carlo Integration / Monte Carlo: Basics": "蒙特卡洛积分 / 蒙特卡洛：基础",
    "Monte Carlo Integration / Improving Efficiency": "蒙特卡洛积分 / 提高效率",
    "Monte Carlo Integration / Sampling Using the Inversion Method":
        "蒙特卡洛积分 / 使用逆变换法采样",
    "Monte Carlo Integration / Transforming between Distributions":
        "蒙特卡洛积分 / 分布之间的变换",
    "Monte Carlo Integration / Further Reading": "蒙特卡洛积分 / 延伸阅读",
    "Monte Carlo Integration / Exercises": "蒙特卡洛积分 / 习题",

    # footnotes (chapter)
    "For brevity, we will refer to Monte Carlo\nintegration simply as &ldquo;Monte Carlo.&rdquo;":
        "为简洁起见，下文将蒙特卡洛积分简称为&ldquo;蒙特卡洛&rdquo;。",

    # footnotes (Monte Carlo: Basics)
    "Although the\ntheory of Monte Carlo is based on using truly random numbers, in practice a\nwell-written pseudo-random number generator (PRNG) is sufficient.  <tt>pbrt</tt> uses a particularly high-quality PRNG that returns a sequence of\npseudo-random values that is effectively as &ldquo;random&rdquo; as true random\nnumbers.  True random numbers, found by measuring random phenomena like\natomic decay or atmospheric noise, are available from sources like\n<em>www.random.org</em> for those for whom PRNGs are not acceptable.":
        "尽管理论上蒙特卡洛方法以使用真正的随机数为前提，但在实践中，一个编写良好的伪随机数生成器（PRNG）就已足够。<tt>pbrt</tt> 使用的是一个质量特别高的 PRNG，它返回的伪随机值序列在效果上与真正的随机数一样&ldquo;随机&rdquo;。真正的随机数可以通过测量原子衰变、大气噪声之类的随机现象获得，对于无法接受 PRNG 的人，可以从 <em>www.random.org</em> 等来源获取。",
    "When computing expected values with a\nuniform distribution, we will drop the subscript <i>p</i> from E<sub><i>p</i></sub>.":
        "在用均匀分布计算期望值时，我们将省略 E<sub><i>p</i></sub> 中的下标 <i>p</i>。",
    "As a technical note, it is possible for an\nestimator with infinite variance to be unbiased but not consistent.  Such\nestimators do not generally come up in rendering, however.":
        "从技术上说，方差无穷的估计量可以是无偏的，但却不是一致的。不过，这类估计量在渲染中通常不会出现。",

    # footnotes (Improving Efficiency)
    "See Veach (1997) for a derivation of this result.":
        "该结果的推导见 Veach (1997)。",
    "We will generally assume that <i>f(x) &ge; 0</i>; if it is\nnegative, we might set <i>p(x)</i> &prop; |<i>f(x)</i>|. See the &ldquo;Further Reading&rdquo;\nsection for more discussion of this topic.":
        "我们通常假定 <i>f(x) &ge; 0</i>；若它为负值，可以令 <i>p(x)</i> &prop; |<i>f(x)</i>|。关于这一话题的更多讨论，参见&ldquo;延伸阅读&rdquo;一节。",
    "Note that the definition of variance in\nEquation&nbsp;(2.8) does not preclude computing the\nvariance of a function itself.":
        "注意，式&nbsp;(2.8) 中方差的定义并不排斥计算函数本身方差的做法。",
    "This image is interactive. Click and drag to pan and use the mouse-wheel to zoom. After clicking on the image to select it, type '?' to see a summary of keyboard controls.":
        "此图像可交互。按住鼠标拖动可平移，滚动滚轮可缩放。单击图像将其选中后，按 '?' 键可查看键盘操作说明。",
    "(a)_Independent3": "(a)_独立采样3",
    "(a) Independent": "(a) 独立采样",
    "(b) Stratified": "(b) 分层采样",

    # footnotes (Sampling Using the Inversion Method)
    "In general, the lower limit of integration\nshould be -&infin;, although if <i>p(x)</i> = 0 for <i>x</i> &lt; 0, this equation\nis equivalent.":
        "一般而言，积分下限应取 -&infin;；不过若当 <i>x</i> &lt; 0 时 <i>p(x)</i> = 0，则本式与之等价。",

    # "next chapter" links point at untranslated pages: keep the English title
    "Geometry and Transformations": "3 Geometry and Transformations（英文）",
}


def main():
    missing = {}
    for rel in PAGES:
        slug = rel.replace("/", "__").replace(".html", "")
        path = os.path.join(WORK, slug + ".json")
        data = load_json(path)
        zh = {}
        for key, val in data["strings"].items():
            if val in STRING_ZH:
                zh[key] = STRING_ZH[val]
            else:
                missing.setdefault(val, []).append(rel)
        data["zh_strings"] = zh
        save_json(path, data)
    if missing:
        print("!! untranslated UI strings (%d):" % len(missing))
        for val, where in missing.items():
            print("   %r\n       in %s" % (val[:220], ", ".join(sorted(set(where)))))
    else:
        print("all UI strings translated")


if __name__ == "__main__":
    main()
