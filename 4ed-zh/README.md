# 4ed-zh：第 2 章 Monte Carlo Integration 中文译本

`4ed-zh/` 是 [4ed/](../4ed/) 中**第 2 章「蒙特卡洛积分」**的简体中文译本。
译文与英文原版**逐段对应**：公式、图、代码清单、锚点、交叉引用链接全部沿用原版，
因此在中文页与英文页之间按 URL 对照即可（页面顶部有 `English` 链接）。

## 页面

| 中文页 | 对应英文页 |
| --- | --- |
| [contents.html](contents.html) | 目录（仅第 2 章为中文） |
| [Monte_Carlo_Integration.html](Monte_Carlo_Integration.html) | 第 2 章导言 |
| [Monte_Carlo_Integration/Monte_Carlo_Basics.html](Monte_Carlo_Integration/Monte_Carlo_Basics.html) | 2.1 蒙特卡洛：基础 |
| [Monte_Carlo_Integration/Improving_Efficiency.html](Monte_Carlo_Integration/Improving_Efficiency.html) | 2.2 提高效率 |
| [Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html](Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html) | 2.3 使用逆变换法采样 |
| [Monte_Carlo_Integration/Transforming_between_Distributions.html](Monte_Carlo_Integration/Transforming_between_Distributions.html) | 2.4 分布之间的变换 |
| [Monte_Carlo_Integration/Further_Reading.html](Monte_Carlo_Integration/Further_Reading.html) | 延伸阅读 |
| [Monte_Carlo_Integration/Exercises.html](Monte_Carlo_Integration/Exercises.html) | 习题 |

## 本地浏览

在本仓库根目录执行

```
python -m http.server 8000
```

然后打开 <http://localhost:8000/4ed-zh/contents.html>。
页面用到的 CSS、图片、MathJax SVG 都为相对路径，`4ed-zh/` 自带所需资源，
但字体、Bootstrap、jeri 等站点公共资源仍从站点根目录加载。

## 翻译约定

- **保留原文**：`<tt>`/`<code>` 中的代码标识符（`SampleDiscrete()`、`BVHLightSampler`、`pbrt`…）、
  人名、书名、期刊名、参考文献条目、代码清单与片段名 `<<Sampling Inline Functions>>`。
- **译出**：正文段落、标题、图注、脚注（鼠标悬停的 tooltip）、习题、导航文字。
- **术语**：Monte Carlo integration 蒙特卡洛积分、estimator 估计量、variance 方差、
  probability density function 概率密度函数、stratified sampling 分层采样、
  importance sampling 重要性采样、multiple importance sampling 多重重要性采样、
  inversion method 逆变换法、balance heuristic 平衡启发式、power heuristic 幂启发式、
  Russian roulette 俄罗斯轮盘赌、splitting 分裂。
- **引用格式**：`Figure 2.1` → 图 2.1，`Equation (2.7)` → 式 (2.7)，`Section 2.3.2` → 第 2.3.2 节，`Chapter 13` → 第 13 章。
- 指向未翻译章节的链接一律回落到英文原版 `/4ed/...`。

## 重新生成

译文存放在 `zh_tools/work/*.json` 的每个 `unit.zh` 字段里，
页面由脚本生成，请不要直接手改 `4ed-zh/*.html`（会被覆盖）。

```
python zh_tools/build_all.py          # build → strings → render → site → post → typography → toc
python zh_tools/verify_roundtrip.py   # 校验：用英文单元渲染必须与 4ed/ 原文逐字节一致
python zh_tools/review.py             # 列出各页残留英文
python zh_tools/linkcheck.py          # 检查本地链接（需先启动本地服务器）
```

工作流细节见 [zh_tools/TRANSLATE.md](zh_tools/TRANSLATE.md)；
把翻译分给多人时用 `python zh_tools/chunks.py` 生成 `zh_tools/work/chunks/cNN.txt`，
翻完放进 `cNN.zh.json`，再用 `python zh_tools/apply.py` 导入（含占位符/标签结构校验）。

## 许可

原书内容 © 2004-2023 Matt Pharr, Wenzel Jakob, Greg Humphreys，
以 [CC BY-NC-ND 4.0](../LICENSE.txt) 发布。本译文是对该内容的非商业性翻译，同样遵循该许可。
