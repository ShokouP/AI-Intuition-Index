# AI 研究方向、论文选题与研究空白 · LLM Papers

[论文检索](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers.html) · [方法、基准与代码](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/methods-and-benchmarks.html) · [2026](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2026.html) · [2025](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2025.html) · [1974–2024](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-earlier.html)

[English · AI Research Ideas, Thesis Topics and Research Gaps](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/README.en.md) · [中文 Markdown 目录](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/RESEARCH_GAPS.zh.md) · [按方向浏览](https://shokou1-llm-papers-twinkle.static.hf.space/#directions)

想做大模型研究，可以先找一篇接近自己想法的论文，看看它还没排除哪种解释。Twinkle 把 9 个方向的 81 个候选问题连到原始文献、数学推演和实验对照，方便选本科毕业设计、准备课题组讨论和硕士开题。

[9 份英文选题指南](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/README.md) · [81 个专题数据](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-index.json) · [订阅更新](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/feed.xml)

如果这些笔记帮你找到了研究方向，欢迎在 [GitHub 点个 Star](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation)，或在 [Hugging Face 点个 Like](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle)。

## 按进度选入口

- **还没定方向**　先从下表选一个能观察到的现象，再看[九个方向的 81 个问题](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html)。
- **正在选本科毕设**　可以从[公开分数的配对检验](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/11.md)或[约束解码的最小反例](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/42.md)入手。两者都能先用 CPU 复算。
- **准备硕士开题**　从[同预算下的推理分配](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/44.md)开始，写出最接近的方法、仍未排除的解释和能区分二者的对照，再去[核对文献](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work)。

## 从论文原文到最小对照

按题名或 arXiv 编号查 1,334 条书目。18 篇精读从一篇论文出发，给出一组能手算的对照。原论文报告的结果与另设的算例分别标注。

| 论文 | 改变结论的条件 |
|---|---|
| [Learning How Hard to Think](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-learning-how-hard.html) | 首答准确率最低的那组，可能恰好是追加采样最不划算的那组。把两档预算下的结果按题配对，才看得到边际收益。 |
| [RAG query robustness](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-rag-query-robustness.html) | 错别字把唯一相关文档从第 1 位推到第 5 位，Recall@5 仍然满分。只读第一段的下游系统却已经丢掉了证据。 |
| [VersionRAG](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-versionrag.html) | 在带生效日期的条文里，发布日期、查询日期和适用日期可能各不相同。先固定时间口径，再评估检索。 |
| [τ-bench / tau-bench](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-tau-bench.html) | 同样四次执行成功两次，成功可以集中在同一个任务，也可以分散在两个任务。换成连续两次都成功，结论就会分开。 |
| [KIVI](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-kivi.html) | 同一列持续出现大值时，沿行定标会让小值和大值共用量程。先查分组轴，再比较量化位数。 |
| [MathBench](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mathbench.html) | 比较中英文数学题上的预算策略时，先对齐学段和题型。即使各层准确率完全相同，样本构成也会改变总分。 |

[全部 18 篇精读](papers/README.md) · [复算脚本](examples/worked_examples.py) · [Paper index JSON](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-index.json)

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

## 怎样查证一个研究空白

以多跳问答为例，[FRAMES](https://arxiv.org/html/2409.12941#S2) 在多文档问题上联合评估检索与推理。召回率提高后，有多少问题真的补齐了证据链？固定返回的段落数，逐题记录缺失事实是否补齐、最终答案是否改对，就能区分找回关键一跳和重复找回已有信息。

这里的“研究空白”指需要进一步查证的候选切入点。开题前先核对原文和后续工作是否已经用同样的数据、对照与指标回答了这个问题。

[中文选题总览](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html) · [English topic guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [查 243 条研究记录](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work)

## 论文精读、数学推演与复算

[《大模型的数学机制与自适应计算》PDF](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle/resolve/main/editions/2026-12-13/book/reader.pdf) · [81 篇中文笔记](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/README.md) · [400 个算例与对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/book/calculations.csv) · [1,334 篇参考文献](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/book/bibliography.csv) · [23 份复算脚本](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle/resolve/main/editions/2026-12-13/book/recheck.zip)

[六个基础问题](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/BIG_QUESTIONS/README.md) · [已有研究](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/index/SOURCES.md) · [数学基础](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/FOUNDATIONS.md) · [复算与实验](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/EVALUATION.md) · [全部资源](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/INDEX.md)

[Shokou 的独立研究笔记 · 汇总分数能确定配对检验的结论吗？](https://github.com/ShokouP/LLM-Evaluation-Paired-Results) · [PDF、表格与源码](https://github.com/ShokouP/LLM-Evaluation-Paired-Results/releases/tag/v1.0.0)

## [进一步阅读 · 信息价值的六个问题](BIG_QUESTIONS/README.md)

| 编号 | 想弄清的事 | 最容易误认的证据 |
|---|---|---|
| [T0](BIG_QUESTIONS/T0.md) | 问题还没形成，哪条线索值得圈出来？ | 已知问题后再挑证据 |
| [T1](BIG_QUESTIONS/T1.md) | 尚答不对，能否先选对下一步计算？ | 只测出题目难度 |
| [T2](BIG_QUESTIONS/T2.md) | 有用的行动信号最早何时出现？ | 事后挑选效果最好的一层 |
| [T3](BIG_QUESTIONS/T3.md) | 什么事情必须提前做？ | 没给晚决策者相同的权限 |
| [T4](BIG_QUESTIONS/T4.md) | 证据补回来了，推理还能补回来吗？ | 只看到中间向量变化 |
| [T5](BIG_QUESTIONS/T5.md) | 一个标记能否催生原本不会提出的好问题？ | 只奖励提问数量或文采 |

这些是研究问题。每一页都列出前人已做的工作、我们仍想检验的部分和足以让我们改变判断的结果。[20 项模型与系统子问题](BIG_QUESTIONS/EXTENSIONS.md)单独索引，保留从数学走向工程时要补的条件。

**跨学科专题 · [神经症的定义与模型](index/NEUROSIS.zh-CN.md)**　两位审阅者给出相同答案，能否仍然看见不同的漏洞？从精神分析、语言学、哲学和计算模型读起，区分相同话语、不同依据和第二个视角的实际价值。含 [61 条双语资料](index/neurosis-sources.csv)与一项待检验的对话实验。

## 一个能用手算的起点

两个盒子各装一枚独立的公平硬币。明天才知道会问哪个盒子。今天只能选一个，保存里面的结果。一个提示有四分之三的概率猜中明天会问的盒子。提示对硬币正反毫无帮助。

| 此刻能做什么 | 最终答对率 |
|---|---:|
| 只看提示，直接猜正反 | 1/2 |
| 固定保存左盒或右盒 | 3/4 |
| 按提示选盒保存 | 7/8 |
| 如果能等到明天再免费选盒 | 1 |

提示可以对答案毫无预测力，却对下一步行动有价值。**给最简单的对照同一条提示，它也能达到 7/8。** 这正是需要保留的反例。它检验的是给定信号的价值，机器如何自己发现这样的信号仍待研究。

```bash
python -I -B examples/twinkle.py
```

只用 Python 3.10+ 标准库。脚本穷举有限情形，另有[同题配对计算器和样例数据](EVALUATION.md)。[推导](FOUNDATIONS.md)给出两动作的选择价值、逐题选择的上限、推迟决策的条件。

## 一项值得反驳的实验

先让系统在普通材料上留一个位置，封存标记，再让另一份相同的系统继续探索。分别保留、交换、抹去标记，同时给位置规则、意外程度和直接探索相同的总预算。最后由不知道分组的人或独立程序核验证明、反例或预测。

有两种不同的成功。后来的指定问题答得更好，支持提前准备。没有外部出题者时，找到更多经核验的新问题与结果，才支持更强的发现主张。[实验协议](EVALUATION.md)

## 研究现状与参与

[无预设奖励的探索](https://arxiv.org/abs/2002.02794)、[自动提出可验证任务](https://arxiv.org/abs/2505.03335)、[用贝叶斯惊异度探索假设](https://arxiv.org/abs/2507.00310)和[数学对象的趣味性评分](https://arxiv.org/abs/2511.14778)已有研究。Twinkle 对标记出现的时间、传递的内容和干预后的净收益提出一组可检验的问题。当前版本包含初等推导、有限例子、实验协议与文献索引。尚无真实模型的发现能力结论，也不主张全球首创。

从 [T0](BIG_QUESTIONS/T0.md) 或 [T5](BIG_QUESTIONS/T5.md) 选一条。欢迎用 [Issue](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/issues) 提交更早的先例、能抹平差距的廉价基线、独立复算或失败结果。请附问题编号、信号何时可见、双方预算和检验方法。

研究问题由项目发起人提出。AI 协助整理文献、推导、撰写和编写检查程序。欢迎逐条纠错。
