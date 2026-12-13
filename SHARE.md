# Twinkle · LLM Papers · 大模型论文精读与评测

[中文](#中文) · [English](#english) · [GitHub](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation) · [Hugging Face](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle)

## 中文

[![Twinkle 两盒硬币算例。提示有 75% 的概率猜中盒号，固定选盒的最终答对率是 3/4，按提示选盒是 7/8。](site/twinkle-card-zh.png)](https://shokou1-llm-papers-twinkle.static.hf.space/)

[下载中文图卡 · 1200 × 630](https://raw.githubusercontent.com/ShokouP/LLM-Papers-Math-and-Evaluation/main/site/twinkle-card-zh.png) · [在线试算](https://shokou1-llm-papers-twinkle.static.hf.space/) · [查看推导](FOUNDATIONS.md)

### 可直接引用的短介绍

> 模型能否在求解之前，预判哪些信息和计算将决定求解的成败？一条线索可以丝毫不透露硬币正反，却让你选对值得看的那一盒。Twinkle 用这个小例子追问，模型能否自己找到这样的线索。欢迎带着反例来读 [AI直觉索引](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation)。

**用一分钟复算。** 两枚独立公平硬币各放一盒。今天只能看一盒，明天才知道要答哪一枚的正反，两盒被问到的概率各半。选中就答对，选错只能猜。固定选盒的答对率为 1/2 + 1/2 × 1/2 = **3/4**。仅预测盒号的免费提示若有 75% 命中率，照着选就有 3/4 + 1/4 × 1/2 = **7/8** 的答对率。简单规则拿到同样的提示也能追平。这个算例测量的是给定提示的价值，模型能否自行发现提示仍待检验。

### 查先例，做反驳

1. [检索全部 243 条](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work)或[直达收益预测专题](https://shokou1-llm-papers-twinkle.static.hf.space/?group=FC#prior-work)。搜索 `FC-07`，看看一份看似无用的文档如何改变下一次搜索。再查 `FC-01`，了解为什么仍要与只看问题的选择器比较。
2. **先核对证据。** 截至 2026-12-12，定向检索收录的 53 条直接先例中有 40 条仅核过摘要。“直接”指具体机制或强对照。条目数量不等于独立实验数，索引也不能证明首创。[逐条核查](index/OVERLAP.md) · [双语数据](index/overlap.csv)
3. **尝试让优势消失。** 在看到答案前锁定要读的位置，再保留、交换或抹去标记。给固定位置、随机位置和直接探索相同总预算，把读提示的开销也算进去。若便宜规则追平，就报告追平的条件。[实验协议](EVALUATION.md) · [提交反例或遗漏文献](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/issues)

引用索引时可写作 [Twinkle · AI直觉索引，2026-12-12 版](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation)，并附条目编号。引用研究结论时请直接链接相应原文。

## English

[![Twinkle’s two-box calculation. A hint names the right box 75% of the time. Answer accuracy is 3/4 for a fixed box and 7/8 when following the hint.](site/twinkle-card-en.png)](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en)

[Download the English card · 1200 × 630](https://raw.githubusercontent.com/ShokouP/LLM-Papers-Math-and-Evaluation/main/site/twinkle-card-en.png) · [Try the calculation](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en) · [Read the proof](FOUNDATIONS.md)

### Short introduction to share

> Can a model anticipate which information and computations will determine success or failure before it solves a problem? A hint can tell you which coin to inspect while telling you nothing about heads or tails. Twinkle asks whether a model can find such hints on its own. Bring a counterexample to the [AI Intuition Index](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation).

**Check it in a minute.** Two boxes hold independent fair coins. Open one today. Tomorrow you learn which coin to report, with either box equally likely. A hit gives you the answer. A miss leaves you guessing. A fixed box gives 1/2 + 1/2 × 1/2 = **3/4** accuracy. A free hint predicting only the box with 75% accuracy gives 3/4 + 1/4 × 1/2 = **7/8** if followed. A simple rule with the same hint ties that score. The calculation measures the value of a supplied hint. Learning to find one remains an open test.

### Find a precedent and challenge the claim

1. [Search all 243 entries](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en#prior-work) or [open the value forecasting topic](https://shokou1-llm-papers-twinkle.static.hf.space/?group=FC&lang=en#prior-work). Search for `FC-07` to see how a seemingly useless document can redirect a later search. Then look up `FC-01` to see why a query-only baseline matters.
2. **Check the evidence.** This targeted search through 2026-12-12 includes 53 direct precedents, 40 screened only at abstract level. “Direct” refers to a specific mechanism or strong comparison. Entries can cover overlapping experiments. The catalogue establishes no priority claim. [Read by entry](index/OVERLAP.en.md) · [Bilingual data](index/overlap.csv)
3. **Try to erase the advantage.** Commit to a location before seeing the answer. Retain, swap or erase the mark. Give fixed positions, random positions and unguided exploration the same total budget, including the cost of reading the hint. Report when a cheap rule ties. [Protocol](EVALUATION.md) · [Submit a counterexample or missing source](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/issues)

Cite the catalogue as [Twinkle · AI Intuition Index, 2026-12-12 edition](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation) with the relevant entry ID. Cite individual findings through the linked original publications.
