# zh_tools — 中译工具链（zhtrans）

`4ed-zh/` 里的页面**全部由脚本生成**，不要手改 HTML（会被覆盖）。
译文存放在 `zh_tools/work/*.json` 的 `zh` / `zh_strings` 字段里，那才是唯一的手写内容。

```
4ed/                 英文原版（只读）
    │  zhtrans extract
    ▼
zh_tools/work/*.json 每页的翻译单元 {id, en, zh, tags} + 框架字符串
    │  译者产出 work/chunks/cNN.zh.json，zhtrans apply 校验后并入
    │  zhtrans render
    ▼
4ed-zh/*.html  ── postprocess ── typography ── navigation
```

## 命令

在仓库根目录运行（`run.py` 负责把 `zh_tools/` 放进 `sys.path`）：

```
python zh_tools/run.py status          # 翻译进度（哪些页还没译完）
python zh_tools/run.py book-status     # 对照英文目录统计全书各章完成页数
python zh_tools/run.py build           # extract → strings → render → assets
                                       # → postprocess → typography → navigation
                                       # 最后自动做往返校验
python zh_tools/run.py verify          # 只做往返校验
python zh_tools/run.py chunks          # 生成 work/chunks/cNN.txt 给译者
python zh_tools/run.py check  <file>   # 校验完整分块，不写入
python zh_tools/run.py apply  <file>   # 整批校验通过后导入，可传多个文件
python zh_tools/run.py strings-todo    # 列出还没译的框架字符串
python zh_tools/review.py              # 审校已保存的译文，按单元标出问题
python zh_tools/linkcheck.py           # 离线检查已生成站点的本地链接与锚点
```

测试：`cd zh_tools && python -m unittest discover -s tests -t .`

## 设计要点

**唯一的不变量**：用英文单元重新拼装，必须与 `4ed/` 中的页面逐字节一致
（仅归一化空白）。`verify.py` 检查这一条，`build` 每次都跑。拆分、翻译、拼装、
链接改写全都建立在它之上，所以标记层面的回归不会静默通过。

**为什么自己写 HTML 扫描**：本书有两处会让朴素正则失效——

1. 脚注正文整个塞在 `title="…"` 属性里，而其中又含有 `<tt>`、`<a href="…">`，
   `<[^>]*>` 会在属性中间截断标签；
2. 属性里的内层标签会重新开启/闭合引号，`"([^"]*)"` 会在第一个内层引号处停住。

两种情况都会把英文原文漏到中文页面上（开发过程中真实发生过）。
`htmlscan.scan_tags()` 与 `attr_spans()` 是**唯一**允许用来遍历标记的入口。

**单元与占位符**：翻译单元保留普通文档标签（`<p>`、`<em>`、`<a href>`），
把体积大或不可译的对象换成占位符：

| 占位符 | 含义 | 存放位置 |
| --- | --- | --- |
| `{n}` | MathJax 公式、脚注按钮、`<script>`、注释 | `unit["tags"][n]` |
| `@@S<k>@@` | 属性文本（脚注 tooltip 等）、页面框架文字 | `page["strings"][k]` |

代码清单（`div.fragmentcode`）、片段名、行间公式（`div.displaymath`）
整块作为 `raw` 原样保留，不进入翻译。

**校验规则**（`validate.py`）：
- HTML 标签、属性、块级标签顺序和行内标签的嵌套关系须与原文一致。同一层级的行内元素可按中文语序调整。
- `{n}` 和 `@@S@@` 的重数须与原文一致，`@@S@@` 须在该页定义。
- 译文须非空，行内代码与参考文献条目沿用原文。
- 分块须覆盖分配给该块的全部单元，校验报错时本批译文不会导入。

英文残留为审校提示。人名、书名和技术缩写可按约定保留。

## 模块职责

| 模块 | 职责 |
| --- | --- |
| `layout.py` | 路径常量、已译页面清单 `PAGES`、页面 → 单元 id 前缀 |
| `htmlscan.py` | 引号感知的标签扫描、属性解析、元素配对 |
| `marking.py` | 占位符编码/解码 |
| `extract.py` | 英文页 → 翻译单元；重建时按 id 保留既有译文 |
| `validate.py` | 译文校验（结构、占位符、残留英文） |
| `chunking.py` | 按 ~1000–1500 词切块，生成译者文件 |
| `importer.py` | 校验并合并译者产物；导出缺失字符串 |
| `render.py` | 单元 → HTML 页面 |
| `strings.py` | 导航/脚注等框架文字的中英对照表 |
| `assets.py` | 中文字体栈样式表；不复制与原文相同的插图 |
| `postprocess.py` | `lang=zh-CN`、英文回链、断链回落到 `/4ed/` |
| `typography.py` | 中文标点与中西文间距清理 |
| `navigation.py` | 生成 `contents.html` 与 `index.html` |
| `verify.py` | 往返校验、进度统计 |
| `build.py` | 把上述步骤组合成可调用函数与完整构建 |
| `__main__.py` | 命令行入口 |

## 新增一页

1. 往 `layout.PAGES` 加页面路径，往 `layout.PAGE_KEYS` 加短前缀；
2. （可选）在 `chunking.SPLITS` 里定义切块范围，不定义则整页一块；
3. 需要的框架文字加进 `strings.py`；
4. `python zh_tools/run.py extract`，然后翻译、`apply`、`build`。

## 约定

- 译文风格与术语见 [TRANSLATE.md](TRANSLATE.md)。
- 并行翻译时每人负责独立的 `*.zh.json` 分块，合并时统一运行 `check`、`apply` 和 `build`。
- 插图与英文原版逐字节相同，因此**不复制**进 `4ed-zh/`，
  由 `postprocess.py` 把引用改写到 `/4ed/…`（仓库因此只有 1.6 MB 而不是 8.8 MB）。
- 尚未翻译的章节，链接自动回落到英文原版。
