# 4ed-zh：前言、第 1–16 章和附录 A–C 中文译本

`4ed-zh/` 收录 [4ed/](../4ed/) 前言、第 1 至第 16 章和附录 A–C 的简体中文译本。
译文与英文原版**逐段对应**：公式、图、代码清单、锚点、交叉引用链接全部沿用原版，
因此在中文页与英文页之间按 URL 对照即可（页面顶部有 `English` 链接）。
参考文献、代码片段索引和标识符索引由中文目录链接到英文原版。

## 页面

| 中文页 | 对应英文页 |
| --- | --- |
| [contents.html](contents.html) | 目录 |
| [Preface.html](Preface.html) | 前言 |
| [Introduction.html](Introduction.html) | 第 1 章 引言 |
| [Monte_Carlo_Integration.html](Monte_Carlo_Integration.html) | 第 2 章导言 |
| [Monte_Carlo_Integration/Monte_Carlo_Basics.html](Monte_Carlo_Integration/Monte_Carlo_Basics.html) | 2.1 蒙特卡洛：基础 |
| [Monte_Carlo_Integration/Improving_Efficiency.html](Monte_Carlo_Integration/Improving_Efficiency.html) | 2.2 提高效率 |
| [Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html](Monte_Carlo_Integration/Sampling_Using_the_Inversion_Method.html) | 2.3 使用逆变换法采样 |
| [Monte_Carlo_Integration/Transforming_between_Distributions.html](Monte_Carlo_Integration/Transforming_between_Distributions.html) | 2.4 分布之间的变换 |
| [Monte_Carlo_Integration/Further_Reading.html](Monte_Carlo_Integration/Further_Reading.html) | 延伸阅读 |
| [Monte_Carlo_Integration/Exercises.html](Monte_Carlo_Integration/Exercises.html) | 习题 |
| [Geometry_and_Transformations.html](Geometry_and_Transformations.html) | 第 3 章 几何与变换 |
| [Radiometry,_Spectra,_and_Color.html](Radiometry,_Spectra,_and_Color.html) | 第 4 章 辐射度量学、光谱与颜色 |
| [Cameras_and_Film.html](Cameras_and_Film.html) | 第 5 章 相机与胶片 |
| [Shapes.html](Shapes.html) | 第 6 章 形状 |
| [Primitives_and_Intersection_Acceleration.html](Primitives_and_Intersection_Acceleration.html) | 第 7 章 图元与求交加速 |
| [Sampling_and_Reconstruction.html](Sampling_and_Reconstruction.html) | 第 8 章 采样与重建 |
| [Reflection_Models.html](Reflection_Models.html) | 第 9 章 反射模型 |
| [Textures_and_Materials.html](Textures_and_Materials.html) | 第 10 章 纹理与材质 |
| [Volume_Scattering.html](Volume_Scattering.html) | 第 11 章 体积散射 |
| [Light_Sources.html](Light_Sources.html) | 第 12 章 光源 |
| [Light_Transport_I_Surface_Reflection.html](Light_Transport_I_Surface_Reflection.html) | 第 13 章 光传输 I：表面反射 |
| [Light_Transport_II_Volume_Rendering.html](Light_Transport_II_Volume_Rendering.html) | 第 14 章 光传输 II：体积渲染 |
| [Wavefront_Rendering_on_GPUs.html](Wavefront_Rendering_on_GPUs.html) | 第 15 章 GPU 上的波前渲染 |
| [Retrospective_and_the_Future.html](Retrospective_and_the_Future.html) | 第 16 章 回顾与展望 |
| [Sampling_Algorithms.html](Sampling_Algorithms.html) | 附录 A 采样算法 |
| [Utilities.html](Utilities.html) | 附录 B 实用工具 |
| [Processing_the_Scene_Description.html](Processing_the_Scene_Description.html) | 附录 C 处理场景描述 |

## 本地浏览

在本仓库根目录执行

```
python -m http.server 8000
```

然后打开 <http://localhost:8000/4ed-zh/contents.html>。
中文页面沿用 `4ed/` 的插图，字体、Bootstrap、jeri 等公共资源从站点根目录加载。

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
python zh_tools/run.py build        # 生成页面并校验英文原文的往返转换
python zh_tools/run.py status       # 检查翻译进度
python zh_tools/run.py book-status  # 对照英文目录统计全书进度
python zh_tools/review.py           # 审校已保存的译文
python zh_tools/linkcheck.py        # 离线检查本地链接与锚点
```

多人翻译时，用 `python zh_tools/run.py chunks` 生成分块。
完成后用 `python zh_tools/run.py check <分块.zh.json>` 校验，再用 `apply` 导入。
工作流与术语见 [工具链说明](../zh_tools/README.md)和[翻译规则](../zh_tools/TRANSLATE.md)。

## GitHub Pages

仓库的 **Settings → Pages → Source** 设为 **GitHub Actions**。
每次推送 `zh` 分支时，[部署工作流](../.github/workflows/pages.yml)都会重新生成和检查译本，
再发布第四版的中英文页面及其共用资源。站点首页进入中文目录。
也可以在 **Actions** 页手动运行工作流。

可在本地预览同一份部署包。将 `--base-path` 设为项目站点的 URL 子路径，
并使用空目录作为打包目标。如果站点直接部署在域名根路径，可省略 `--base-path`。

```sh
python zh_tools/stage_pages.py _shots/pages/pbr-book-website-zh --base-path /pbr-book-website-zh
python zh_tools/linkcheck.py --root _shots/pages/pbr-book-website-zh --base-path /pbr-book-website-zh
python -m http.server 8000 --directory _shots/pages
```

然后打开 <http://localhost:8000/pbr-book-website-zh/>。

## 许可

原书内容 © 2004-2023 Matt Pharr, Wenzel Jakob, Greg Humphreys，
以 [CC BY-NC-ND 4.0](../LICENSE.txt) 发布。本译文是对该内容的非商业性翻译，同样遵循该许可。
