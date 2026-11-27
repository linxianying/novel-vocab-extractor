# 英文小说高频难词总结工具 (`novel-vocab-extractor`)

从英文原版小说中自动提取「**书中高频出现 + 真正值得背诵的困难词汇**」，并附上原文语境例句。提供**纯静态网页版**与**零依赖 Python 命令行版**两种方式。

## 核心能力

- **多格式解析**：
  - 网页版（`index.html`）：支持 `.txt` / `.epub` / `.md` / `.html`，纯浏览器本地运行（内置纯 JS EPUB 解压解析，无需后端、不上传隐私文件）。
  - 命令行版（`novel_vocab.py`）：额外支持 `.docx`，仅使用 Python 3.10+ 标准库，零第三方依赖。
- **词形还原与归并**：将过去式、进行时、复数及常见不规则变形（如 `forbade/forbidden → forbid`、`crept → creep`）合并统计总频次。
- **分级基础词过滤**：内置 `B1+ 进阶` / `B2+ 原版精读推荐` / `C1+ 高阶文学难词` 三档门槛，同时过滤基础词的透明派生词。
- **专有名词自动识别**：基于句中大写特征自动识别并过滤小说人名与地名（如 `Gatsby`、`Buchanan`、`Hogwarts` 等）。
- **点击单词行即查中文翻译**：点击任意单词行可展开释义卡片，内置 250+ 常见小说文学难词离线词典（0 延迟秒出），其余任意生词自动联网查询中文释义与音标并本地缓存；支持单词朗读、单句例句翻译及手动自定义释义。
- **原文例句与多格式导出**：自动挑选长度适中的原书例句并高亮目标词，支持导出含中文释义的 **Markdown 表格**、**CSV**、**Anki 卡片包 (`.tsv`)** 及 **AI 查词提示词清单**。

---

## 用法 1：网页版（双击即用 / GitHub Pages）

直接用浏览器打开根目录的 `index.html`，拖入 `.txt` 或 `.epub` 英文小说即可开始分析；也可以在仓库的 **Settings → Pages** 中将 Source 设为 `main` 分支根目录一键发布在线版。

---

## 用法 2：Python CLI 命令行版

需要 Python 3.10+，无需 `pip install` 任何依赖：

```bash
# 提取整本 EPUB 小说的高频难词，输出 Markdown 报告
python3 novel_vocab.py book.epub --level b2 --min-freq 3 --top 80 -o vocab.md

# 导出 Anki 卡片包 (.tsv)
python3 novel_vocab.py book.txt --format anki --min-freq 5 -o anki_deck.tsv

# 导出 JSON 或 CSV
python3 novel_vocab.py book.docx --format json -o vocab.json
python3 novel_vocab.py book.txt --format csv -o vocab.csv
```

### 常用参数

| 参数 | 默认值 | 说明 |
|---|---|---|
| `--level` | `b2` | 难度门槛：`b1` / `b2` / `c1` |
| `--min-freq` | `3` | 最低出现次数 |
| `--top` | `80` | 最多输出词条数量 |
| `--sort` | `score` | 排序方式：`score`（频次×难度综合）/ `freq` / `difficulty` |
| `--keep-proper-nouns` | 关闭 | 保留人名、地名等专有名词 |
| `--format` | `md` | 输出格式：`md` / `json` / `csv` / `anki` |
| `-o, --output` | 标准输出 | 将结果写入指定文件 |
