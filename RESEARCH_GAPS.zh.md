# AI 研究方向、论文选题与研究空白 · 81 个候选问题

[论文检索](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers.html) · [方法、基准与代码](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/methods-and-benchmarks.html) · [2026](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2026.html) · [2025](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2025.html) · [1974–2024](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-earlier.html)

从 9 个大模型研究方向挑选论文课题。81 个候选问题按已有工作、尚待验证的假设和实验对照组织，附论文原文、中文推演和复算脚本。

[中文选题总览](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html) · [English topic guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [查 243 条研究记录](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work)

[9 份英文选题指南](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/README.md) · [81 个专题数据](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-index.json) · [订阅更新](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/feed.xml)

这里的“研究空白”指需要进一步查证的候选切入点。开题前先核对原文和后续工作是否已经用同样的数据、对照与指标回答了这个问题。

## RAG 与长上下文

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/rag-evaluation-research-ideas.md)

**已有工作**　FRAMES 将检索、推理和事实性放在同一批多文档问题上评估。 [Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation](<https://arxiv.org/html/2409.12941#S2>)

**可以检验的差异**　固定检索段落数，逐题记录完整证据链与最终答案的变化。补齐证据后仍答错的样本可以单独分析。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [RAG 段落召回率提高后，多跳问题的证据链补全了多少？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/65.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html) | [Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation](<https://arxiv.org/html/2409.12941#S2>) |
| [单条事实召回率能把多跳证据的联合命中率限制在什么范围？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/36.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/joint-evidence-recall.html) | [RULER: What's the Real Context Size of Your Long-Context Language Models?](<https://arxiv.org/abs/2404.06654>) |
| [混合检索会不会反复奖励同一份证据？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/64.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/hybrid-search-rank-fusion.html) | [Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods](<https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf>) |
| [智能体查一次记忆，是否还有足够的步数执行新方案？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/12.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-memory-query-cost.html) | [ViReSkill: Vision-Grounded Replanning with Skill Memory for LLM-Based Planning in Lifelong Robot Learning](<https://arxiv.org/abs/2509.24219>) |
| [记忆衰减到一半，离决策翻转还有多远？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/06.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/memory-decay-decision-margin.html) | [Using Fast Weights to Attend to the Recent Past](<https://arxiv.org/abs/1610.06258>) |
| [长提示词只改一处，后面的哪些循环状态还能复用？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/05.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-state-invalidation.html) | [Gated Delta Networks: Improving Mamba2 with Delta Rule](<https://arxiv.org/abs/2412.06464>) |

## 智能体与工具调用

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-agent-evaluation-research-ideas.md)

**已有工作**　ASSAY 在相同轨迹前缀上比较启用和关闭改动的后续表现。 [ASSAY: Testing Harness Edits Where the Agent Fails](<https://arxiv.org/abs/2612.17171>)

**可以检验的差异**　分别固定和刷新工具响应，比较两种条件下的修复与退化次数，检查改动是否依赖某次工具返回。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [智能体修改后成功，是修复了故障还是重试恰好成功？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/68.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html) | [ASSAY: Testing Harness Edits Where the Agent Fails](<https://arxiv.org/abs/2612.17171>) |
| [智能体何时该停止检索，直接作答？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/67.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-evidence-stopping.html) | [Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe](<https://arxiv.org/abs/2611.32884>) |
| [执行器的分数提高，能否说明改进器也在进步？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/69.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recursive-agent-improvement.html) | [Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?](<https://arxiv.org/abs/2612.14010>) |
| [智能体并行调用工具，端到端延迟能降多少？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/66.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-tool-critical-path.html) | [CATP-LLM: Empowering Large Language Models for Cost-Aware Tool Planning](<https://arxiv.org/html/2411.16313#S3.S1>) |
| [科研智能体换一个环境，上一阶段的交付物还能复用吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/70.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-agent-handoffs.html) | [Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?](<https://arxiv.org/abs/2612.17333>) |
| [智能体修改推理实现后，怎样独立检查数值正确性？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/71.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-independent-validation.html) | [Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](<https://arxiv.org/abs/2612.11567>) |
| [只用科研智能体留下的材料，能否独立复现报告里的结果？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/72.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/scientific-agent-reproducibility.html) | [AI4Sci-Bench: End-To-End Science Tasks for AI Agents](<https://arxiv.org/abs/2612.13502>) |
| [等待传感器确认状态稳定，最多值得花多久？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/15.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/settling-signal-value.html) | [Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World](<https://arxiv.org/abs/1703.06907>) |

## 大模型评测与数据污染

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-benchmark-reliability-research-ideas.md)

**已有工作**　DISC 报告了多种方法相对同一份初答的改对、改错数。 [Denoising Iterative Self-Correction: Structured Verification Loops for Reliable LLM Reasoning](<https://arxiv.org/abs/2606.21724>)

**可以检验的差异**　枚举符合表格的逐题分歧数，检查检验结论会不会变。若会变，找出最少还要报告哪一列。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [论文只给改对和改错数，能否判断配对差异显著？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/11.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mcnemar-aggregate-scores.html) | [Denoising Iterative Self-Correction: Structured Verification Loops for Reliable LLM Reasoning](<https://arxiv.org/abs/2606.21724>) |
| [大模型榜单的平均分差相同，排名翻转风险也一样吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/80.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-ranking-uncertainty.html) | [Statistical Significance Tests for Machine Translation Evaluation](<https://aclanthology.org/W04-3250.pdf#page=6>) |
| [测试请求的构成变化多少，大模型榜单的赢家会换位？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/81.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-benchmark-distribution-shift.html) | [Covariate Shift Adaptation by Importance Weighted Cross Validation](<https://www.jmlr.org/papers/volume8/sugiyama07a/sugiyama07a.pdf#page=4>) |
| [测试集原顺序得分最高，能否说明训练数据污染？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/18.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-contamination-order.html) | [Proving Test Set Contamination in Black Box Language Models](<https://arxiv.org/abs/2310.17623>) |
| [没有搜到反例，能把失败概率限制到多小？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/13.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/counterexample-search-coverage.html) | [Mathematical Discoveries from Program Search with Large Language Models](<https://github.com/google-deepmind/funsearch>) |
| [数据过滤后，怎样同时找回优质样本并估计误删率？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/07.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/data-filter-audit.html) | [DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](<https://arxiv.org/abs/2305.10429>) |
| [两个模型准确率相同，按样本路由最多能多答对多少？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/01.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paired-accuracy-overlap.html) | [Simulating Study Data to Support Expected Value of Sample Information Calculations: A Tutorial](<https://pmc.ncbi.nlm.nih.gov/articles/PMC8793320/>) |

## 推理与测试时计算

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/test-time-compute-research-ideas.md)

**已有工作**　Scaling LLM Test-Time Compute Optimally 研究了推理预算和问题难度之间的关系。 [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](<https://arxiv.org/abs/2408.03314>)

**可以检验的差异**　在等成本样本内打乱预算分配，保留每档调用总数。比较原策略、打乱策略和最佳可行固定策略。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [同一推理预算下，按题分配采样次数比随机分配好多少？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/44.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html) | [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](<https://arxiv.org/abs/2408.03314>) |
| [怎样在第二遍推理前辨认可能改对或改错的样本？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/21.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/second-pass-revision.html) | [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](<https://arxiv.org/abs/2511.08577>) |
| [循环推理多算一轮，什么时候会把净收益变成负数？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/02.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-depth-repairs.html) | [Universal Transformers](<https://arxiv.org/abs/1807.03819>) |
| [循环 Transformer 调用次数相同，重算顺序会改变答案吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/19.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-transformer-block-order.html) | [Training-Free Looped Transformers](<https://arxiv.org/abs/2605.23872>) |
| [循环隐状态变化很小，离收敛还有多远？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/20.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/fixed-point-stopping.html) | [Deep Equilibrium Models](<https://arxiv.org/abs/1909.01377>) |
| [自洽投票增加采样次数，为什么仍然纠正不了某些错误？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/43.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/self-consistency-correlated-errors.html) | [Self-Consistency Improves Chain of Thought Reasoning in Language Models](<https://arxiv.org/abs/2203.11171>) |
| [自洽推理提前停止，保住的是多数答案还是正确率？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/45.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/early-stopping-self-consistency.html) | [CGES: Confidence-Guided Early Stopping for Efficient and Accurate Self-Consistency](<https://arxiv.org/abs/2511.02603>) |
| [多数投票还剩几票时，可以确定最后的赢家？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/10.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/irrevocable-majority.html) | [CGES: Confidence-Guided Early Stopping for Efficient and Accurate Self-Consistency](<https://arxiv.org/abs/2511.02603>) |
| [证明搜索扩展同样多的节点，验证成本为何不同？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/63.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/proof-search-verification.html) | [DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](<https://arxiv.org/html/2408.08152#S3.SS1>) |

## 多模态与视觉推理

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/multimodal-reasoning-research-ideas.md)

**已有工作**　MI-MMSearch 对多图输入做了逐图留空对照。 [MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search](<https://arxiv.org/abs/2612.17347>)

**可以检验的差异**　按样本配对两次遮挡的结果，再加入无关图像替换对照，区分共同依赖和占位符干扰。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [分别遮掉两张图，能否证明模型同时使用了两张图？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/76.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-image-ablation.html) | [MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search](<https://arxiv.org/abs/2612.17347>) |
| [视觉问答继续看哪一张图，最可能改变答案？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/77.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vlm-active-view-selection.html) | [JeVLM: System 1.5 Made Easy for VLMs](<https://arxiv.org/abs/2612.04177>) |
| [视觉词元剪枝会保住所有数字，却丢掉小数点吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/14.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/document-token-pruning.html) | [GridPrune: From "Where to Look" to "What to Select" in Visual Token Pruning for MLLMs](<https://arxiv.org/abs/2511.10081>) |
| [多模态特征重建误差相同，为什么跨模态检索能力不同？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/75.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multimodal-feature-alignment.html) | [Same Concept, Different Directions: Cross-Modal Feature Heterogeneity in Sparse Autoencoders](<https://arxiv.org/abs/2606.29888>) |
| [图文互检的两个方向，为什么召回率不同？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/74.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/image-text-retrieval-asymmetry.html) | [Learning Transferable Visual Models From Natural Language Supervision](<https://arxiv.org/abs/2103.00020>) |
| [图像边长翻倍后，视觉语言模型多算了多少注意力？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/73.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vision-token-resolution.html) | [An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](<https://arxiv.org/abs/2010.11929>) |
| [视频推理只检查首尾帧，会漏掉哪些不可能的运动？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/78.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/video-reasoning-evaluator.html) | [Solve Vision with Code: Coding Agents Are Stronger Visual Reasoners Than Video Models](<https://arxiv.org/abs/2611.34813>) |
| [换一个初始场景，生成的仿真程序还能正确运行吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/79.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/simulation-transfer-evaluation.html) | [Real2SimLab: A Unified Platform for Real-to-Simulation Transfer](<https://arxiv.org/abs/2611.34849>) |

## MoE 与自适应路由

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/mixture-of-experts-research-ideas.md)

**已有工作**　Mixtral 和 DeepSeekMoE 给出了路由设计，LongCat-Flash 包含零计算专家。 [Mixtral of Experts](<https://arxiv.org/abs/2401.04088>) · [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](<https://arxiv.org/abs/2401.06066>) · [LongCat-Flash Technical Report](<https://arxiv.org/abs/2509.01322>)

**可以检验的差异**　固定旧专家的输出和权重，只改变分母是否包含零输出专家，核对残差相加后何时翻号。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [MoE 选中零输出专家，为什么最终预测也会变？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/03.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-zero-expert.html) | [Mixtral of Experts](<https://arxiv.org/abs/2401.04088>) |
| [共享专家输出不变，为什么替换路由专家的收益会反向？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/25.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-shared-expert.html) | [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](<https://arxiv.org/abs/2401.06066>) |
| [每个专家都满载，为什么有的词元仍然没有专家处理？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/24.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-capacity-coverage.html) | [Mixture-of-Experts with Expert Choice Routing](<https://arxiv.org/abs/2202.09368>) |
| [最后一次额外专家调用，应该留给当前还是下一个请求？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/26.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-budget-over-time.html) | [Uncertainty Is Not Enough: Value-of-Information Routing for Mixtures of LoRA Experts](<https://arxiv.org/abs/2608.02528>) |
| [动态深度和专家路由的收益能直接相加吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/27.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/depth-routing-interaction.html) | [MoRE: Mixture of Reused Experts](<https://arxiv.org/abs/2609.18176>) |

## 高效推理与 KV 缓存

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-inference-kv-cache-research-ideas.md)

**已有工作**　PagedAttention 用分页管理键值缓存并支持共享。 [Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>)

**可以检验的差异**　让分支位置逐步跨过页边界，统计物理页数和写时复制次数，比较理论节约与实际分配。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [只留最后一轮 KV 缓存，需要付出多少重算成本？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/22.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-kv-reuse.html) | [Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](<https://arxiv.org/abs/2605.07721>) |
| [投机解码通过浅层核验后，再起草一块是否划算？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/23.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-draft-length.html) | [LoopMax: Aggressive Speculative Decoding for Looped Transformers](<https://arxiv.org/abs/2612.11533>) |
| [投机采样拒绝草稿后，为什么要按剩余概率重采样？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/40.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-sampling-residual.html) | [Accelerating Large Language Model Decoding with Speculative Sampling](<https://arxiv.org/abs/2302.01318>) |
| [树形草稿中的不同分支会不会看到彼此的信息？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/41.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tree-speculative-mask.html) | [SpecInfer: Accelerating Generative Large Language Model Serving with Tree-based Speculative Inference and Verification](<https://arxiv.org/html/2305.09781#S4.S2>) |
| [KV 缓存应该按请求长度的哪个分位数预留？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/17.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-cache-reserve-quantile.html) | [LAPS: A Length-Aware-Prefill LLM Serving System](<https://arxiv.org/abs/2601.11589>) |
| [共享前缀跨过分页边界后，实际少占多少缓存页？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/35.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/prefix-cache-page-sharing.html) | [Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>) |
| [KV 缓存先查目录再读页，省下的传输能抵消等待吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/04.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-page-directory.html) | [Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>) |
| [最后一次读取已经提交，就可以复用张量地址吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/16.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tensor-buffer-lifetime.html) | [Futureproof Static Memory Planning](<https://arxiv.org/abs/2504.04874>) |
| [整体平移 RoPE 位置，注意力输出什么时候会变？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/28.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-shift-invariance.html) | [RoFormer: Enhanced Transformer with Rotary Position Embedding](<https://arxiv.org/abs/2104.09864>) |
| [扩展上下文窗口会牺牲多少短距离位置分辨率？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/29.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-context-interpolation.html) | [YaRN: Efficient Context Window Extension of Large Language Models](<https://arxiv.org/html/2309.00071#S3.SS2>) |
| [GQA 减少 KV 头后，推理峰值显存会等比例下降吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/30.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gqa-kv-cache.html) | [GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](<https://arxiv.org/html/2305.13245#S2.SS2>) |
| [潜向量注意力的投影什么时候能移到查询侧？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/31.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/latent-attention-rope.html) | [DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](<https://arxiv.org/html/2405.04434#S2.SS1.SSS2>) |
| [滑动窗口需要多少层才能连接两处相距很远的词元？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/32.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sliding-window-reach.html) | [Longformer: The Long-Document Transformer](<https://arxiv.org/html/2004.05150#S3.SS1>) |
| [分块计算注意力时，改变块顺序会带来多大舍入误差？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/33.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/online-softmax-precision.html) | [FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](<https://arxiv.org/abs/2205.14135>) |
| [KV 缓存按通道量化还是按词元量化，更能隔离离群值？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/34.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-quantization-outliers.html) | [KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](<https://arxiv.org/html/2402.02750#S3.SS2>) |

## 采样、解码与不确定性

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-decoding-research-ideas.md)

**已有工作**　语法约束解码的可行性检查会排除无法合法完成的前缀。 [Flexible and Efficient Grammar-Constrained Decoding](<https://arxiv.org/abs/2502.05111>)

**可以检验的差异**　枚举一棵短语法树，比较局部掩码与全局条件化。再令各前缀的合法续写概率相同作为对照。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [受约束解码每步都合法，最终采样分布就正确吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/42.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/grammar-constrained-decoding.html) | [Flexible and Efficient Grammar-Constrained Decoding](<https://arxiv.org/abs/2502.05111>) |
| [温度校准能改变贪心解码的答案吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/37.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/temperature-calibration.html) | [On Calibration of Modern Neural Networks](<https://proceedings.mlr.press/v70/guo17a/guo17a.pdf#page=6>) |
| [典型采样何时会剔除概率最高的词元？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/38.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/typical-nucleus-sampling.html) | [The Curious Case of Neural Text Degeneration](<https://arxiv.org/abs/1904.09751>) |
| [重要性采样中，多少样本真正决定了估计值？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/39.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/importance-weight-ess.html) | [Effective Sample Size for Importance Sampling based on discrepancy measures](<https://arxiv.org/abs/1602.03572>) |
| [对比解码为什么可能选中两个模型都不信任的词元？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/61.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/contrastive-decoding-filter.html) | [Contrastive Decoding: Open-ended Text Generation as Optimization](<https://arxiv.org/html/2210.15097#S3.SS1>) |

## 训练、微调与偏好对齐

[英文指南与研究对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-training-alignment-research-ideas.md)

**已有工作**　LoRA 用低秩矩阵乘积表示权重更新。 [LoRA: Low-Rank Adaptation of Large Language Models](<https://arxiv.org/abs/2106.09685>)

**可以检验的差异**　令两份更新的方向从重合变为正交，对比精确和、因子相加和原秩近似的误差。

| 研究问题与中文推演 | 英文导读 | 原始资料 |
|---|---|---|
| [模型已经偏向好答案，为什么 DPO 仍给出负的相对间隔？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/57.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/dpo-reference-margin.html) | [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](<https://arxiv.org/html/2305.18290#S4>) |
| [组内奖励归一化会抹掉哪些质量差异？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/58.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/group-relative-advantage.html) | [DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](<https://arxiv.org/html/2402.03300#S4.SS1.SSS2>) |
| [推理长度截断会怎样改变进入训练的样本分布？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/59.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reasoning-length-truncation.html) | [DAPO: An Open-Source LLM Reinforcement Learning System at Scale](<https://arxiv.org/html/2503.14476#S3.SS3>) |
| [偏好优化的奖励增量能否抵消 KL 代价？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/56.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reward-kl-tradeoff.html) | [Direct Preference Optimization: Your Language Model is Secretly a Reward Model](<https://arxiv.org/html/2305.18290#S4>) |
| [高温蒸馏补偿了梯度尺度，KL 的方向还重要吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/60.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/distillation-kl-direction.html) | [Distilling the Knowledge in a Neural Network](<https://arxiv.org/abs/1503.02531>) |
| [只惩罚错误答案，正确答案能分到多少概率？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/62.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/negative-answer-supervision.html) | [Neural Text Generation with Unlikelihood Training](<https://arxiv.org/html/1908.04319#S5.SS1>) |
| [两份 LoRA 更新能无损合并到原来的秩吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/52.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/lora-merge-rank.html) | [LoRA: Low-Rank Adaptation of Large Language Models](<https://arxiv.org/abs/2106.09685>) |
| [指令微调按答案还是按词元平均，长回答占多少权重？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/55.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sft-answer-length-weighting.html) | [Tulu 3: Pushing Frontiers in Open Language Model Post-Training](<https://arxiv.org/html/2411.15124#S4.SS3.SSS2>) |
| [梯度累积改变微批次划分后，每个词元的权重还相同吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/54.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-accumulation-tokens.html) | [Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour](<https://arxiv.org/abs/1706.02677>) |
| [Adam 恢复训练时，重置步数会怎样影响第一次更新？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/50.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adam-bias-correction.html) | [Adam: A Method for Stochastic Optimization](<https://arxiv.org/abs/1412.6980>) |
| [AdamW 的权重衰减什么时候与 L2 正则化分开？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/51.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adamw-weight-decay.html) | [Decoupled Weight Decay Regularization](<https://arxiv.org/abs/1711.05101>) |
| [低精度训练的微小更新会在每次写回时全部丢失吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/53.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/stochastic-rounding-accumulation.html) | [Deep Learning with Limited Numerical Precision](<https://arxiv.org/abs/1502.02551>) |
| [多任务训练消除梯度冲突后，两项损失都会下降吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/08.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-projection-conflict.html) | [Gradient Surgery for Multi-Task Learning](<https://arxiv.org/abs/2001.06782>) |
| [训练检查点隔多久保存一次，故障恢复总成本最低？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/09.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/checkpoint-interval.html) | [A First Order Approximation to the Optimum Checkpoint Interval](<https://doi.org/10.1145/361147.361115>) |
| [绑定输入和输出嵌入后，两条梯度如何相互影响？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/46.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tied-token-embeddings.html) | [Using the Output Embedding to Improve Language Models](<https://arxiv.org/abs/1608.05859>) |
| [同一段文本换个分词器，困惑度排名会翻转吗？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/47.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/perplexity-tokenization.html) | [Byte Latent Transformer: Patches Scale Better Than Tokens](<https://arxiv.org/abs/2412.09871>) |
| [预训练算力翻倍，参数量和训练数据各增加多少？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/48.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/compute-optimal-scaling.html) | [Training Compute-Optimal Large Language Models](<https://arxiv.org/abs/2203.15556>) |
| [重复训练旧数据能替代多少新数据？](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/49.md) | [English](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/repeated-training-data.html) | [Scaling Data-Constrained Language Models](<https://arxiv.org/abs/2305.16264>) |
