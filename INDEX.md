# 大模型论文精读与评测 · Twinkle 索引

[首页](README.md) · [English](INDEX.en.md) · [在线复算 / Interactive Space](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle)

## 按目的找入口

| 我要做什么 | 从这里开始 | 证据状态 |
|---|---|---|
| 查某个想法已有谁做过 | [双语检索](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work) · [完整目录](index/OVERLAP.md) · [CSV](index/overlap.csv) | 逐条区分直接先例、部分重合、背景，以及实际核对范围 |
| 选一个值得反驳的问题 | [大问题专区 / Big Questions](BIG_QUESTIONS/README.md) | 6 个研究问题，每页区分先例、待检验项和放弃条件 |
| 把问题落到模型上 | [20 项数学与工程子问题](BIG_QUESTIONS/EXTENSIONS.md) | 研究义务和对照清单 |
| 核对哪些已有先例 | [63 份来源](index/SOURCES.md) · [可下载 CSV](index/sources.csv) | 30 份定位到正文，33 份按摘要筛查 |
| 研究同一句话背后的不同依据 | [神经症的定义与模型](index/NEUROSIS.zh-CN.md) · [双语 CSV](index/neurosis-sources.csv) | 独立专题，61 条阅读材料，区分原典、数学重写与待验假说 |
| 检索更新 | [检索记录](index/SEARCH_LOG.md) | 44 条定向检索式，含原 35 条和新增 9 条 |
| 从一个细节开始做实验 | [补读与回放案例](index/REVIEW_CN.md) | 设计和可证伪条件，等待实际数据 |
| 回查早期专题 | [历史题名目录](index/ARCHIVE_INDEX.md) | 只列旧研究题名和文件标识 |
| 验算公式 | [F1–F4 数学基础](FOUNDATIONS.md) · [Python](examples/twinkle.py) · [测试](tests/test_twinkle.py) | 初等推导与有限精确检查 |
| 设计独立评测 | [实验协议](EVALUATION.md) · [选择表](examples/decisions.csv) · [终值表](examples/outcomes.csv) | 样例数据为合成数据 |

## 问题与来源交叉索引 / Question to source map

下表的字母数字是[文献索引](index/SOURCES.md)中的来源编号。T0–T5 是问题编号。F1–F4 是推导编号。

| 问题 | 起点文献 | 最先应该做的对照 |
|---|---|---|
| [T0 线索](BIG_QUESTIONS/T0.md) | N1–3, N14–17, C3–4 | 换成同文档同类位置 |
| [T1 行动](BIG_QUESTIONS/T1.md) | I1–4, D2, N12–13 | 给简单规则同样的信号 |
| [T2 时刻](BIG_QUESTIONS/T2.md) | TR1–5, TR8, C7 | 计入信号读出和传输时间 |
| [T3 机会](BIG_QUESTIONS/T3.md) | D1, D4, TR10–11, R8–10 | 等到最后可行时刻再行动 |
| [T4 纠错](BIG_QUESTIONS/T4.md) | R1–7, R11–15, D5–6 | 两方都有权补读，额外重算要付费 |
| [T5 发现](BIG_QUESTIONS/T5.md) | N3–11, N17 | 抹去标记，返还全部探索资源 |

## What is in scope?

Read the [bilingual question briefs](BIG_QUESTIONS/README.en.md) first. The [source catalogue](index/SOURCES.en.md) is a targeted screen, with direct source links. The [historical catalogue](index/ARCHIVE_INDEX.md) is a title-only finding aid. Only the [finite examples and paired calculator](EVALUATION.md) are executable results in this release. The open discovery protocol is a proposal.
