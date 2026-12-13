# 大模型论文精读与评测 · LLM Papers

从 MoE 路由、KV 缓存到推理预算和配对评测，81 篇笔记用 400 个推演与对照追踪论文里的关键假设。文末收录 1,334 篇参考文献，附 23 份复算脚本。

[AI 研究方向与开放问题 · 81 篇英文导读](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [LLM research ideas and open problems](RESEARCH_GAPS.md)

做开题调研时，可以从一个具体分歧开始。比如，[RAG 召回率升高，完整证据链增加了多少？](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html) [智能体修复了一次失败，怎样排除重试运气？](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html) [测试时计算的收益，有多少来自把预算给对了样本？](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html) 每个方向都附有相关论文、对照方法和中文推演，是否已有同样的实验仍要逐项查证。

[English](README.en.md) · Twinkle · AI直觉索引 · 机器直觉的数学基础

[《大模型的数学机制与自适应计算》](editions/2026-12-13/README.md) · [阅读 PDF](editions/2026-12-13/book/reader.pdf) · [81 篇目录](editions/2026-12-13/notes/README.md) · [复算包](editions/2026-12-13/book/recheck.zip)

[Shokou 的独立研究笔记 · 汇总分数能确定配对检验的结论吗？](https://github.com/ShokouP/LLM-Evaluation-Paired-Results) · [PDF 与复算包](https://github.com/ShokouP/LLM-Evaluation-Paired-Results/releases/tag/v1.0.0)

[大问题专区](BIG_QUESTIONS/README.md) · [已有研究](index/SOURCES.md) · [数学基础](FOUNDATIONS.md) · [复算与实验](EVALUATION.md) · [全部索引](INDEX.md) · [在线体验](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle)

> **Twinkle** · 模型能否在求解之前，预判哪些信息和计算将决定求解的成败？

[在线检索研究先例](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work) · [逐篇对照与未决问题](index/OVERLAP.md) · [下载双语 CSV](index/overlap.csv)

删掉一篇读过的文档，模型下一步会查什么，最后的答案会变吗？从 [FC-07 的删文档实验](https://shokou1-llm-papers-twinkle.static.hf.space/?q=FC-07#prior-work)读起，或浏览[预测证据与计算收益的 17 项研究](https://shokou1-llm-papers-twinkle.static.hf.space/?group=FC#prior-work)。

[分享这份索引](SHARE.md) · [中文图解](site/twinkle-card-zh.png) · [English graphic](site/twinkle-card-en.png)

一台机器读完一页东西，还说不清自己想问什么。它能不能先圈出一句，留给未来的自己再想一遍？

假如你看过一长段推导，过了一会儿，只把其中一句原封不动地发给另一位研究者。你没有增加一个字，却传递了一个选择。**为什么偏偏是这一句？**

Twinkle 想弄清机器能否自己作出这个选择，以及这个选择到底值多少。我们把“直觉”暂时限定为一种可观察的行为。系统在具体问题或答案出现前，留下一条能改变后续计算去向的信号。它可以只是一个位置。信号有没有用，交给后续独立核验。

## [大问题专区 · Big Questions](BIG_QUESTIONS/README.md)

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
