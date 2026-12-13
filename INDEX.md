# AI 研究方向、论文选题与研究空白 · Twinkle

[论文检索](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers.html) · [方法、基准与代码](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/methods-and-benchmarks.html) · [2026](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2026.html) · [2025](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2025.html) · [1974–2024](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-earlier.html)

[中文选题总览](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html) · [English topic guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [查 243 条研究记录](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work)

[9 份英文选题指南](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/README.md) · [81 个专题数据](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-index.json) · [订阅更新](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/feed.xml)

## 大模型研究方向与候选论文选题

| 方向 | 可以继续追问的细节 | 先核对什么 |
|---|---|---|
| [RAG 与长上下文](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#retrieval) | [RAG 段落召回率提高后，多跳问题的证据链补全了多少？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/65.md) | 检索找回的段落更多，未必补上缺失的那一跳。 |
| [智能体与工具调用](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#agents) | [智能体修改后成功，是修复了故障还是重试恰好成功？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/68.md) | 重试成功，原因可能是工具给出了不同的结果。 |
| [大模型评测与数据污染](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#evaluation) | [论文只给改对和改错数，能否判断配对差异显著？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/11.md) | 相同的平均分差，可以对应相反的配对检验结论。 |
| [推理与测试时计算](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#reasoning) | [同一推理预算下，按题分配采样次数比随机分配好多少？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/44.md) | 同样的总预算，分给不同样本可能导致不同的收益。 |
| [多模态与视觉推理](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#multimodal) | [分别遮掉两张图，能否证明模型同时使用了两张图？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/76.md) | 两次单图遮挡少答对同样多的问题，受影响的可能是不同样本。 |
| [MoE 与自适应路由](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#routing) | [MoE 选中零输出专家，为什么最终预测也会变？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/03.md) | 零输出专家仍可能改变归一化分母。 |
| [高效推理与 KV 缓存](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#systems) | [共享前缀跨过分页边界后，实际少占多少缓存页？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/35.md) | 更长的共享前缀，不一定立即省下一页显存。 |
| [采样、解码与不确定性](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#decoding) | [受约束解码每步都合法，最终采样分布就正确吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/42.md) | 每一步都能合法续写，仍可能改变合法整串的相对概率。 |
| [训练、微调与偏好对齐](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#training) | [两份 LoRA 更新能无损合并到原来的秩吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/52.md) | 两份相同秩的更新，合并后可能需要更高的秩。 |

## 研究资料与复算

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
