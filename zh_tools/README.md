# zh_tools — 第 2 章中译的生成管线

`4ed-zh/*.html` 全部由脚本从 `zh_tools/work/*.json` 生成。
**不要直接编辑 `4ed-zh/*.html`**，重新生成会覆盖。

## 数据流

```
4ed/Monte_Carlo_Integration*         英文原文
        │ build.py
        ▼
zh_tools/work/<slug>.json            每个可译单元 {id, en, zh}
        │ strings_zh.py              页面框架 + 脚注 tooltip 的中文
        │ render.py
        ▼
4ed-zh/*.html ── site.py ── postprocess.py ── typography.py ── toc.py
```

一条命令跑完：

```
python zh_tools/build_all.py
```

最后一步会执行 `verify_roundtrip.py`：把每个单元的中文回置为英文后重新渲染，
必须与 `4ed/` 原文**逐字节一致**（已归一化空白），以此证明拆分/拼装没有损坏任何标记。

## 单元格式

`work/<slug>.json`：

```json
{"page": "...", "parts": [
   {"t": "raw", "h": "<原样 HTML>"},
   {"t": "region", "blocks": [
      {"t": "raw",  "h": "<原样 HTML>"},
      {"t": "unit", "id": "basics-u12", "en": "<带标记英文>", "zh": "<带标记中文>",
       "tags": ["<svg …>…</svg>", "<button …>…</button>"]}
   ]}
 ],
 "strings":    {"S3": "Monte Carlo: Basics"},
 "zh_strings": {"S3": "蒙特卡洛：基础"}}
```

- 单元文本里保留普通 HTML 标签（`<p>`、`<em>`、`<a href>`…），
  但体积大的对象被替换为占位符：`{n}` → `tags[n]`（MathJax SVG、脚注按钮、脚本、注释），
  `@@S<k>@@` → `strings["S<k>"]`（属性文本与页面框架文字）。
- 代码清单（`div.fragmentcode`）、片段名（`div.fragmentname`）、行间公式
  （`div.displaymath`）整体作为 `raw` 块原样保留，不参与翻译。

**关键点**：扫描 HTML 必须使用 `zh_common.scan_tags()` 这种**引号感知**的扫描器。
本书脚注把 HTML 塞进了 `title="…"`（例如 `title="…<tt>pbrt</tt>…"`），
用 `<[^>]*>` 这类朴素正则会在属性中间截断标签，把英文原文漏到页面上。

## 分工翻译

```
python zh_tools/chunks.py                       # 生成 work/chunks/cNN.txt + cNN.ids.json
#   cNN.txt 里每个单元形如 [basics-u12] <p>…</p>，下面列出各占位符的含义
#   翻译者按 zh_tools/TRANSLATE.md 的规则产出 cNN.zh.json
python zh_tools/check.py work/chunks/cNN.zh.json   # 只校验，不写入
python zh_tools/apply.py work/chunks/cNN.zh.json   # 校验通过后写入 work/*.json
```

`apply.py` / `check.py` 会拒绝：标签结构改变、占位符集合改变、未知的 `@@S@@` 引用、空译文。
"leftover English" 只作为警告（`<tt>` 里的标识符、人名、书名属正常保留）。

## 脚本

| 脚本 | 作用 |
| --- | --- |
| `zh_common.py` | 路径常量、引号感知的标签扫描、JSON 读写 |
| `build.py` | 把英文页拆成 raw / unit；按 id 保留既有译文 |
| `strings_zh.py` | 页面框架与脚注 tooltip 的中英对照表 |
| `chunks.py` | 生成给译者看的 chunk 文件 |
| `check.py` | 校验单个 `cNN.zh.json` |
| `apply.py` | 校验并导入译文 |
| `render.py` | 拼装 `4ed-zh/*.html` |
| `site.py` | 复制页面引用的图与 CSS（中文字体栈） |
| `postprocess.py` | `lang="zh-CN"`、`English` 回链、断链回落到 `/4ed/` |
| `typography.py` | 中文标点与中西文间距清理 |
| `toc.py` | 生成 `4ed-zh/contents.html` 与 `index.html` |
| `verify_roundtrip.py` | 往返一致性校验 |
| `review.py` | 列出各页残留英文 |
| `linkcheck.py` | 本地链接检查（需本地服务器） |
