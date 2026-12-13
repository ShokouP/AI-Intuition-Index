# 大模型的数学机制与自适应计算

**论文精读与机制推演笔记**　·　Twinkle 研究资料　·　2026 年 12 月 13 日

[阅读 PDF](book/reader.pdf) · [81 篇目录](notes/README.md) · [Word 可编辑稿](book/reader.docx) · [完整 Markdown](book/reader.md) · [下载分篇与复算包](book/reader-kit.zip)

同样多调用一位专家，为什么一次加分、一次减分？同样是第二遍推理，总分提高时能否算出有多少答案被改坏？同一批多图问题上，删哪张图都降分，是否说明每一题都得看全所有图片？沿着原论文的公式、推导和最小反例，可以定位改变结论的那一步。

| 阅读路径 | 从这里开始 |
|---|---|
| 模型机制 | [入选集合与分母](notes/03.md) · [分块注意力](notes/33.md) · [梯度累积](notes/54.md) |
| 推理与验证 | [两遍推理的翻转](notes/21.md) · [自洽投票何时停](notes/45.md) · [验证证明树](notes/63.md) |
| 研究与评测 | [智能体改动的对照](notes/68.md) · [多图证据](notes/76.md) · [榜单重排](notes/81.md) |
| 新增复核 | [共同初答、缺失配对与精确检验](audit/README.md) · [复算程序](audit/paired_audit.py) |

## 从书中找到文献和脚本

轻量版共 325 页，包含 81 个专题、400 个推演或对照条目。第 154 页起是复算速查表，第 162 页起是 1,334 篇参考文献。文献核对深度分别标明，1,076 篇按摘要筛读。新增的配对评测复核单独列出，未改动已交付的书稿。

- [文献总目](book/bibliography.csv)列出每篇论文与专题的关系、核对范围和原文入口。
- [原文来源与校验记录](book/paper-sources.csv)中，附件名和附件状态描述本地核验用的副本。公开版保留来源链接、版本与校验值，不含论文原件或嵌有原件的合订本。两篇撤回稿保留历史标识，Young 的检查点论文列出 DOI。
- [条目索引](book/calculations.csv)将 400 条记录对应到小节与脚本。下载[复算包](book/recheck.zip)并解压，在解压目录运行 `python -B run_all.py`。23 份脚本使用 CPU，核对各自的有限枚举、算术和标记。合成反例与论文实验结果分列。

## 年度题录与检索材料

| 下载 | 内容 |
|---|---|
| [2025 年题录](catalog/arxiv-2025.zip) | 284,486 条，含编号、题名、分类与链接 |
| [2026 年题录](catalog/arxiv-2026.zip) | 372,096 条，快照可见范围截至 2612.17347 |
| [主题筛选](catalog/luna-selection.zip) | 关键词、候选条目、匹配字段与两年窄筛结果 |
| [架构检索](catalog/arch-selection.zip) | 按来源通道整理的题录及检索记录 |

年度题录覆盖跨学科来源，不能当作大模型论文的数量。[arXiv](https://arxiv.org/) 与[固定版本的题录镜像](https://huggingface.co/datasets/labofsahil/arXiv-metadata-Dataset/tree/cbb0d184af1a596418a488432906a8689840be3b)用于定位来源。完整摘要、下载分片和浏览器环境均未打包。

## 历次版本和编写材料

| 下载 | 包含的工作 |
|---|---|
| [200 条初版](archive/twinkle-200.zip) · [200 条第二版](archive/twinkle-200-v2.zip) | 双语读本、主题索引、可离线查看的资料和复算示例 |
| [编写和筛选程序](archive/editions-source.zip) | 两版内容源文件、检索脚本、计算记录与筛选说明 |
| [81 专题编写资料](archive/reader-source.zip) | 初稿、修订稿、补充书目、核查记录和生成程序 |
| [Twinkle 研究资料](archive/twinkle-research.zip) | 双语索引、理论基础、交互示例、检索复核和分享图文 |

历史稿保留各自版本的编号、表述与适用范围。部分编写程序依赖本地原始题录、字体与排版工具，复核书中的数值可直接使用上面的独立复算包。[SHA-256 清单](SHA256SUMS.txt)覆盖本目录其余文件。

## English guide

[Mathematical Mechanisms and Adaptive Computation in Large Language Models](book/reader.pdf) is a Chinese collection of 81 research notes with 400 worked examples and comparisons. The [earlier bilingual edition](archive/twinkle-200-v2.zip) includes the English reading materials. The [new paired-evaluation note](audit/README.md) comes with a standalone Python script. It computes exact ranges of paired test results compatible with published correction counts. The public archive provides citations and checksums, with no third-party paper PDFs or bundled model weights.

[GitHub](https://github.com/ShokouP/AI-Intuition-Index/tree/main/editions/2026-12-13) · [Hugging Face](https://huggingface.co/spaces/Shokou1/Twinkle/tree/main/editions/2026-12-13)
