# 《基于物理的渲染》第 4 版简体中文版

本译本涵盖前言、第 1–16 章和附录 A–C，共 163 页。译文与英文原版逐段对应，保留公式、插图、代码清单和交叉引用。中文页面顶部的 **English** 链接可打开对应的原文。

- [在线阅读中文版](https://bwfuanvzywth.github.io/pbr-book-website-zh/4ed-zh/contents.html)
- [中文目录（仓库中的 HTML）](contents.html)
- 英文书末资料：[参考文献](../4ed/References.html)、[代码片段索引](../4ed/Index_of_Fragments.html)、[标识符索引](../4ed/Index_of_Identifiers.html)

## 本地阅读

在仓库根目录运行以下命令，然后打开 <http://localhost:8000/4ed-zh/contents.html>。
中英文版共用 `4ed/` 中的插图，以及仓库根目录的样式、字体和交互式图像查看器。

```sh
python -m http.server 8000
```

## 维护译文

段落译文保存在 `zh_tools/work/*.json` 的 `unit.zh` 字段，导航和脚注等框架文字保存在 `zh_strings`。在这些 JSON 中修改译文，再重新生成 `4ed-zh/` 中的 HTML。译文保留代码标识符、代码片段名以及参考文献条目的英文原文。

从仓库根目录运行以下命令。`status` 统计译本范围内的翻译单元，`book-status` 按英文目录统计页面，也包含以英文提供的参考文献和两个索引。

```sh
python zh_tools/run.py status
python zh_tools/run.py book-status
python zh_tools/run.py build
python zh_tools/review.py
python zh_tools/linkcheck.py
python -m unittest discover -s zh_tools/tests -t zh_tools
```

`build` 会重新生成中文页面，并校验工具链能从翻译单元还原英文原页。分块校验、导入流程和术语规则见[工具链说明](../zh_tools/README.md)和[翻译规则](../zh_tools/TRANSLATE.md)。

## GitHub Pages

仓库的 Pages 发布源为 **GitHub Actions**。推送 `zh` 分支会触发[部署工作流](../.github/workflows/pages.yml)，工作流会重新构建、检查并发布第四版的中英文页面及共用资源。也可在仓库的 **Actions** 页面手动运行。站点首页进入中文目录。

将部署包写入空目录即可在本地检查项目站点的 URL。`--base-path` 使用 Pages 地址中的项目路径。如果部署到域名根路径，可省略该选项。

```sh
python zh_tools/stage_pages.py _shots/pages/pbr-book-website-zh --base-path /pbr-book-website-zh
python zh_tools/linkcheck.py --root _shots/pages/pbr-book-website-zh --base-path /pbr-book-website-zh
python -m http.server 8000 --directory _shots/pages
```

然后打开 <http://localhost:8000/pbr-book-website-zh/>。

## 原书与许可

译文基于 [*Physically Based Rendering: From Theory to Implementation* 第 4 版在线原书](https://pbr-book.org/4ed/contents.html)。原书内容 © 2004–2023 Matt Pharr、Wenzel Jakob 和 Greg Humphreys，采用 [CC BY-NC-ND 4.0](../LICENSE.txt) 许可。
