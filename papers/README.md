# LLM Papers · Reading notes, benchmarks and reproducible examples

A paper can motivate a test without settling its outcome. The numbers in these worked examples come from the accompanying script. Each reading explains which observation would change the conclusion.

[Paper collection](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers.html) · [Methods, data and code](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/methods-and-benchmarks.html) · [Python checks](../examples/worked_examples.py) · [中文选题](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html)

Run `python examples/worked_examples.py` from the repository root, optionally followed by a slug such as `kivi`. No weights or third-party packages are required.

## Test-time compute and answer revision · 推理预算与答案修订

A query can be difficult even when a second attempt rarely helps. Estimate the additional success probability at two budgets before fitting a difficulty rule.

### [Scaling LLM Test-Time Compute Optimally](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-test-time-compute.html) · 2024 · ICLR 2025

Does the verifier change which problems deserve another attempt? 同预算推理时，先看追加一次采样对每道题的增益，再扣掉获得分配信号的成本。按题分配和多花预算是两种不同的解释。

[Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](https://arxiv.org/abs/2408.03314) · [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1b623663fd9b874366f3ce019fdfdd44-Abstract-Conference.html) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-test-time-compute.html#example)

### [Learning How Hard to Think](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-learning-how-hard.html) · 2024 · ICLR 2025

Which input gains more from another sample? 首答准确率最低的那组，可能恰好是追加采样最不划算的那组。把两档预算下的结果按题配对，才看得到边际收益。

[Learning How Hard to Think: Input-Adaptive Allocation of LM Computation](https://arxiv.org/abs/2410.04707) · [Conference PDF](https://proceedings.iclr.cc/paper_files/paper/2025/file/ff414825df833edb8b1839e3d5d495e9-Paper-Conference.pdf) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-learning-how-hard.html#example)

### [Uncertainty-Aware Budget Allocation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-uab.html) · 2026

When does pilot disagreement overstate the value of more votes? 首轮票数平分时，分歧最大。若两派答案都错，分歧再大也不能告诉我们再采样会不会改对。

[Uncertainty-Aware Budget Allocation for Adaptive Test-Time Reasoning](https://arxiv.org/abs/2605.26849) · [Vote entropy and allocation procedure](https://arxiv.org/html/2605.26849v2) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-uab.html#example)

### [Self-consistency voting](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-self-consistency.html) · 2022

When do three reasoning paths buy no majority-vote gain? 三条推理路径若总在同一道题上犯同一个错误，多数票不会增加正确率。单条路径的准确率没有描述错误交集。

[Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) · [Paper PDF](https://arxiv.org/pdf/2203.11171) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-self-consistency.html#example)

## RAG evaluation and long-context evidence · 检索扰动、时效与证据覆盖

A correct passage can arrive too late in the ranking or refer to the wrong date. Separate corpus validity, retrieval, reading and refusal on the same question IDs.

### [RAG query robustness](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-rag-query-robustness.html) · 2025

Can a typo damage retrieval while Recall@5 stays perfect? 错别字把唯一相关文档从第 1 位推到第 5 位，Recall@5 仍然满分。只读第一段的下游系统却已经丢掉了证据。

[Investigating the Robustness of Retrieval-Augmented Generation at the Query Level](https://aclanthology.org/2025.gem-1.38/) · [BEIR benchmark and retrieval evaluation](https://github.com/beir-cellar/beir) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-rag-query-robustness.html#example)

### [HoH for outdated information in RAG](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-hoh.html) · 2025

Does retrieving the current passage remove the risk of stale answers? 检索结果里既有新规也有旧规时，命中新规和排除过期证据是两个可以同时核对的指标。

[HoH: A Dynamic Benchmark for Evaluating the Impact of Outdated Information on Retrieval-Augmented Generation](https://aclanthology.org/2025.acl-long.301/) · [HoH code and benchmark materials](https://github.com/0russwest0/HoH) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-hoh.html#example)

### [VersionRAG](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-versionrag.html) · 2025

When is retrieving the newest document the wrong decision? 在带生效日期的条文里，发布日期、查询日期和适用日期可能各不相同。先固定时间口径，再评估检索。

[VersionRAG: Version-Aware Retrieval-Augmented Generation for Evolving Documents](https://arxiv.org/abs/2510.08109) · [VersionRAG code and dataset links](https://github.com/jofulab/versionrag) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-versionrag.html#example)

### [UAEval4RAG](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-uaeval4rag.html) · 2025

How can two RAG systems refuse equally often and behave oppositely? 拒答率相同的系统，可能分别拒掉了全部无解问题和全部可答问题。把知识库有没有答案单独列出来，才看得见差别。

[Unanswerability Evaluation for Retrieval Augmented Generation](https://aclanthology.org/2025.acl-long.415/) · [UAEval4RAG construction and evaluation code](https://github.com/SalesforceAIResearch/Unanswerability_RAGE) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-uaeval4rag.html#example)

### [RULER](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-ruler.html) · 2024

How much joint evidence can two 80% retrieval rates guarantee? 两条线索各有八成召回，完整证据的覆盖率仍可相差二十个百分点。决定交集的是失败落在哪些题上。

[RULER: What's the Real Context Size of Your Long-Context Language Models?](https://arxiv.org/abs/2404.06654) · [RULER benchmark code](https://github.com/NVIDIA/RULER) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-ruler.html#example)

## Agent reliability and tool use · 智能体可靠性与工具调用

A retry can inherit a modified database. Replay from the same initial state before attributing success to a harness change.

### [τ-bench / tau-bench](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-tau-bench.html) · 2024

Does a higher average agent success rate imply repeatable success? 同样四次执行成功两次，成功可以集中在同一个任务，也可以分散在两个任务。换成连续两次都成功，结论就会分开。

[τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains](https://arxiv.org/abs/2406.12045) · [τ-bench tasks and evaluation code](https://github.com/sierra-research/tau-bench) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-tau-bench.html#example)

## Multilingual benchmark reliability · 多语言基准与分布变化

A shift in which problems are sampled can move the average before the model changes. Give each method the same held-out items and report the effect within matched levels.

### [MathBench](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mathbench.html) · 2024

Can an English sampling policy transfer to Chinese mathematics questions? 比较中英文数学题上的预算策略时，先对齐学段和题型。即使各层准确率完全相同，样本构成也会改变总分。

[MathBench: Evaluating the Theory and Application Proficiency of LLMs with a Hierarchical Mathematics Benchmark](https://arxiv.org/abs/2405.12209) · [MathBench data and evaluation code](https://github.com/open-compass/MathBench) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mathbench.html#example)

## Multi-image reasoning and ablations · 多图推理与消融

A joint-input gain can come from two interchangeable views. Align the item IDs for each ablation to see which predictions require both inputs.

### [MANTIS](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mantis.html) · 2024

Do equal single-image scores establish a need for both images? 两次单图消融都答对一半，可能是同一半，也可能恰好互补。没有逐题交集，就无法计算双图独有的成功数。

[MANTIS: Interleaved Multi-Image Instruction Tuning](https://arxiv.org/abs/2405.01483) · [MANTIS data and evaluation repository](https://github.com/TIGER-AI-Lab/Mantis) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mantis.html#example)

## MoE routing and normalization · 专家路由与归一化

The normalization denominator can move even if no additional expert output enters the numerator. Preserve both sums before the residual addition.

### [Mixtral of Experts](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mixtral.html) · 2024

Can a zero-output branch reverse the sign of a routed update? 即使新增分支的输出为零，只要分母纳入它的权重，原有专家的贡献就会缩小。共同残差可把这个缩放变成符号翻转。

[Mixtral of Experts](https://arxiv.org/abs/2401.04088) · [Mistral inference library](https://github.com/mistralai/mistral-inference) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mixtral.html#example)

## KV cache quantization and paging · KV 量化和分页复用

Group dimensions determine the quantization grid. Block boundaries determine reusable cache capacity. Neither quantity gives wall time on its own.

### [KIVI](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-kivi.html) · 2024

Why can the grouping axis matter more than the bit count? 同一列持续出现大值时，沿行定标会让小值和大值共用量程。先查分组轴，再比较量化位数。

[KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](https://arxiv.org/abs/2402.02750) · [KIVI implementation](https://github.com/jy-yuan/KIVI) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-kivi.html#example)

### [PagedAttention and vLLM](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-pagedattention.html) · 2023

How much of a shared prefix fits in reusable full blocks? 公共前缀增长一枚 token，有时一页也省不下，有时恰好补满一页。缓存策略决定部分页能否复用。

[Efficient Memory Management for Large Language Model Serving with PagedAttention](https://arxiv.org/abs/2309.06180) · [vLLM repository](https://github.com/vllm-project/vllm) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-pagedattention.html#example)

## Calibration and selective prediction · 分类校准与选择性作答

A post-hoc calibration change can move a confidence threshold without changing a greedy answer. Compare coverage as well as accuracy.

### [Temperature scaling for classification](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-temperature-scaling.html) · 2017

Can confidence calibration change a routing decision without changing the answer? 正温度缩放保留最大 logit 的位置，却可能让置信度跨过复核阈值。因此答案没有变，执行路径已经变了。

[On Calibration of Modern Neural Networks](https://arxiv.org/abs/1706.04599) · [Calibration example code](https://github.com/gpleiss/temperature_scaling) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-temperature-scaling.html#example)

## Fine-tuning and preference learning · 微调与偏好优化

A deployable update can fail a rank constraint. A preference can reverse relative to a new reference. Check the exact transformation between training and scoring.

### [LoRA adapter merging](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-lora.html) · 2021

Can two rank-one adapters always be merged at rank one? 两个秩一更新若分别改变正交方向，相加就需要两个方向。把合并结果压回原秩时，必须先看被删掉的奇异值。

[LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685) · [Microsoft LoRA code](https://github.com/microsoft/LoRA) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-lora.html#example)

### [Direct Preference Optimization](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-dpo.html) · 2023

Can a preferred answer have higher probability and a negative DPO margin? 策略给偏好答案三倍概率，若参考策略原本给了九倍，扣除参考优势后，偏好间隔仍然为负。

[Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://arxiv.org/abs/2305.18290) · [DPO reference code](https://github.com/eric-mitchell/direct-preference-optimization) · [Calculation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-dpo.html#example)
