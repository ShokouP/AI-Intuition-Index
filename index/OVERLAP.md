# 研究先例与待检验问题 · AI直觉索引

[总索引](../INDEX.md) · [English](OVERLAP.en.md) · [在线检索](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work) · [CSV](overlap.csv) · [JSON](overlap.json)

> **Twinkle** · 模型能否在求解之前，预判哪些信息和计算将决定求解的成败？

## 怎样读这份索引

截至 2026-12-12 的定向检索，共 **243 条**。请对照阅读已有结果和待检验项。直接先例指已经研究过某个具体机制或给出强对照。分级不说明完整问题已经解决，也无法据此计算查重率或认定首创。

去掉 AI- 前缀可查[原 AI 研究表](SOURCES.md)，去掉 PS- 前缀可查[跨学科原表](neurosis-sources.csv)。临床与哲学概念本身不能充当 AI 实验证据。

FC 收录收益预测，LA 收录前瞻选取和相邻工作，DLG 收录协作研究，ARC 与 REF 补入早期技术文献，FM 与 PG 指向公开形式化范围或工程记录。这里按阅读条目计数，同卷的不同讲次可以单列，同一 arXiv 编号的版本合并。年份取首次发布或所引版本，未确认时留空。

在仓库根目录运行 `python -I -B index/build_overlap.py --check`，可核验 [CSV 与双语目录](build_overlap.py) 是否与主表一致。修改 JSON 后去掉 `--check` 即可重新生成。

**优先阅读**　[FC-05](#fc-05) · [FC-07](#fc-07) · [FC-13](#fc-13) · [AI-TR1](#ai-tr1) · [AI-TR8](#ai-tr8) · [AI-N3](#ai-n3) · [DLG-05](#dlg-05) · [DLG-07](#dlg-07) · [PS-L10](#ps-l10)

**重合程度**　直接先例 53 · 部分重合 76 · 理论与方法背景 114

**核对范围**　段落 109 · 摘要 114 · 规范和讲义 13 · 二手 7 · 待核线索 0

## 目录

- [预测证据与计算的收益](#group-01) (17)
- [提前选择与索引](#group-02) (17)
- [线索与问题形成](#group-03) (22)
- [共同注意与协作](#group-04) (14)
- [信息的价值与可用性](#group-05) (15)
- [选择、因果与停时](#group-06) (11)
- [查询复杂度与记忆](#group-07) (7)
- [证据恢复与状态修复](#group-08) (15)
- [循环、路由与自适应深度](#group-09) (26)
- [选择成本与注意力](#group-10) (7)
- [数学与评估方法](#group-11) (30)
- [权威与机制辨认](#group-12) (5)
- [主体、话语与知识生产](#group-13) (12)
- [语言、语用与对话](#group-14) (7)
- [思想史与哲学](#group-15) (13)
- [精神分析与分类](#group-16) (14)
- [计算模型与行为证据](#group-17) (11)

<a name="group-01"></a>

## 预测证据与计算的收益 (17)

### FC-01

[Beyond the Query: Do Retrieval Signals Improve Adaptive Multimodal RAG Routing?](https://arxiv.org/abs/2609.12437) · 2026 · 直接先例 · 摘要

**研究内容**　在文档、音频和视频任务上匹配路由器及训练流程后，加入检索信号未能稳定改善只看问题的执行或跳过决策。

**差别与检验**　预先指出某条证据，再与只看问题、成本相同的选择器比较最终答题收益。

**原文定位**　Abstract, arXiv v1

### FC-02

[EviCast: Forecasting Retrieval Gains Through Shared Response Calibration](https://arxiv.org/abs/2611.02387) · 2026 · 直接先例 · 摘要

**研究内容**　EviCast 测量生成器对受控证据状态的反应，再结合不同检索器的证据分布预测配置的净收益。扩展版区分桥接证据与直接支持答案的证据。

**差别与检验**　在配置层预测之外，逐题封存候选证据的效用排序，再逐项替换并重跑核验。

**原文定位**　Abstract, arXiv v1

### FC-03

[Predicting the Benefit of Retrieval Augmentation in Open-Domain Question Answering](https://arxiv.org/abs/2604.07985) · 2026 · 直接先例 · 摘要

**研究内容**　作者比较检索、答案和内部状态信号。内部探针缩小了检索后生成前预测与生成后预测的差距，逐题选择是否使用检索内容优于一律使用。

**差别与检验**　分别检验检索前与读到候选段落后能否定位关键段落，并计入取得候选和读取探针的成本。

**原文定位**　Abstract, arXiv v3

### FC-05

[CoBRA: Learning Tool-Use Boundaries via Counterfactual Margins](https://arxiv.org/abs/2609.00967) · 2026 · 直接先例 · 摘要

**研究内容**　CoBRA 用同一底座收集用工具和不用工具的配对轨迹，按奖励差学习是否调用。作者在以检索为主的任务上报告调用效率与边界决策相关准确率改善。

**差别与检验**　将调用与否细分到同一前缀下的不同证据项或调用时刻，检验事前选择能否胜过等成本备选。

**原文定位**　Abstract, arXiv v1

### FC-07

[Bridge Evidence: Static Retrieval Utility Does Not Predict Causal Utility in Multi-Step Agentic Search](https://arxiv.org/abs/2607.15253) · 2026 · 直接先例 · 摘要

**研究内容**　在 HotpotQA 多步搜索中，作者逐篇删除已读文档并续跑，综合最终答题、下次检索和轮数变化。静态效用与轨迹效用的秩相关接近零。

**差别与检验**　先锁定尚未读完的候选文档排序，再核验最终正误的变化，并把检索质量和轮数分别报告。

**原文定位**　Abstract, arXiv v1

### FC-09

[Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models](https://arxiv.org/abs/2611.12293) · 2026 · 直接先例 · 摘要

**研究内容**　更深的循环可能丢失浅层已答对的解。匹配候选数和名义成本时，混合深度提高了至少一个候选答对的覆盖率，反馈分配通常追平或超过均匀分配。

**差别与检验**　在运行目标深度前预测哪一遍能改对，计入筛选成本后用实际选出的答案验收。

**原文定位**　Abstract, arXiv v1

### FC-11

[Re-FORC: Adaptive Reward Prediction for Efficient Chain-of-Thought Reasoning](https://arxiv.org/abs/2511.02130) · 2025 · 直接先例 · 摘要

**研究内容**　Re-FORC 用轻量适配器预测未来回报随剩余推理词元数的变化，并将预测用于提前停止、模型和长度选择及自适应计算。

**差别与检验**　固定总词元数，把同一段额外计算移到不同步骤，检验事前预测能否排出收益高低。

**原文定位**　Abstract, arXiv v2

### FC-13

[The Value of Thinking: Learning When to Reason in Hybrid Decision Models](https://arxiv.org/abs/2611.16961) · 2026 · 直接先例 · 摘要

**研究内容**　HDM 以同一冻结底座完成快速决策或完整推理。路由模块用首次前向结果估计慢模式相对快模式的效用，超过请求定价才启动慢模式。

**差别与检验**　在决定值得慢算的样本内，进一步比较同成本的不同推理步骤，提前选出真正改善终值的一步。

**原文定位**　Abstract, arXiv v1

### FC-17

[When to Think and When to Look: Uncertainty-Guided Lookback](https://arxiv.org/abs/2511.15613) · 2025 · 直接先例 · 摘要

**研究内容**　在视觉推理中，成功轨迹更常出现回看图像的短语。作者将不确定性、回看提示和广度搜索结合，在限定模型和词元预算下报告改善。

**差别与检验**　固定搜索宽度与提示长度，在回看前指定图像区域和时刻，检验换错区域或时机是否损失最终准确率。

**原文定位**　Abstract, arXiv v3

### FC-04

[RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation](https://arxiv.org/abs/2501.13726) · 2025 · 部分重合 · 摘要

**研究内容**　RPO 将检索相关性的内部表示纳入奖励模型，让同一模型评估检索材料并生成回答。作者报告四个数据集上的准确率优于所比较的 RAG 系统。

**差别与检验**　匹配相关性后，检验事前排序还能否预测删去某段会把最终答案从对变错还是从错变对。

**原文定位**　Abstract, arXiv v2

### FC-06

[Deciphering the Interplay of Parametric and Non-parametric Memory in Retrieval-augmented Language Models](https://arxiv.org/abs/2410.05162) · 2024 · 部分重合 · 摘要

**研究内容**　对 Atlas 的干预和中介分析区分上下文相关性判断与支持复制的编码计算。在可选两种知识来源的条件下，该模型更依赖外部上下文。

**差别与检验**　把事后识别的机制转成生成前可读信号，预测干预哪一步会改变最终正误。

**原文定位**　Abstract, arXiv v1

### FC-08

[Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511) · 2023 · 部分重合 · 摘要

**研究内容**　Self-RAG 用特殊词元控制按需检索和对材料、回答的评价。作者在问答、推理、事实核验及长文引用等任务报告改善。

**差别与检验**　在回答生成前封存具体段落的选择，逐段替换检验其作用，另计生成后自评的贡献。

**原文定位**　Abstract, arXiv v1

### FC-10

[CoordRoute: Coordinated Multi-Model Routing for Maximum Compute-Budget Utility](https://arxiv.org/abs/2611.34161) · 2026 · 部分重合 · 摘要

**研究内容**　CoordRoute 预测模型间的相对需求，把预算留给后续请求的机会成本纳入决策，并在生成中修正。作者在两组服务轨迹上报告总体满意度提升。

**差别与检验**　分离生成前路由和生成中修正，再在单题内部比较不同计算步骤对最终正误的影响。

**原文定位**　Abstract, arXiv v1

### FC-12

[Scaling over Scaling: Exploring Test-Time Scaling Plateau in Large Reasoning Models](https://arxiv.org/abs/2505.20522) · 2025 · 部分重合 · 摘要

**研究内容**　TTSPM 用概率模型推导并行与顺序增加推理计算时的收益饱和点，并在数学和科学推理基准上检验。

**差别与检验**　在总预算相近的样本内，检验提前选择的计算位置能否比统一饱和点策略带来更多正确答案。

**原文定位**　Abstract, arXiv v2

### FC-14

[When More Thinking Hurts: Overthinking in LLM Test-Time Compute Scaling](https://arxiv.org/abs/2604.10739) · 2026 · 部分重合 · 摘要

**研究内容**　在较高预算下，作者观察到额外推理词元的边际收益下降，延长推理有时伴随放弃正确答案，适合的长度随难度变化。

**差别与检验**　从同一前缀分叉停止与继续，检验动作前信号能否区分即将纠错和即将改错的样本。

**原文定位**　Abstract, arXiv v1

### FC-15

[Not All Errors Are Equal: Consequence-Aware Reasoning Compute Allocation](https://arxiv.org/abs/2606.04402) · 2026 · 部分重合 · 摘要

**研究内容**　作者在求解前预测失败后果并优先分配高成本计算。在 SWE-bench Lite 固定预算下，这一策略提高了高后果任务的成功率。

**差别与检验**　控制失败损失后，仍须预测哪一步额外计算能降低出错概率以及降低多少。

**原文定位**　Abstract, arXiv v2

### FC-16

[CODA: Difficulty-Aware Compute Allocation for Adaptive Reasoning](https://arxiv.org/abs/2603.08659) · 2026 · 部分重合 · 摘要

**研究内容**　CODA 从分组采样估计难度，用两个门控调节长度奖励。作者报告简单题减少了词元消耗，难题则得到更充分的推理。

**差别与检验**　在难度相当的题目上检验预选步骤能否额外预测收益，并计入获得难度信号的计算。

**原文定位**　Abstract, arXiv v2

<a name="group-02"></a>

## 提前选择与索引 (17)

### AI-TR1

[MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale](https://arxiv.org/pdf/2612.07395#page=15) · 2026 · 直接先例 · 段落

**研究内容**　目标层可用前两层的 MoE 前残差选择历史块。表 5 的无适配消融与训练后要分读。选上下文块与选专家不同。

**差别与检验**　提前两层选历史块时，计入读出和搬运后，动作实际生效的时刻能否稳定早于可靠读出答案的时刻？

**原文定位**　§3.3, Table 5

### AI-TR2

[MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving](https://arxiv.org/pdf/2612.09588#page=12) · 2026 · 直接先例 · 段落

**研究内容**　训练后目标层直接消费提前选出的 Top-k。该工作与 T1 属同一路线，不计作独立架构复现。

**差别与检验**　目标层直接使用提前选出的块时，最早达到可接受误差的选块层能否在留出任务上维持时间优势？

**原文定位**　Figure 7, §5

### AI-TR3

[EarlySelectKV: Anticipatory KV Selection via Cross-Layer Query Proxies](https://arxiv.org/abs/2611.01715) · 2026 · 直接先例 · 摘要

**研究内容**　较早状态给出代理查询，目标层用真实查询算注意力。把早选和晚算拆开已有先例。

**差别与检验**　用代理查询先选块、再用真实查询计算注意力时，两步之间留出的时间是否够完成必要的证据搬运？

**原文定位**　Abstract

### AI-TR4

[Efficient Agentic LLM Serving over SSD-based Sparse KV Storage](https://arxiv.org/pdf/2609.36938#page=6) · 2026 · 直接先例 · 段落

**研究内容**　提前预测，目标层再准确选并补齐缺块。补齐发生在消费前，适合做保持语义的速度基线。

**差别与检验**　若遗漏块在被使用之后才补齐，保留旧状态继续推理与付费回放各能救回多少题？

**原文定位**　Prefetch path

### AI-TR8

[Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://arxiv.org/pdf/2610.34639#page=1) · 2026 · 直接先例 · 摘要

**研究内容**　后轮查询可重定向两跳检索。自然问题的救回效果较小，且仅在所测较大模型复现。事后移植查询是机制诊断。

**差别与检验**　后轮查询能改变检索方向时，在线策略能否在期限内自行产生这种改查，并在留出问题上提高答对率？

**原文定位**　Abstract and intervention design

### AI-TR9

[EchoKV: Self-Corrective KV Cache Eviction via Iterative Query Feedback](https://arxiv.org/pdf/2611.05903#page=2) · 2026 · 直接先例 · 段落

**研究内容**　保留窗口影响后续查询生成，查询反馈再修改保留集合。只说会根据新线索纠正检索已撞题。

**差别与检验**　允许后续查询修订保留集合后，哪些过早丢弃的状态仍值得在第一次读取前付费存档？

**原文定位**　Feedback design

### AI-TR10

[When to Evict, Not What to Keep: Draft-Guided Eviction for Training-Free KV-Cache Compression](https://arxiv.org/abs/2609.33334) · 2026 · 直接先例 · 摘要

**研究内容**　先用全缓存拟出两个词元再决定淘汰。恢复注意力质量也未必恢复任务分数。

**差别与检验**　把保留全缓存并起草两个词元的成本计入预算后，哪些请求必须更早决定淘汰才能赶上截止时间？

**原文定位**　Abstract

### AI-TR11

[DeferKV: Rethinking Eviction Timing for One-Shot KV Cache Compression](https://arxiv.org/abs/2610.06286) · 2026 · 直接先例 · 摘要

**研究内容**　把淘汰推迟到第一次真实解码。新方法须与可行的最迟决定比较。

**差别与检验**　若允许等到第一次真实解码才淘汰，提前决定究竟能保住哪项届时已无法恢复的资源？

**原文定位**　Abstract

### LA-01

[SparDA: Sparse Decoupled Attention for Efficient Long-Context LLM Inference](https://arxiv.org/abs/2606.04511) · 2026 · 直接先例 · 段落

**研究内容**　用当前层的状态预选下一层需要的缓存块，搬运与计算可以重叠。

**差别与检验**　注意力监督能否早于可读答案预测终局行动价值，还要单测。

**原文定位**　SparDA · Eqs. 3–5

### LA-05

[Coverage-Verified Sparse Attention: Closed-Loop Quality Control for Long-Context LLM Decoding](https://arxiv.org/abs/2611.10634) · 2026 · 直接先例 · 段落

**研究内容**　检查稀疏注意力的覆盖程度，对不足的头扩大读取。

**差别与检验**　补齐注意力质量的代价与最终事实纠正率需同时核算。

**原文定位**　CVSA · coverage check and recovery

### LA-06

[MLIPS: Multi-Layer Indexer Pool Sharing](https://arxiv.org/abs/2610.27438) · 2026 · 直接先例 · 摘要

**研究内容**　提前准备一个较大的候选池，下游各层独立选取。

**差别与检验**　提前漏到池外的证据，后续能否补回？

**原文定位**　Abstract

### LA-11

[PRKV: Page Restructed KV Cache for High Accuracy and Efficiency LLM Generation](https://aclanthology.org/2026.emnlp-main.100/) · 2026 · 直接先例 · 段落

**研究内容**　一部分词元常驻，另一部分按当前查询动态选页。

**差别与检验**　要对齐实际传输量和截止时间，才能估计保留一个晚选名额的净收益。

**原文定位**　PRKV · §2.5 and Algorithm 2

### AI-TR5

[Predict, Reuse, and Repair: Accelerating Dynamic Sparse Attention for Long-Context LLM Decoding](https://arxiv.org/abs/2606.30389) · 2026 · 部分重合 · 摘要

**研究内容**　选择尚在进行时推测计算，得知真集合再合并遗漏块。当前头内修正与改写已提交的后续状态要分开。

**差别与检验**　若推测结果已经写入后续状态，合并漏块后还需重算哪一段才能恢复最终答案？

**原文定位**　Abstract

### AI-TR6

[ForesightKV: Optimizing KV Cache Eviction for Reasoning Models by Learning Long-Term Contribution](https://arxiv.org/abs/2602.03203) · 2026 · 部分重合 · 摘要

**研究内容**　用未来注意力制作训练标签。测的是保留优先级，未来量不可直接放进在线输入。

**差别与检验**　训练时用未来注意力标注保留顺序，部署时仅靠当前信号最早何时能选出终局收益更高的动作？

**原文定位**　Abstract

### AI-TR7

[Learning What Matters: Causal Evidence Sets for Global Context Pruning](https://arxiv.org/abs/2607.21692) · 2026 · 部分重合 · 摘要

**研究内容**　以掩蔽对答案的影响检查因果证据集，检验注意力标签的局限。单纯主张注意力不等于证据已经太宽。

**差别与检验**　从掩蔽实验找到影响答案的证据后，能否在首次读取前辨认哪些遗漏需要重算才救得回来？

**原文定位**　Abstract

### LA-02

[Discovering the Gems in Early Layers: Accelerating Long-Context LLMs with 1000x Input Token Reduction](https://arxiv.org/abs/2409.17422) · 2024 · 部分重合 · 摘要

**研究内容**　早层定位相关词，压缩输入后继续生成。

**差别与检验**　应比较早层直接解题与先做选择的能力。

**原文定位**　GemFilter · Abstract

### LA-03

[Multi-step Retriever-Reader Interaction for Scalable Open-domain Question Answering](https://arxiv.org/abs/1905.05733) · 2019 · 部分重合 · 摘要

**研究内容**　阅读器的状态可以改变下一步查询，再次检索外部文档。

**差别与检验**　外部文档搜索与层内重读要分别计费。

**原文定位**　Abstract

<a name="group-03"></a>

## 线索与问题形成 (22)

### AI-N3

[Autonomous Question Formation for Large Language Model-Driven AI Systems](https://arxiv.org/abs/2602.01556) · 2026 · 直接先例 · 摘要

**研究内容**　将问题形成放在任务选择和执行之前。使用内部、环境和其他智能体的信号。

**差别与检验**　在自主形成问题的流程中，若只把提问前选定的位置传给独立调查者，经核验的发现率会提高吗？

**原文定位**　Abstract · T0 T5

### AI-N5

[Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) · 2025 · 直接先例 · 摘要

**研究内容**　自拟可运行的任务、解决任务并以代码执行器核验。自拟任务加可验证反馈已有实例。

**差别与检验**　在自拟且可执行核验的任务中，能否在答案尚难预测时选出一个位置，让另一系统提出并解出更多任务？

**原文定位**　Abstract · T1 T5

### AI-N6

[AutoDiscovery: Open-ended Scientific Discovery via Bayesian Surprise](https://arxiv.org/abs/2507.00310) · 2025 · 直接先例 · 摘要

**研究内容**　以实验前后信念变化的贝叶斯惊异度选择探索方向。惊异度是值得比较的基线。

**差别与检验**　计入标记成本后，提问前圈出的线索能否比直接按贝叶斯惊异度探索带来更多通过独立核验的发现？

**原文定位**　Abstract · T0 T5

### AI-N7

[Learning Interestingness in Automated Mathematical Theory Formation](https://arxiv.org/abs/2511.14778) · 2025 · 直接先例 · 摘要

**研究内容**　FERMAT 中学习数学对象的趣味性，检验对自动理论探索的影响。

**差别与检验**　若给数学趣味性评分器同样的预算，独立研究者凭一个早期位置标记能否多找到可核验的新结果？

**原文定位**　Abstract · T0 T5

### AI-N12

[Learning How Hard to Think: Input-Adaptive Allocation of LM Computation](https://arxiv.org/abs/2410.04707) · 2024 · 直接先例 · 摘要

**研究内容**　给定输入与计算预算，预测不同计算量的收益，再决定分配。

**差别与检验**　按预期回报分配计算时，最早能提高分配收益的信号，在同等读出预算下给答案预测增加了多少准确率？

**原文定位**　Abstract · T1 T2

### AI-N13

[Nice Fold or Hero Call: Learning Budget-Efficient Thinking under Policy-Dependent Solvability](https://arxiv.org/abs/2605.11625) · 2026 · 直接先例 · 摘要

**研究内容**　区分任务难度和推理计算的预期回报。难题可能不值得继续投入。

**差别与检验**　控制题目难度后，能否在答案读出尚无实质改善时，就用推理回报预测选出更有利的计算量？

**原文定位**　Abstract · T1 T2

### AI-N15

[How Query Visibility Changes KV-Cache Compression Rankings: A Matched-Budget Audit](https://arxiv.org/abs/2607.11942) · 2026 · 直接先例 · 摘要

**研究内容**　在匹配预算下核对压缩时能否看见问题对排序的影响。

**差别与检验**　在压缩时看不到查询的条件下，提前选出一个位置的收益何时足以抵偿读出和传送成本？

**原文定位**　Abstract · T0 T2

### AI-N16

[Rehearse Everything, Remember Nothing: Attic-KV Rehearses What Will Be Read](https://arxiv.org/abs/2610.12133) · 2026 · 直接先例 · 摘要

**研究内容**　使用预演式问答估计未来可能读取的内容，预先选择缓存。

**差别与检验**　给晚选策略同样的访问权限并计入预演问答成本后，哪种资源限制仍使提前选缓存有严格优势？

**原文定位**　Abstract · T0 T3

### AI-N17

[Autonomous Scientific Discovery via Iterative Meta-Reflection](https://arxiv.org/abs/2607.01131) · 2026 · 直接先例 · 摘要

**研究内容**　DiscoPER 在没有具体预设研究问题时探索数据、执行代码并检验统计结果。与开放式发现直接相关。

**差别与检验**　在没有预设研究问题的数据探索中，随机保留或抹去一个事前标记，能否改变独立调查者每份数据上通过核验的发现数？

**原文定位**　Abstract · T0 T5

### LA-08

[Layer-Order Inversion: Rethinking Latent Multi-Hop Reasoning in Large Language Models](https://arxiv.org/abs/2601.03542) · 2026 · 直接先例 · 摘要

**研究内容**　一些多跳题中，后续答案反而比桥接实体更早可读。

**差别与检验**　读得出答案不等于该信息实际驱动了决策，需干预。

**原文定位**　Abstract

### LA-09

[The Illusion of Insight in Reasoning Models](https://arxiv.org/abs/2601.00514) · 2026 · 直接先例 · 摘要

**研究内容**　研究推理文字中的突然转向，报告这种转向很少带来准确率改善。

**差别与检验**　要另测一个没有解释文字的位置能否让同伴获得可核验的新发现。

**原文定位**　Aha moments · Abstract

### AI-N2

[Reward-Free Exploration for Reinforcement Learning](https://arxiv.org/abs/2002.02794) · 2020 · 部分重合 · 摘要

**研究内容**　先收集轨迹，再给奖励函数。后期给定目标与自行形成问题需分开。

**差别与检验**　先探索再给奖励的设置还需检验，当双方都能回看原文时，提前标记能否比等到任务揭晓再选更有用。

**原文定位**　Abstract · T0 T3

### AI-N4

[What Would You Ask When You First Saw a^2+b^2=c^2? Evaluating LLM on Curiosity-Driven Questioning](https://arxiv.org/abs/2409.17172) · 2024 · 部分重合 · 摘要

**研究内容**　从科学陈述生成问题并评估问题质量。评价提问与核查后续发现分开。

**差别与检验**　对科学陈述提出的问题即使获得高分，仍需核验提前标记能否让调查者在同一预算内解决更多这类问题。

**原文定位**　Abstract · T5

### AI-N8

[What makes a theorem interesting? Operationalizing interestingness for open-ended exploration](https://arxiv.org/abs/2611.02905) · 2026 · 部分重合 · 摘要

**研究内容**　使用数学家挑选定理的行为研究什么特征预示一个结果值得保留。人类偏好和干预后的发现增益是两类量。

**差别与检验**　若用数学家会保留的定理作标记，随机交换标记会改变后来得到核验的发现数吗？

**原文定位**　Abstract · T0 T5

### AI-N9

[Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers](https://arxiv.org/abs/2409.04109) · 2024 · 部分重合 · 摘要

**研究内容**　专家与机器生成研究想法，采用盲评。主观新颖性与后续可核验性分开记录。

**差别与检验**　盲评研究想法的新颖性后，还需检验提前标记能否提高每份材料上得到独立验证的结果数。

**原文定位**　Abstract · T5

### AI-N10

[Re-Search: Dissecting LLM Ideation Through a Two-Player Questioning Game](https://arxiv.org/abs/2611.14487) · 2026 · 部分重合 · 摘要

**研究内容**　给定论文问题后，通过提问和反馈尝试重建原论文的核心想法。

**差别与检验**　若撤去给定的论文问题，仅保留一个位置，调查者还能自己提出值得验证的问题并找到证据吗？

**原文定位**　Abstract · T5

### AI-N14

[What Gets Lost in a Handoff? Query Awareness and Information Reuse Across Questions](https://arxiv.org/abs/2612.16320) · 2026 · 部分重合 · 摘要

**研究内容**　比较任务定制摘要与通用摘要对当前及未知后续问题的影响。

**差别与检验**　若交接双方都能重读全文，传递位置与传递摘要相比，能否减少后续答题时重算旧结论的需要？

**原文定位**　Abstract · T0 T4

### LA-04

[Hopping Too Late: Exploring the Limitations of Large Language Models on Multi-Hop Queries](https://arxiv.org/abs/2406.12775) · 2024 · 部分重合 · 摘要

**研究内容**　在所测两跳问题中，桥接实体先出现，剩余层数限制后续提取。

**差别与检验**　换一批问题须检验顺序是否反转，见 LA-08。

**原文定位**　Abstract

### LA-12

[Insights into LLM Long-Context Failures: When Transformers Know but Don’t Tell](https://aclanthology.org/2024.findings-emnlp.447/) · 2024 · 部分重合 · 段落

**研究内容**　模型内部能定位有关文档，最终仍可能答错。

**差别与检验**　能利用位置选择后续行动、省下成本或提高得分吗？

**原文定位**　Gao et al. · Figs. 2, 3 and 10

### AI-N1

[Computational Theories of Curiosity-Driven Learning](https://arxiv.org/abs/1802.10546) · 2018 · 理论与方法背景 · 摘要

**研究内容**　综述内在动机与自主探索。好奇心本身已有长期研究。

**差别与检验**　探索机制的综述仍留下一个具体问题，提问前圈出的位置能为另一位调查者增加多少经核验的发现？

**原文定位**　Abstract · T0 T5

### AI-N11

[Sampling Is Not Curiosity: Why LLM Agents Should Investigate](https://arxiv.org/abs/2611.10501) · 2026 · 理论与方法背景 · 摘要

**研究内容**　提出预测改进和在线调查的要求。按观点文献看待，不能作为唯一的好奇心定义。

**差别与检验**　按预测改进来理解好奇心时，仍需检验抹去早期标记并返还探索成本会怎样改变核验结果。

**原文定位**　Abstract · T0 T5

### LA-07

[Eliciting Latent Predictions from Transformers with the Tuned Lens](https://arxiv.org/abs/2303.08112) · 2023 · 理论与方法背景 · 摘要

**研究内容**　逐层训练读出器，追踪隐藏态中可以解码的预测。

**差别与检验**　读出答案的时刻和识别哪次重算有用的时刻须分别测量。

**原文定位**　Tuned Lens · Abstract

<a name="group-04"></a>

## 共同注意与协作 (14)

### DLG-05

[Coordinating Cognition: The Costs and Benefits of Shared Gaze During Collaborative Search](https://pubmed.ncbi.nlm.nih.gov/17617394/) · 2008 · 直接先例 · 摘要

**研究内容**　在一堆 Q 中找 O 时，两人实时看到彼此的注视点比独自搜索更快。在共享注视点的基础上加语音反而减慢了搜索。

**差别与检验**　目标预先给定，双方持续交换位置，仍需检验双方都未找到答案时只传一次位置、总搜索预算相同的情形。

**原文定位**　Abstract

### DLG-07

[Harmful Effects of Preexisting Inappropriate Highlighting on Reading Comprehension and Metacognitive Accuracy](https://pubmed.ncbi.nlm.nih.gov/19650523/) · 2009 · 直接先例 · 摘要

**研究内容**　预先划错重点会损害阅读理解。阅读这类段落时，学生对理解和答题表现的自评与实际测验成绩负相关。

**差别与检验**　它提供了错误标记的对照，但未让发送者在问题揭晓前自选一个位置，再与同预算无标记组比较。

**原文定位**　Abstract

### DLG-02

[Transactive Memory in Close Relationships](https://dtg.sites.fas.harvard.edu/DANWEGNER/pub/Wegner%2CErber%2C%26Raymond1991.pdf#page=4) · 1991 · 部分重合 · 段落

**研究内容**　恋人和临时搭档共同学习、分别回忆。未分配记忆类别时，恋人合计回忆的不同项目更多，指定分工后优势逆转。

**差别与检验**　学习时不许交流，因而不能估计把一个位置传给搭档的增量效果。

**原文定位**　Results, Figure 1 and planned comparisons, p. 926

### DLG-04

[Twelve-Month-Olds Communicate Helpfully and Appropriately for Knowledgeable and Ignorant Partners](https://pubmed.ncbi.nlm.nih.gov/18721918/) · 2008 · 部分重合 · 摘要

**研究内容**　在两项实验中，成人寻找物品时，若成人先前没看见物品落下，十二个月大的婴儿更常指向它。

**差别与检验**　婴儿已经知道物品在哪里，测量的是指向频率，尚未检验答案未知时这个位置对接收者的净收益。

**原文定位**　Abstract

### DLG-06

[Joint Attention Supports Working Memory When Gaze Cues Are Reliable and Task-Relevant](https://pmc.ncbi.nlm.nih.gov/articles/PMC12672612/) · 2026 · 部分重合 · 段落

**研究内容**　实验一告知参与者视线没有预测力，提示有一半有效，辨别力未见显著差异。实验二告知视线具有预测力，提示有四分之三有效，有效提示下辨别力更高。

**差别与检验**　线索由实验者安排，可靠性和说明同时改变，不能据此推断同伴能自主挑中有用的位置。

**原文定位**　Experiments 1 and 2, design and results, Tables 1–2. Online 2025, volume 88 (2026)

### DLG-08

[Optimally Interacting Minds](https://pubmed.ncbi.nlm.nih.gov/20798320/) · 2010 · 部分重合 · 摘要

**研究内容**　在视觉辨别任务中，感知能力接近的两人自由交流后优于较强的一人，差距很大时反而更差。共享置信度的模型能解释这一差异。

**差别与检验**　交流发生在已有判断之后，还需与在形成判断前只传一个位置的方案按相同成本比较。

**原文定位**　Abstract

### DLG-09

[Pooling of Unshared Information in Group Decision Making: Biased Information Sampling During Discussion](https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/vorlesungkommunikation/stasser_titus_unsharedinfogroupdisc_jpsp1985.pdf#page=10) · 1985 · 部分重合 · 段落

**研究内容**　模拟选举时，成员分散掌握的资料合起来本可纠正偏差，讨论却倾向于强化支持原先领先者的信息，未能可靠选出完整资料下的最佳人选。

**差别与检验**　讨论目标和候选人已知，尚未单独检验只指向一条他人忽略的证据能否胜过等成本自由讨论。

**原文定位**　Abstract and discussion of the unshared conditions, pp. 1467, 1476

### DLG-10

[Groups Perform Better Than the Best Individuals on Letters-to-Numbers Problems: Effects of Group Size](https://pdodds.w3.uvm.edu/files/papers/others/everything/laughlin2006a.pdf#page=6) · 2006 · 部分重合 · 段落

**研究内容**　在字母与数字配对题中，三至五人组比同等人数独立解题者中最佳一人用更少轮次解出问题。两人组与最佳个体的差异未达显著。

**差别与检验**　轮次没有把所有参与者的时间和交流开销合计，实验也未限制只能传一个位置。

**原文定位**　Discussion, Group Versus Individual Performance, p. 649

### DLG-11

[Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance](https://aiweb.cs.washington.edu/ai/pubs/bansal-chi21.pdf#page=2) · 2021 · 部分重合 · 段落

**研究内容**　三项任务均出现人机组合胜过双方单独表现的情形。与展示建议和置信度相比，增加解释没有进一步改善组合表现，却提高了人接受错误建议的概率。

**差别与检验**　AI 已给出候选答案，尚未把这种影响与提前发送、完全不含答案的位置提示分开。

**原文定位**　Introduction and Figure 1, PDF p. 2

### DLG-12

[Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) · 2022 · 部分重合 · 摘要

**研究内容**　对同一道题采样多条推理路径，再按最终答案聚合。在所测算术与常识推理基准上，这一策略优于贪心解码。

**差别与检验**　不同路径得到同一答案可以来自独立采样，不能据此估计路径之间传一个位置的额外价值。

**原文定位**　Abstract, arXiv submission in 2022, ICLR 2023

### DLG-13

[Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://proceedings.mlr.press/v235/du24e.html) · 2024 · 部分重合 · 摘要

**研究内容**　多个模型实例先分别提出回答，再经过多轮交流修订。作者在多项数学和策略推理任务上报告改善。

**差别与检验**　模型共享完整回答和理由，未把同预算下早期单个位置的贡献从多次完整求解中分离出来。

**原文定位**　Abstract, ICML 2024

### DLG-14

[Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?](https://proceedings.neurips.cc/paper_files/paper/2025/file/934252acd87f254d5d4672fbde283bd2-Paper-Conference.pdf#page=4) · 2025 · 部分重合 · 段落

**研究内容**　在七个语言任务的同模型智能体实验中，仅对初始答案作多数投票就能解释多智能体辩论的大部分增益，辩论并未稳定超过投票。

**差别与检验**　还需在给定总预算下把一次位置交流与把同样资源返还给独立采样投票直接比较。

**原文定位**　Figures 1–2, Table 1 and the comparison on pp. 4–5

### DLG-01

[How a Cockpit Remembers Its Speeds](https://pages.ucsd.edu/~johnson/COGS102B/Hutchins95.pdf#page=8) · 1995 · 理论与方法背景 · 段落

**研究内容**　哈钦斯追踪机组怎样把降落所需的速度预先标在仪表上，稍后用来行动和交叉核对。记忆功能分布在人员、标记和操作程序之间。

**差别与检验**　操作目标已知，也没有在相同工作量下比较保留标记、交换标记和不用标记。

**原文定位**　Figure 3 and surrounding discussion of speed bugs and cross-checks, PDF pp. 8–10

### DLG-03

[Participatory Sense-Making: An Enactive Approach to Social Cognition](https://hannedejaegher.net/wp-content/uploads/2009/11/dejaegherdipaolo07participatorysensemaking.pdf#page=13) · 2007 · 理论与方法背景 · 段落

**研究内容**　德雅赫与迪保罗提出，互动中的协调可以改变个人怎样理解情境，也可能生成各自独处时无从形成的意义。这是理论主张。

**差别与检验**　没有预先封存单个位置，也没有用独立判分验证它是否催生了更好的问题。

**原文定位**　Definition of participatory sense-making, p. 497

<a name="group-05"></a>

## 信息的价值与可用性 (15)

### AI-I3

[A Theory of Usable Information Under Computational Constraints](https://arxiv.org/pdf/2002.10689#page=4) · 2020 · 部分重合 · 段落

**研究内容**　计算能力受限时，处理可提高读出能利用的信息。换了探针函数族，数值也会变。

**差别与检验**　固定可用信息的读出函数族和预算后，能否从同一表示中读出哪种计算更划算，却几乎不改善答题准确率？

**原文定位**　§3.2

### AI-I4

[Conditional probing: measuring usable information beyond a baseline](https://arxiv.org/pdf/2109.09234#page=2) · 2021 · 部分重合 · 段落

**研究内容**　在原有特征上再加表示，衡量额外可用性。预测得准与采取该动作有效要分开。

**差别与检验**　在基线特征上加入表示后，条件探针的预测增益能否转化为同题运行两个动作后核实的净收益？

**原文定位**　Method

### AI-I5

[Source Coding with a Side Information "Vending Machine"](https://arxiv.org/pdf/0904.2311#page=4) · 2009 · 部分重合 · 段落

**研究内容**　观察信息要花成本，动作在消息到达前后可有不同价值。结论依赖源模型与渐近标准。

**差别与检验**　在单次请求的成本和期限内，先付费取证相对见到消息再取证的优势，在哪些行动受限时仍成立？

**原文定位**　Theorem 1–2

### AI-I6

[Source Coding with in-Block Memory and Causally Controllable Side Information](https://arxiv.org/pdf/1301.0926#page=4) · 2013 · 部分重合 · 段落

**研究内容**　编码树允许根据已见结果改变块内取证。自适应观察可以按结果分支。

**差别与检验**　允许按已见结果继续取证后，若所有索引键同样可读，保留一次晚选机会能否抵偿等待和搬运成本？

**原文定位**　Proposition 1

### AI-I7

[On Real Time Coding with Limited Lookahead](https://arxiv.org/pdf/1105.5755#page=17) · 2011 · 部分重合 · 段落

**研究内容**　有限前视、取证成本和实时决策已有刻画。真实提前看到未来符号，与根据当前残差猜未来需求有不同信息集。

**差别与检验**　若只能从当前状态预测未来需求，预测与搬运结束后是否还来得及改变读取动作？

**原文定位**　§VII

### REF-07

[MacKay — Information-Based Objective Functions for Active Data Selection](https://authors.library.caltech.edu/records/efefp-2j353) · 1992 · 部分重合 · 摘要

**研究内容**　根据候选测量预期带来的信息量选择下一次观测，准则取决于采用的模型和假设空间。

**差别与检验**　对问题尚未形成时留下的标记，需要另测这种信息增益能否转化为可核验的发现。

**原文定位**　Neural Computation 4(4), pp. 590–604, abstract

### AI-I1

[Blackwell’s comparison of experiments](https://tamuz.caltech.edu/teaching/info.pdf#page=3) · 理论与方法背景 · 段落

**研究内容**　在共同的可行决策问题里，较丰富信号若可模拟另一信号，可忽略增量并保底。不能由此假定模拟免费或期限相同。

**差别与检验**　在模拟另一信号也要付费的条件下，较丰富的观察能否只提高选动作的净收益，同时把答题增益留在等效容差内？

**原文定位**　Lecture notes, Theorem 3.1

### AI-I2

[Justification of Logarithmic Loss via the Benefit of Side Information](https://arxiv.org/pdf/1403.4679#page=2) · 2014 · 理论与方法背景 · 段落

**研究内容**　最优对数损失的下降对应互信息。有基线时取条件版本。文中唯一性还需数据处理公理与字母表大小条件。准确率不享有这个等式。

**差别与检验**　从最优对数损失转到受限读出时，仍需分别估计答案正确率变化和按信号选动作的净收益。

**原文定位**　Theorem 1, Corollary 1

### REF-19

[QuantEcon — Blackwell’s Theorem on Comparing Experiments](https://python.quantecon.org/blackwell_kihlstrom.html) · 2026 · 理论与方法背景 · 规范和讲义

**研究内容**　讲义从后验分布的凸序和凹不确定性函数两方面说明，信息细化如何影响决策价值。

**差别与检验**　要计算一个具体信号的购买阈值，还需给出可选动作、损益和获取信号的代价。

**原文定位**　Theorem 30.2 on posterior spreads and Section 30.7 on uncertainty reduction

### REF-22

[Blackwell — Equivalent Comparisons of Experiments](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-24/issue-2/Equivalent-Comparisons-of-Experiments/10.1214/aoms/1177729032.full) · 1953 · 理论与方法背景 · 段落

**研究内容**　在统计实验的比较中，随机粗化关系刻画了何时一种观察能在各决策问题上匹配另一种观察的期望效用。

**差别与检验**　对于固定的两个动作，仍须找出哪些观察会改变最优选择，并扣除获取信息的代价。

**原文定位**　Annals of Mathematical Statistics 24(2), pp. 265–272, equivalent comparison criteria

### REF-23

[Monitoring Experts — Comparison of Combined Experiments](https://onlinelibrary.wiley.com/doi/full/10.3982/TE4017) · 2021 · 理论与方法背景 · 二手

**研究内容**　文中转引了条件独立实验的组合性质，说明在共同附加实验下如何保持信息次序。

**差别与检验**　当额外观察会占用后续行动所需的资源时，需重新核算可行的行动集合。

**原文定位**　Secondary citation of Blackwell and Girshick (1954), Theorem 12.3.1, p. 332

### REF-24

[Strassen — The Existence of Probability Measures with Given Marginals](https://doi.org/10.1214/aoms/1177700153) · 1965 · 理论与方法背景 · 摘要

**研究内容**　论文给出一列概率测度能够成为同一鞅的各期边缘分布的充要条件。

**差别与检验**　要把存在性结果变成可执行的信息处理步骤，还需构造能在预算内计算的转换规则。

**原文定位**　Annals of Mathematical Statistics 36(2), pp. 423–439, abstract referring to Theorem 8

### REF-25

[Polyanskiy and Wu — Lectures on f-Divergences](https://people.lids.mit.edu/yp/homepage/data/LN_fdiv.pdf) · 理论与方法背景 · 规范和讲义

**研究内容**　讲义中的 Pinsker 不等式用相对熵给出总变差距离的上界。

**差别与检验**　把局部输出分布距离用于判断是否值得重算，还需把该界传递到整条轨迹的最终得分。

**原文定位**　Lecture notes on f-divergences, Pinsker’s inequality

### ARC-02

[Information-Theoretic Bounds for Adaptive Sparse Recovery](https://arxiv.org/abs/1402.5731) · 2014 · 理论与方法背景 · 段落

**研究内容**　在测量方式可依赖过去观测的稀疏恢复问题中，作者用逐次互信息限制识别非零位置所需的样本数。

**差别与检验**　若只需选中收益更高的动作，恢复全部非零位置的样本下界未必仍适用。

**原文定位**　Adaptive measurement model and Fano bound for support recovery

### ARC-21

[Weighted Garbling](https://arxiv.org/abs/2410.21694) · 2024 · 理论与方法背景 · 摘要

**研究内容**　作者用加权信息退化来比较实验，刻画一种实验在不同静态决策问题中能保证另一实验多少比例的信息价值。

**差别与检验**　若取得或解码信号会消耗动作预算，仍需在剩余可行的动作间重算净收益。

**原文定位**　Abstract on weighted garbling and comparison of experiments

<a name="group-06"></a>

## 选择、因果与停时 (11)

### AI-D1

[Krause and Guestrin · Optimal Value of Information](https://las.inf.ethz.ch/files/krause05optimal.pdf#page=4) · 2005 · 部分重合 · 段落

**研究内容**　区分一次定好观测和按结果继续取证。链图与局部回报可动态规划，更一般离散多树上的条件计划已很难。

**差别与检验**　在固定观察与条件观察都可行时，哪次具体写入会使后续取证无法在同一预算内恢复提前行动的收益？

**原文定位**　Theorem 2, Corollary 5

### AI-D2

[Hay et al. · Selecting Computations](https://aima.cs.berkeley.edu/~russell/papers/uai12-meta.pdf#page=4) · 2012 · 部分重合 · 段落

**研究内容**　把内部计算当成付费行动。固定单价的模型中，最优期望计算数受完全信息价值除以单价约束。需检查计算是否还直接改变可用的解。

**差别与检验**　若一次计算还能直接产生候选解，如何在同等读出成本下区分选对计算的收益和更会预测答案的收益？

**原文定位**　Theorem 4–5

### AI-D4

[Jarrett et al. · Inverse Active Sensing](https://proceedings.mlr.press/v119/jarrett20a/jarrett20a.pdf) · 2020 · 部分重合 · 段落

**研究内容**　带随机截止时间的取证、继续与停止。真实硬件拥塞与 Transformer 计算图要另给模型。

**差别与检验**　把随机截止时间落实到具体的传输和计算队列后，哪一项资源耗尽会使晚决策者无法追平？

**原文定位**　Proposition 1–5

### REF-08

[Kaelbling, Littman and Cassandra — Planning and Acting in Partially Observable Stochastic Domains](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf) · 1998 · 部分重合 · 摘要

**研究内容**　部分可观测决策模型把状态转移、观察、信念更新和后续行动价值放在同一规划问题中。

**差别与检验**　用于读取或停止决策时，还要给出推理过程中能够及时获得的观察量和取得它们的成本。

**原文定位**　Belief-state updates and planning under partial observability

### REF-14

[Ross et al. — Online Planning Algorithms for POMDPs](https://pmc.ncbi.nlm.nih.gov/articles/PMC2748358/) · 2008 · 部分重合 · 段落

**研究内容**　综述有限时域的分段线性凸值函数，并说明在折扣模型中，完整前瞻怎样衰减叶节点的估值误差。

**差别与检验**　若在线策略只探索少量分支或依赖估计的转移规律，需要另算截枝与模型估计带来的误差。

**原文定位**　Finite-horizon value functions and the discounted full-depth lookahead error bound

### REF-15

[Approximate Solutions to Optimal Stopping Problems](https://papers.nips.cc/paper/1297-approximate-solutions-to-optimal-stopping-problems) · 1996 · 部分重合 · 摘要

**研究内容**　摘要报告了折扣马尔可夫链上用线性函数近似继续价值的收敛和误差分析。

**差别与检验**　在推理任务中使用该结论，须先检验状态假设并说明在线策略怎样估计继续计算的收益。

**原文定位**　Abstract, discounted stopping on an irreducible aperiodic Markov chain

### REF-26

[Schulman et al. — Trust Region Policy Optimization](https://proceedings.mlr.press/v37/schulman15.pdf) · 2015 · 部分重合 · 段落

**研究内容**　折扣回报的策略差可以写成沿新策略访问的轨迹累加旧策略的行动优势。

**差别与检验**　估算连续多次改动的效果时，需要掌握新策略会访问哪些历史，并核算每次行动的成本。

**原文定位**　Section 2, expected return difference under the new policy’s visitation distribution

### AI-D3

[Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization](https://arxiv.org/pdf/1003.3967#page=11) · 2010 · 理论与方法背景 · 段落

**研究内容**　等成本、适应性单调与适应性次模等条件下有贪心近似保证。新线索使下次读取更值钱时，条件可能失效。

**差别与检验**　若第一条线索会提高下一次读取的边际价值，仍需检验贪心取证相对于保留一次条件选择会损失多少。

**原文定位**　Definition 3, Theorem 5

### AI-D5

[Tian and Pearl · Probabilities of Causation](https://ftp.cs.ucla.edu/pub/stat_ser/R271-A.pdf#page=15) · 2000 · 理论与方法背景 · 段落

**研究内容**　两组边缘正确率只约束单向翻转率的区间。同题配对还要约定如何共享外部随机数。

**差别与检验**　要分辨哪些题由回放救回、哪些题反受损，还需约定两条分支的随机数如何共享并取得同题配对结果。

**原文定位**　Eq. 23

### AI-D6

[Khan et al. · Off-policy Evaluation Beyond Overlap](https://faculty.washington.edu/msaveski/assets/publications/2024_ope_lipschitz/paper.pdf#page=5) · 2024 · 理论与方法背景 · 段落

**研究内容**　单步、一定平滑性条件下，未覆盖动作可获部分识别界。多步自生成轨迹不能从原生终值直接还原。

**差别与检验**　当补读和回放产生不同的多步生成路径时，仍需界定只记录原策略终值能识别多少逐题收益差。

**原文定位**　Theorem 4.5

### ARC-12

[Adaptivity in Adaptive Submodularity](https://arxiv.org/abs/1911.03620) · 2019 · 理论与方法背景 · 段落

**研究内容**　作者在自适应单调和自适应次模条件下研究减少顺序决策轮数对近似质量的影响。

**差别与检验**　若读到第一条线索反而使第二次读取更有价值，需重新检验近似保证所需的边际递减条件。

**原文定位**　Conditional expected marginal gain and adaptivity guarantees

<a name="group-07"></a>

## 查询复杂度与记忆 (7)

### AI-C3

[Systematic Data Structure Lower Bounds via the Query-with-Sketch Model](https://arxiv.org/pdf/2609.18024#page=13) · 2026 · 部分重合 · 段落

**研究内容**　允许先给输入摘要再自适应询问。需控制摘要之后剩下的困难度。其具体应用不能直接移植到任意检索任务。

**差别与检验**　给双方同样的预处理摘要和原文读取权后，一个提问前的位置标记还能缩小多少搜索范围？

**原文定位**　Definition 2.1, Lemma 2.5

### AI-C4

[Pre-Query Retention with Bounded Bit and Word Retrieval](https://arxiv.org/pdf/2610.25098#page=7) · 2026 · 部分重合 · 段落

**研究内容**　先写摘要、后给查询、再读有限个原始字。在覆盖全部布尔查询等强条件下有精确保留界。自然语言提问的类小得多。

**差别与检验**　把查询限制为后来才提出的自然语言问题后，保留一个位置相较于等问题出现后再读原文能多解决多少题？

**原文定位**　Theorem 5

### AI-C6

[How Much Cache Does Reasoning Need? Depth-Cache Tradeoffs in KV-Compressed Transformers](https://arxiv.org/pdf/2604.17935#page=7) · 2026 · 部分重合 · 段落

**研究内容**　均匀置换上，预先固定与受局部性限制的动态缓存，整链命中概率可强烈分离。指标是整链命中。

**差别与检验**　局部动态缓存提高整链命中率时，在计入更新费用后是否也提高了最终回答的正确率？

**原文定位**　Theorem 3.8–3.9

### AI-C7

[Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers](https://arxiv.org/pdf/2612.12433#page=6) · 2026 · 部分重合 · 段落

**研究内容**　双向指针任务、有限精度、未上下文化输入缓存及特定分区带宽条件下，冻结至少 k 轮，可更新构造用 ⌈log₂(k+1)⌉ 轮。可更新端会并行改写多个位置。不能直接推出真实预填缓存的等费优势。

**差别与检验**　若输入缓存已含上下文且并行改写逐项计费，可写缓存减少的轮次还能否让动作更早生效？

**原文定位**　Theorem 4–5

### AI-C1

[An Adaptivity Hierarchy Theorem for Property Testing](https://arxiv.org/pdf/1702.05678#page=11) · 2017 · 理论与方法背景 · 段落

**研究内容**　部分指针问题即使允许随机化和线性查询，少一轮仍要付代价。必须保留原来的查询类别。

**差别与检验**　将有限轮查询下界用于提前读取前，须明确一层允许哪些并行查询，以及少一轮会错过哪次行动。

**原文定位**　Lemma 4.4

### AI-C2

[An Exact Rounds-versus-Queries Trade-off for Pointer Chasing, Machine-Checked in Lean 4](https://arxiv.org/pdf/2510.08577v5#page=7) · 2025 · 理论与方法背景 · 段落

**研究内容**　k 张独立原始表、每张 m≥2 个位置、确定性最坏情况、1≤d≤k 轮，逐格查询数恰为 (k−d)m+d。只据 v5。无免费学习键。

**差别与检验**　若先看到学习得到的索引键，逐格读取原始指针表的轮次代价还有多少会保留到实际检索中？

**原文定位**　v5 Theorem 4.1

### AI-C5

[Theoretical limitations of multi-layer Transformer](https://arxiv.org/pdf/2412.02975#page=2) · 2024 · 理论与方法背景 · 段落

**研究内容**　为特定函数复合任务给出因果 Transformer 深度与规模分离。层数与原始查询轮数不能随意等同。

**差别与检验**　把序贯复合的深度限制转成可用时间前，需测出哪一层能完成信号读出并让动作在截止前生效。

**原文定位**　Theorem 1.1, Corollary 1.2

<a name="group-08"></a>

## 证据恢复与状态修复 (15)

### AI-R1

[CompKV: Compensation-Aware KV Selection for Long-Context LLM Inference](https://arxiv.org/pdf/2609.26300#page=17) · 2026 · 直接先例 · 段落

**研究内容**　同样多精读块，补偿算子不同可改变最优保留集合。目标是注意力分布的局部 KL。

**差别与检验**　补偿规则使局部注意力误差最小的保留集合发生变化时，首次读取前能否据此预测回放相对补读的最终得分差？

**原文定位**　Eq. 4, Appendix A.5 Eq. 34–35

### AI-R2

[Where Should a KV-Cache Repair Budget Go? Distractor Structure and Contextual Compatibility in Non-Prefix Reuse](https://arxiv.org/pdf/2611.06397#page=5) · 2026 · 直接先例 · 段落

**研究内容**　复用非前缀块时，依当前缓存重算目标块，七组均胜过植入完整前向的目标 KV，四组通过 Holm 校正。不能据此推出任一迟到证据都要回放。

**差别与检验**　在原文和首轮选择相同、双方都拿到迟到证据的条件下，哪一类题还值得付费重算目标块？

**原文定位**　Seven comparisons

### AI-R3

[Sparse Attention with Entropy-Triggered KV Refresh](https://arxiv.org/pdf/2611.38285#page=2) · 2026 · 直接先例 · 段落

**研究内容**　按当前熵触发全历史稠密刷新，区分修复积累误差与只改当前注意力。强晚决策对照。

**差别与检验**　将按当前熵触发全历史刷新作为对照，早期信号能否更便宜地找出短回放比补读更有效的题？

**原文定位**　SparseRepairer

### AI-R7

[Tail-Replay: Escaping the Curse of Linear Attention in Prefix Caching for Hybrid LLMs](https://arxiv.org/pdf/2608.30310#page=1) · 2026 · 直接先例 · 段落

**研究内容**　少量近期记录可近似重建混合模型递推态。短回放本身已有工程先例。

**差别与检验**　仅凭近期记录近似重建递推态后，哪些题的最终答案仍会因缺少早期完整存档而改变？

**原文定位**　Method

### AI-R8

[Just Let Linear States Forget the Distant Past: Prefix Caching via Suffix Replay for Hybrid LLMs](https://arxiv.org/abs/2609.33477) · 2026 · 直接先例 · 摘要

**研究内容**　利用衰减近似恢复任意受支持页面边界的状态。是反驳“必须提前存全态”的便宜替代。

**差别与检验**　若允许在页边界用短后缀重建状态，什么误差或期限约束仍迫使系统提前存下完整状态？

**原文定位**　Abstract

### AI-R4

[Exact Record Omission in Delta Attention: A Transport Criterion, Its Cost, and a Replay Certificate](https://arxiv.org/pdf/2609.06872#page=4) · 2026 · 部分重合 · 段落

**研究内容**　精确算术下，边界差异传输恰成立当且仅当后续新增偏差的累积项抵消。判条件需要两轨迹中的量。

**差别与检验**　若只能使用首次读取前可见的量，能否预判两条轨迹的后续偏差是否会抵消到足以保住最终答案？

**原文定位**　Theorem 1

### AI-R5

[Budgeted KV-Cache Repair for Evolving Contexts](https://arxiv.org/abs/2610.17338) · 2026 · 部分重合 · 摘要

**研究内容**　删除上下文片段后，既存 KV 仍含其影响，在有限重算额度下修复。要固定本题的原始文本和干预时刻。

**差别与检验**　若原文始终不删改，只有证据到达时间不同，有限重算预算应在哪些题上用于回放？

**原文定位**　Abstract

### AI-R6

[PatchKV: Efficient KV Cache Recovery for Dynamically Edited LLM Contexts](https://arxiv.org/abs/2609.26219) · 2026 · 部分重合 · 摘要

**研究内容**　中部编辑后局部重算并处理远处受影响块。仅用“原文相同但历史不同”不足以主张新颖。

**差别与检验**　将中途编辑换成同一原文中的迟到更正后，能否在首次读取前判断哪些远处的计算必须一起重做？

**原文定位**　Abstract

### AI-R9

[HiState: Hierarchical Prefix Cache Management for Hybrid LLM Serving in Agentic Workloads](https://arxiv.org/abs/2610.41508) · 2026 · 部分重合 · 摘要

**研究内容**　按层级管理混合模型检查点，动态调节间距与淘汰。只做检查点位置优化新意不足。

**差别与检验**　允许按层级动态调整检查点间距后，哪一次状态覆盖仍会使最晚可行的存档策略无法追平提前保存？

**原文定位**　Abstract

### AI-R10

[To Keep or Not to Keep: Learning KV Cache Retention in Disaggregated LLM Serving Systems](https://arxiv.org/pdf/2610.28637#page=6) · 2026 · 部分重合 · 段落

**研究内容**　保留决策已考虑重算、传输、存储。服务端复用效用和任务正确率分开。

**差别与检验**　把重算、搬运和存储都计费后，提前保留缓存在哪些请求上能比晚重建多答对题？

**原文定位**　§4.3, Eq. 10

### AI-R11

[Behavior-Preserving KV Cache Compression](https://arxiv.org/abs/2610.06479) · 2026 · 部分重合 · 摘要

**研究内容**　用预测输出分布变化评估候选淘汰。应作为强局部估计量。

**差别与检验**　淘汰前估计的预测分布变化，能否区分后续只需补读的题和付费回放才会答对的题？

**原文定位**　Abstract

### AI-R12

[Risk-Controlled KV-Cache Eviction: From Memory Budgets to Risk Targets](https://arxiv.org/abs/2609.27981) · 2026 · 部分重合 · 摘要

**研究内容**　控制相对完整缓存的显著效用退化频率。总体认证和读取前逐题决定用途不同。

**差别与检验**　在总体退化风险受控的条件下，首次读取前怎样识别回放会比补读改善或损害最终答案的具体请求？

**原文定位**　Abstract

### AI-R13

[Error Certificates for KV-Cache Eviction via Randomized Design](https://arxiv.org/abs/2607.21475) · 2026 · 部分重合 · 摘要

**研究内容**　以已知概率随机保留尾项，估计逐步淘汰误差。终局分支切换仍需论证。

**差别与检验**　从随机保留得到的逐步误差估计，能否预告哪次遗漏会让补读与回放在后续生成中走向不同答案？

**原文定位**　Abstract

### AI-R14

[Fast to Start, Slow to Finish: Revisiting Position-Independent Caching for Reasoning Models](https://arxiv.org/abs/2611.41720) · 2026 · 部分重合 · 摘要

**研究内容**　对位置无关缓存以完整轨迹回放诊断推理损害。首词延迟不足以反映完成请求的代价。

**差别与检验**　若事前无法看到完整参考轨迹，能否在首次读取前预测为纠错重算所花的时间会换回多少最终正确率？

**原文定位**　Abstract

### AI-R15

[How to use and interpret activation patching](https://arxiv.org/abs/2404.15255) · 2024 · 理论与方法背景 · 摘要

**研究内容**　机制干预需明确定义破坏、恢复和评分。移植所得的改善不足以说明在线可达到。

**差别与检验**　若在线时拿不到用于移植的正确激活，系统能否靠同样可获得的证据和预算选出有效的补救动作？

**原文定位**　Tutorial abstract

<a name="group-09"></a>

## 循环、路由与自适应深度 (26)

### ARC-08

[Adaptive Computation Time for Recurrent Neural Networks](https://arxiv.org/abs/1603.08983) · 2016 · 直接先例 · 摘要

**研究内容**　ACT 让递归网络学习为每个输入分配多少内部计算步。

**差别与检验**　能否在相同读出成本下，先判断多算一步是否值得，再达到可靠预测答案的水平？

**原文定位**　Abstract on Adaptive Computation Time for recurrent networks

### ARC-14

[PonderNet: Learning to Ponder](https://arxiv.org/abs/2107.05407) · 2021 · 直接先例 · 摘要

**研究内容**　PonderNet 端到端学习何时停止，在预测表现和计算量之间权衡。

**差别与检验**　在相同训练和读出预算下，停止信号是否比直接预测答案更早达到可用水平？

**原文定位**　Abstract on learned halting and computation cost

### ARC-18

[Pre-gated MoE: An Algorithm-System Co-Design for Fast and Scalable Mixture-of-Expert Inference](https://arxiv.org/abs/2308.12066) · 2023 · 直接先例 · 摘要

**研究内容**　预门控机制提前判断需要哪些专家，使系统可以更早安排从 CPU 到 GPU 的权重搬运。

**差别与检验**　在搬运预算和期限相同的情况下，提前得到的信号能否改善最终选用的专家组合和答题质量？

**原文定位**　Abstract on pre-gating and expert weight transfer

### ARC-23

[Fate: Fast Edge Inference of Mixture-of-Experts Models via Cross-Layer Gate](https://arxiv.org/abs/2502.12224) · 2025 · 直接先例 · 摘要

**研究内容**　Fate 利用跨层门控信息提前预测专家需求，支持专家预取和缓存管理。

**差别与检验**　若允许预测结果改变实际执行的专家，须另测误选损失能否由节省的传输成本抵偿。

**原文定位**　Abstract on cross-layer expert prediction and prefetching

### ARC-24

[Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524) · 2025 · 直接先例 · 摘要

**研究内容**　Mixture-of-Recursions 让词元共享递归模块并按输入选择计算深度，同时研究缓存策略。

**差别与检验**　给固定深度策略相同总预算后，哪些早期信号仍能分辨再执行一轮会改善还是损害最终答案？

**原文定位**　Abstract on recursion routing, parameter sharing and cache policies

### ARC-30

[When Are Experts Misrouted? Counterfactual Routing Analysis in Mixture-of-Experts Language Models](https://arxiv.org/abs/2605.07260) · 2026 · 直接先例 · 段落

**研究内容**　作者固定模型，对同一词元抽取等计算量的替代专家路线，并用已验证推理轨迹中下一词元的概率打分。

**差别与检验**　在看不到后续词元时，哪些低成本观测能提前选出提升整题正确率的替代路线？

**原文定位**　Section 3.1, sampled alternative routes and routing-quality metrics

### ARC-31

[Sparse Layers are Critical to Scaling Looped Language Models](https://arxiv.org/abs/2605.09165) · 2026 · 直接先例 · 摘要

**研究内容**　作者在循环 MoE 中报告，共享层在不同轮次会激活不同专家，并比较提前退出时的计算量与质量。

**差别与检验**　给固定循环方案同样预算后，能否在再次执行前识别哪些输入会因更换专家而获益？

**原文定位**　Abstract on cross-loop routing divergence and early exits

### ARC-33

[Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872) · 2026 · 直接先例 · 摘要

**研究内容**　作者在推理时重复冻结模型的一段连续中间层，并以阻尼子步缓解直接重复带来的退化。

**差别与检验**　在可选区间和费用相同的条件下，按输入选循环区间能否超过表现最好的固定区间？

**原文定位**　Abstract on repeating a frozen middle block with damped updates

### ARC-34

[CHASE: Cache-Hole-Adapted Skip Exit for Looped State-Space Language Models](https://arxiv.org/abs/2607.10110) · 2026 · 直接先例 · 摘要

**研究内容**　CHASE 研究循环 Mamba 提前退出后深层递归状态缺少更新的问题，并用继续训练适应跳过更新的执行方式。

**差别与检验**　在退出前能否判断哪些输入值得花费预算保存状态，让后续短回放改善答案？

**原文定位**　Abstract on skipped recurrent state updates and cache-hole adaptation

### ARC-36

[Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://arxiv.org/abs/2607.14427) · 2026 · 直接先例 · 摘要

**研究内容**　作者测量不同词元的收敛深度，并在所测模型上按相邻轮次的输出稳定性决定何时停止。

**差别与检验**　把检测稳定性的读出开销算入后，这个停止信号能否在新任务上超过同成本的固定深度？

**原文定位**　Abstract on token-level convergence and stability-based stopping

### ARC-37

[Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts](https://arxiv.org/abs/2607.20519) · 2026 · 直接先例 · 摘要

**研究内容**　作者区分停止门如何影响各深度接受的训练监督，以及推理时怎样从形成的轨迹中选择读出位置。

**差别与检验**　固定轨迹形成方式后，最早能在线选择有利出口的信号是否先于可靠的答案读出？

**原文定位**　Abstract on learned halting, depth supervision and trajectory readouts

### ARC-40

[Prefetch-Steered Routing: Deterministic Cache-Aware Expert Selection for Offloaded Mixture-of-Experts Decoding](https://arxiv.org/abs/2610.34721) · 2026 · 直接先例 · 段落

**研究内容**　作者按确定性逻辑缓存调整专家选择，并在 IFEval 等任务上逐题核对实际引擎与评测程序的得分差。

**差别与检验**　在逻辑缓存和搬运预算固定时，额外信号能否事前识别改变专家路线会改善还是损害整题表现？

**原文定位**　Section 6.1 on paired decoding comparisons including IFEval

### ARC-42

[Learning When to Think: Adaptive Internal Computation for Reinforcement Learning](https://arxiv.org/abs/2611.10822) · 2026 · 直接先例 · 摘要

**研究内容**　作者联合训练行动和停止策略，并给出理想状态依赖分配在特定条件下优于同平均深度、与状态无关的停止方案的结果。

**差别与检验**　在每次请求都有硬上限、读取信号也要付费时，哪些可见状态仍足以选对追加计算的时刻？

**原文定位**　Abstract on state-dependent allocation at matched expected depth

### ARC-43

[Evolving Loop Programs: Discovering How Frozen Transformers Should Loop](https://arxiv.org/abs/2611.41108) · 2026 · 直接先例 · 摘要

**研究内容**　作者离线联合搜索循环位置、状态更新与执行控制，保留质量与成本之间具有不同权衡的程序。

**差别与检验**　在程序候选集固定后，计入在线选择开销，逐输入选程序还能否超过最佳固定程序？

**原文定位**　Abstract on offline search over loop structure, state updates and execution controls

### LA-10

[One Model to Loop Them All: Elastic Latent Recurrence for Language Models](https://arxiv.org/abs/2610.12582) · 2026 · 部分重合 · 段落

**研究内容**　对比逐遍更新路由与在后续循环复用首遍的专家选择和权重。

**差别与检验**　选择模型参数与选择历史证据是不同动作，不能共用收益估计。

**原文定位**　ELR · cross-loop route replay

### PG-1783

[DEQ Universal Transformer + Seed-LoRA + Mixture of Depths](https://github.com/openai/parameter-golf/pull/1783) · 2026 · 部分重合 · 规范和讲义

**研究内容**　公开的工程提交将固定点迭代与深度选择放进同一候选模型。

**差别与检验**　一份提交不能替代提前预测重算价值的配对对照。

**原文定位**　Public engineering submission, PR 1783 description

### ARC-22

[DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products](https://arxiv.org/abs/2502.10297) · 2025 · 部分重合 · 段落

**研究内容**　DeltaProduct 用多个广义 Householder 变换的乘积更新递归状态，并分析有限精度下的状态追踪能力。

**差别与检验**　这种更新能否在补入迟到证据后恢复正确答案，仍需比较沿旧状态继续与重算受影响步骤。

**原文定位**　DeltaProduct state transition and finite-precision state tracking

### ARC-25

[Optimal Stopping vs Best-of-N for Inference Time Optimization](https://arxiv.org/abs/2510.01394) · 2025 · 部分重合 · 摘要

**研究内容**　作者在奖励分布未知时，让系统逐次决定是否值得再付费生成一个候选答案。

**差别与检验**　若续算会改变同一条推理路径的内部状态，采样停止规则能否预测继续与立即作答的收益差？

**原文定位**　Abstract on sequential sampling with unknown reward distributions

### ARC-29

[Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999) · 2026 · 部分重合 · 摘要

**研究内容**　在 Sudoku-Extreme 的单块通用 Transformer 实验中，作者报告记忆词元数量会影响解题表现和停止深度。

**差别与检验**　若记忆容量和总计算量固定，哪种早期状态能辨认出值得额外迭代的题目？

**原文定位**　Abstract on memory tokens and halting in Sudoku-Extreme

### ARC-35

[Spectral Margins and Memory Routing in Looped Transformers](https://arxiv.org/abs/2607.10681) · 2026 · 部分重合 · 摘要

**研究内容**　在小型循环 Transformer 中，作者观察到局部稳定的固定点附近仍可能出现单步扰动放大。

**差别与检验**　这种短时放大会在何时改变后续读取选择或最终答案，仍需沿实际轨迹检验。

**原文定位**　Abstract on local stability, carry and transient growth

### ARC-38

[Decoding Looped Transformers Better for (Almost) Free](https://arxiv.org/abs/2610.02185) · 2026 · 部分重合 · 摘要

**研究内容**　LoopCD 对比早轮和末轮的预测或隐藏状态，用两者的差异引导下一词元的选择。

**差别与检验**　在末轮尚未计算时，能否仅凭已有轮次判断继续计算是否值得？

**原文定位**　Abstract on contrastive decoding with early and final recurrent passes

### ARC-39

[Answer Delivery Under a Shared Token Budget: An Audited Study of Stopping and Finalization](https://arxiv.org/abs/2610.26384) · 2026 · 部分重合 · 摘要

**研究内容**　作者把引导模型交付最终答案的提示计入共同词元预算，并用消融实验区分提示和停止规则的作用。

**差别与检验**　若保留交付答案所需的预算，哪些前缀仍适合提前停止，哪些值得继续推理？

**原文定位**　Abstract on charged finalization cues and delivered answers

### ARC-41

[Early Stopping in Large Reasoning Models: A Survey and Empirical Audit of Efficiency and Reliability](https://arxiv.org/abs/2611.00166) · 2026 · 部分重合 · 摘要

**研究内容**　作者在相同推理轨迹上回放多种提前停止方法，并将核验和作答消耗的词元一起计入。

**差别与检验**　若停止信号的计算也会影响后续生成，在线执行后各方法在同一预算下的排序是否保持？

**原文定位**　Abstract on trajectory replay and token accounting for early stopping

### LA-13

[Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538) · 2017 · 理论与方法背景 · 摘要

**研究内容**　稀疏门控让不同输入选择不同专家，增加容量和单次计算可以分开讨论。

**差别与检验**　这给出可选动作，额外付费改路由的净价值需独立核验。

**原文定位**　Abstract

### ARC-15

[Contraction Theory for Nonlinear Stability Analysis and Learning-based Control: A Tutorial Overview](https://arxiv.org/abs/2110.00675) · 2021 · 理论与方法背景 · 段落

**研究内容**　教程在一致正定度量和收缩条件下给出离散系统受扰轨迹偏差的界。

**差别与检验**　要把轨迹偏差界用于补读后的推理，还须处理离散选块切换并检验最终答案是否改变。

**原文定位**　Theorem 2.8 on discrete-time contraction with disturbances

### ARC-19

[How Sparse Attention Approximates Exact Attention? Your Attention is Naturally n^C-Sparse](https://arxiv.org/abs/2404.02690) · 2024 · 理论与方法背景 · 段落

**研究内容**　作者在给定输入假设下，分析仅保留较大注意力项对归一化注意力权重的近似误差。

**差别与检验**　还需把权重偏差传到值向量和下游计算，才能判断遗漏是否值得重算。

**原文定位**　Theorem 6.1 on approximation of normalized attention weights

<a name="group-10"></a>

## 选择成本与注意力 (7)

### LA-14

[I/O Complexity of Attention, or How Optimal is FlashAttention?](https://proceedings.mlr.press/v235/saha24a.html) · 2024 · 理论与方法背景 · 摘要

**研究内容**　对精确注意力给出分存储容量区间的 I/O 界。

**差别与检验**　不能用精确注意力的复杂度直接定价选择性近似读取。

**原文定位**　ICML 2024 · Abstract

### REF-09

[Williams, Waterman and Patterson — Roofline](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/Archive/EECS-2008-134.pdf#page=3) · 2008 · 理论与方法背景 · 段落

**研究内容**　用峰值算力、内存带宽和运算强度估计可达到的性能上限。

**差别与检验**　比较两种读取策略还得核算它们实际搬运的数据、缓存复用和等待时间。

**原文定位**　Berkeley technical report EECS-2008-134, operational intensity and memory bandwidth

### REF-10

[Dean and Barroso — The Tail at Scale](https://research.google/pubs/the-tail-at-scale/) · 2013 · 理论与方法背景 · 摘要

**研究内容**　讨论分布式服务中少数慢请求怎样影响整体响应时间，以及如何缓解尾延迟。

**差别与检验**　评估自适应计算还需把每次额外动作与同批请求的排队和完成时间联系起来。

**原文定位**　Tail latency and variability in large-scale services

### ARC-13

[Attention is Not All You Need: Pure Attention Loses Rank Doubly Exponentially with Depth](https://arxiv.org/abs/2103.03404) · 2021 · 理论与方法背景 · 段落

**研究内容**　在给定权重条件下，作者用路径分解证明去掉跳连和前馈层的纯自注意力会迅速趋向各位置输出相同。

**差别与检验**　若实际循环保留残差和专家分支，还需检验可区分动作的信号会在哪一步衰减。

**原文定位**　Path decomposition and rank collapse without skip connections or MLPs

### ARC-17

[Fast Attention Requires Bounded Entries](https://arxiv.org/abs/2302.13214) · 2023 · 理论与方法背景 · 段落

**研究内容**　作者在对数维度等条件下分析输入元素幅值如何影响近似注意力的可达时间复杂度。

**差别与检验**　计算复杂度界要转成行动时限，还需计入信号读出、证据传输和实际并行度。

**原文定位**　Bounded-entry approximation algorithm and conditional time lower bound

### ARC-20

[On Fine-Grained I/O Complexity of Attention Backward Passes](https://arxiv.org/abs/2410.09397) · 2024 · 理论与方法背景 · 段落

**研究内容**　作者用分层存储模型分析注意力反向计算的数据搬运复杂度，并讨论稀疏矩阵乘法的限制。

**差别与检验**　推理时提前取证是否划算，还取决于前向访问方式以及搬运能否在行动前完成。

**原文定位**　Red-blue pebble model and sparse semiring matrix multiplication

### ARC-32

[Approaching I/O-optimality for Approximate Attention](https://arxiv.org/abs/2605.23751) · 2026 · 理论与方法背景 · 段落

**研究内容**　作者在分层存储模型和逐元素加性误差要求下研究降低近似注意力的数据搬运量。

**差别与检验**　要判断何时可等到更晚再选块，仍需把实际可用带宽、选择费用和截止时刻同时计入。

**原文定位**　Elementwise additive error criterion and fast-memory I/O model

<a name="group-11"></a>

## 数学与评估方法 (30)

### REF-02

[Let’s Verify Step by Step](https://cdn.openai.com/improving-mathematical-reasoning-with-process-supervision/Lets_Verify_Step_by_Step.pdf) · 2023 · 部分重合 · 摘要

**研究内容**　比较过程监督与结果监督，并研究利用主动学习挑选值得标注的推理步骤。

**差别与检验**　有标注的步骤评分与在线预测再算一步的净收益需要不同的评测。

**原文定位**　Process supervision, active learning and best-of-N selection

### REF-03

[Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](https://cdn.openai.com/pdf/34f2ada6-870f-4c26-9790-fd8def56387f/CoT_Monitoring.pdf) · 2025 · 部分重合 · 摘要

**研究内容**　研究推理过程监控如何发现利用奖励漏洞的行为，以及优化监控指标后行为可能变得更难识别的风险。

**差别与检验**　将监控信号用于决策后，需要重新测试它还能否可靠预测下一步行动的收益。

**原文定位**　Monitoring experiments and the risk of obfuscation

### REF-06

[Nisan and Wigderson — Rounds in Communication Complexity Revisited](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NOAM/ROUNDS/SICOMP/FINAL/final.pdf) · 1993 · 部分重合 · 摘要

**研究内容**　研究通信协议在轮数受限时所需的通信量，说明减少一轮交互可能显著改变成本。

**差别与检验**　把这种分离用于多轮检索前，需要明确参与方、各自持有的信息和可交换的消息。

**原文定位**　Abstract, exponential gap between k and k − 1 rounds

### REF-17

[Deshpande et al. — Matrix Approximation and Projective Clustering via Volume Sampling](https://theoryofcomputing.org/articles/v002a012/v002a012.pdf) · 2006 · 部分重合 · 段落

**研究内容**　按每行在当前子空间外的残差平方重新分配采样概率，并在规定样本量下控制期望低秩近似误差。

**差别与检验**　检索策略还需解释怎样低成本获得残差信息，以及矩阵误差的变化如何影响最终答案。

**原文定位**　Theorem 1.2, adaptive row sampling and expected squared Frobenius error

### REF-01

[Muthukrishnan — Data Streams: Algorithms and Applications](https://www.researchwithrutgers.org/en/publications/data-streams-algorithms-and-applications/) · 2005 · 理论与方法背景 · 摘要

**研究内容**　综述流式算法怎样在小内存下处理顺序到达的数据，扫描次数、空间和近似精度是不同的约束。

**差别与检验**　比较提前保存和稍后重读时，还得指定原文能否再次访问，以及每次读取的代价。

**原文定位**　2005 survey abstract, Rutgers record

### FM-129

[Exponential State Costs for Two-Way Automata](https://github.com/openai/math/blob/main/lean/docs/129.md) · 2026 · 理论与方法背景 · 段落

**研究内容**　该形式化说明了二向自动机在取补等操作时可能付出很大的状态代价。

**差别与检验**　把这种下界用于注意力需要先给模型之间的归约。

**原文定位**　Formalization scope · 129

### FM-139

[Subpolynomial Query Complexity for Log-Concave Sampling](https://github.com/openai/math/blob/main/lean/docs/139.md) · 2026 · 理论与方法背景 · 段落

**研究内容**　该结果将精确的函数值和梯度查询作为成本单位，比较自适应采样的查询需求。

**差别与检验**　真实计算的访存开销还必须单独测量。

**原文定位**　Formalization scope · 139

### FM-140

[Memory–Sample Lower Bounds for Noiseless Gaussian Regression](https://github.com/openai/math/blob/main/lean/docs/140.md) · 2026 · 理论与方法背景 · 规范和讲义

**研究内容**　该研究组把有限记忆、精度和无噪声高斯回归的样本要求联系起来。

**差别与检验**　需要独立验证模型状态与假设中的存储预算能否对上。

**原文定位**　Formalization scope · 140

### REF-04

[Alur et al. — Hybrid Automata](https://www.cis.upenn.edu/~alur/Hybrid93.html) · 1993 · 理论与方法背景 · 摘要

**研究内容**　混合自动机用离散模式切换和连续变量演化描述同一个系统。

**差别与检验**　建模具体推理程序时，仍须逐项说明切换条件、哪些状态可读与何时写回。

**原文定位**　Hybrid automata and discrete transitions between modes

### REF-05

[Lamport — The TLA+ Hyperbook](https://lamport.azurewebsites.net/tla/hyperbook.html) · 理论与方法背景 · 规范和讲义

**研究内容**　用状态变量、初始条件和下一步关系刻画允许的执行过程，并为性质证明提供规格语言。

**差别与检验**　要判断一次回放能否恢复原有行为，还需规定哪些缓存、计数器和输出属于可观察状态。

**原文定位**　Specification of initial states, next-state actions and invariants

### REF-11

[CompCert C — Semantic Preservation](https://compcert.org/man/manual001.html) · 理论与方法背景 · 规范和讲义

**研究内容**　手册说明如何用可观察行为表述编译正确性，并把语义保持证明分解到编译阶段。

**差别与检验**　检验缓存回放时，需要为原始执行与重算执行另定可观察行为和对应关系。

**原文定位**　CompCert C manual, semantic preservation and compiler correctness

### REF-12

[Jiang, Sontag and Wang — Discrete-Time Input-to-State Stability](https://sontaglab.org/FTPDIR/dt-iss-ifac.pdf) · 1999 · 理论与方法背景 · 段落

**研究内容**　在给定的李雅普诺夫条件下，初始状态的衰减项和输入幅度项共同控制离散系统的状态大小。

**差别与检验**　比较更正前后的两条推理路径，还需约束路径之间的距离以及读出对该距离的敏感性。

**原文定位**　ISS Lyapunov sufficient condition and the state bound in terms of initial state and input norm

### REF-13

[Greenbaum, Pták and Strakoš — Any Nonincreasing Convergence Curve Is Possible for GMRES](https://epubs.siam.org/doi/10.1137/S0895479894275030) · 1996 · 理论与方法背景 · 段落

**研究内容**　对 GMRES 可构造具有指定特征值的矩阵与初始残差，使有限步残差范数遵循给定的非增正序列。

**差别与检验**　这一构造限制了仅凭谱预测迭代进度的做法。模型何时应停止仍取决于额外计算的任务收益。

**原文定位**　Main existence theorem for prescribed GMRES residual norms and eigenvalues

### REF-16

[Bayer, Bürger and Allgöwer — Incremental Input-to-State Stability in Discrete Time](https://skoge.folk.ntnu.no/prost/proceedings/ecc-2013/data/papers/0403.pdf) · 2013 · 理论与方法背景 · 段落

**研究内容**　在增量李雅普诺夫条件下，两条轨迹间的距离受初始差异和输入差异控制。

**差别与检验**　比较重读与回放时，应先证明二者可以表示为同一动态系统在不同输入下的执行。

**原文定位**　Incremental ISS definition and sufficient condition using a two-state Lyapunov function

### REF-18

[Bhatnagar and Bezáková — Coupling](https://simons.berkeley.edu/sites/default/files/docs/4191/coupling.pdf) · 2016 · 理论与方法背景 · 规范和讲义

**研究内容**　讲义用所有耦合中可达到的最小不一致概率刻画两个分布的总变差距离。

**差别与检验**　单步分布的距离要转化为多步输出差异，还需在尚未分歧的历史上逐步控制条件分布。

**原文定位**　Lecture notes, coupling characterization of total variation distance

### REF-20

[Cambridge Statistical Laboratory — The Rao–Blackwell Theorem](https://www.statslab.cam.ac.uk/~rrw1/stats/S03.pdf) · 理论与方法背景 · 规范和讲义

**研究内容**　在平方损失下，用估计量关于充分统计量的条件期望替代它，可以使均方误差不增加。

**差别与检验**　估计误差下降后，仍须判断两个动作的条件收益排序是否改变。

**原文定位**　Lecture notes, Rao–Blackwell theorem and the law of total variance

### REF-21

[den Hollander — Probability Theory: The Coupling Method](https://mathematicaster.org/teaching/lcs22/hollander_coupling.pdf) · 2012 · 理论与方法背景 · 段落

**研究内容**　最大耦合使两次取样不相等的概率达到总变差距离，可测映射也不会放大这个距离。

**差别与检验**　比较逐题成败时，必须说明现实中两种行动的结果怎样配对，最优数学耦合只给出可达极值。

**原文定位**　Theorem 2.12 and Corollary 2.9, maximal coupling and measurable maps

### ARC-01

[Joint Spectral Radius and Path-Complete Graph Lyapunov Functions](https://arxiv.org/abs/1111.3427) · 2011 · 理论与方法背景 · 段落

**研究内容**　路径完备图用一组沿边成立的李雅普诺夫不等式，给出矩阵切换系统的稳定性证书。

**差别与检验**　要判断多循环一次能否改对答案，还需把状态变化与有限步读出和计算成本联系起来。

**原文定位**　Path-complete graph definition and Lyapunov inequalities on edges

### ARC-03

[A useful variant of the Davis–Kahan theorem for statisticians](https://arxiv.org/abs/1405.0680) · 2014 · 理论与方法背景 · 段落

**研究内容**　作者以总体特征值间隔和矩阵扰动控制估计特征子空间的偏差。

**差别与检验**　要保证选块或选专家的结果不变，还需判断子空间偏差会不会抹去候选项之间的分数差。

**原文定位**　Davis–Kahan variant for symmetric matrices with a population eigenvalue gap

### ARC-04

[Approximating Nash Equilibria and Dense Subgraphs via an Approximate Version of Carathéodory's Theorem](https://arxiv.org/abs/1406.2296) · 2014 · 理论与方法背景 · 段落

**研究内容**　近似 Carathéodory 定理在指定范数下给出用少数向量的均值逼近凸组合的误差保证。

**差别与检验**　若必须在计算专家输出之前选定专家，怎样才能低成本找到满足误差要求的集合？

**原文定位**　Approximate Carathéodory theorem for finite p at least two

### ARC-05

[A New Selection Operator for the Discrete Empirical Interpolation Method -- improved a priori error bound and extensions](https://arxiv.org/abs/1505.00370) · 2015 · 理论与方法背景 · 段落

**研究内容**　Q-DEIM 用带列主元的 QR 分解选择观测坐标，并在给定基底上重建向量。

**差别与检验**　若保留坐标是为了回答尚未给定的问题，重建误差能否预测该选择的最终答题收益？

**原文定位**　Q-DEIM coordinate selection by pivoted QR and interpolation formula

### ARC-06

[Generalization in Adaptive Data Analysis and Holdout Reuse](https://arxiv.org/abs/1506.02629) · 2015 · 理论与方法背景 · 段落

**研究内容**　作者分析反复利用留出结果选择下一项分析时，如何限制自适应选择造成的泛化误差。

**差别与检验**　控制重复检验的偏差后，还需独立核验标记是否增加每份材料带来的有效发现。

**原文定位**　Adaptive holdout reuse and approximate max-information

### ARC-07

[Fast Learning Requires Good Memory: A Time-Space Lower Bound for Parity Learning](https://arxiv.org/abs/1602.05161) · 2016 · 理论与方法背景 · 摘要

**研究内容**　作者证明，在所研究的奇偶函数学习问题中，需要二次规模的内存或指数数量的样本。

**差别与检验**　模型可以重读输入或保留摘要时，仍需另算错过一次写入后能否按原预算恢复信息。

**原文定位**　Abstract on learning parity with limited memory

### ARC-09

[Tight Space-Approximation Tradeoff for the Multi-Pass Streaming Set Cover Problem](https://arxiv.org/abs/1703.01847) · 2017 · 理论与方法背景 · 摘要

**研究内容**　多遍流式集合覆盖的结果刻画读取遍数、存储空间和近似质量之间的权衡。

**差别与检验**　要移用到模型的反复读取，须说明并行访问和中间摘要如何影响错过一次读取的代价。

**原文定位**　Abstract on passes, memory and approximation in streaming set cover

### ARC-10

[Selective Classification for Deep Neural Networks](https://arxiv.org/abs/1705.08500) · 2017 · 理论与方法背景 · 段落

**研究内容**　SGR 用标注样本选择置信阈值，并在给定条件下控制被接受样本的分类风险。

**差别与检验**　要选出最值得继续计算的输入，还需比较这些输入在停止和继续两种动作下的实际得分。

**原文定位**　SGR algorithm and binomial risk bounds for accepted samples

### ARC-11

[Computing the Kreiss Constant of a Matrix](https://arxiv.org/abs/1907.06537) · 2019 · 理论与方法背景 · 摘要

**研究内容**　作者给出数值算法，用于计算反映矩阵瞬态放大的 Kreiss 常数。

**差别与检验**　在有限次循环里，哪种放大能改变最终读出，还取决于可达状态、扰动方向和输出映射。

**原文定位**　Abstract on global algorithms for computing Kreiss constants

### ARC-16

[Game-theoretic statistics and safe anytime-valid inference](https://arxiv.org/abs/2210.01948) · 2022 · 理论与方法背景 · 段落

**研究内容**　作者介绍如何用检验鞅和 e 过程，让序贯统计证据在数据依赖的停止时刻仍然有效。

**差别与检验**　统计检验允许择时停止时，计算策略仍需另测提前终止能省多少预算并保住多少正确答案。

**原文定位**　Test martingales and e-processes for anytime-valid inference

### ARC-26

[Softmax is 1/2-Lipschitz: A tight bound across all ℓp norms](https://arxiv.org/abs/2510.23012) · 2025 · 理论与方法背景 · 摘要

**研究内容**　作者证明，当 p ≥ 1 时，标准 softmax 在各个 p 范数下的最优全局利普希茨常数都是 1/2。

**差别与检验**　若路由分数的微小变化会换掉入选专家，还需单独控制专家集合切换引起的输出差。

**原文定位**　Abstract on the sharp softmax Lipschitz constant across p-norms

### ARC-27

[Sample Complexity of Agnostic Multiclass Classification: Natarajan Dimension Strikes Back](https://arxiv.org/abs/2511.12659) · 2025 · 理论与方法背景 · 摘要

**研究内容**　作者给出同时涉及 Natarajan 维和 DS 维的多类分类样本复杂度界。

**差别与检验**　为逐输入选专家估算样本需求时，仍须刻画选择器的函数族以及选错专家的实际损失。

**原文定位**　Abstract on agnostic multiclass sample complexity

### ARC-28

[Schur-MI: Fast Mutual Information for Robotic Information Gathering](https://arxiv.org/abs/2602.12346) · 2026 · 理论与方法背景 · 段落

**研究内容**　Schur-MI 用舒尔补和跨步骤复用的中间量，加速高斯过程下机器人取证的互信息计算。

**差别与检验**　互信息得分较高的位置是否也更值得提前标记，还要看标记怎样改变下游行动和得分。

**原文定位**　Gaussian process mutual information via a Schur complement factorization

<a name="group-12"></a>

## 权威与机制辨认 (5)

### PS-A01

[Aaron Fisher, Cynthia Rudin and Francesca Dominici · All Models Are Wrong, but Many Are Useful](https://www.jmlr.org/papers/v20/18-760.html) · 2019 · 部分重合 · 摘要

**研究内容**　多个表现良好的模型可以依赖不同变量。作者在指定模型类里研究变量重要性的取值范围。这给“同答异路”提供统计参照。

**差别与检验**　在同样答对的模型之间交换标记，检验依赖不同变量能否转化为互补发现。

**原文定位**　JMLR 20(177), abstract

### PS-A02

[Mrinank Sharma et al. · Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · 2023 · 部分重合 · 摘要

**研究内容**　被测模型可能迎合用户意见。意见与事实证据需要分开操纵，才能判断一次改答的依据。

**差别与检验**　独立改变同伴表达的偏好与标记位置的证据质量，检验改答会跟随哪一个。

**原文定位**　arXiv 2310.13548, abstract

### PS-A03

[Philippe Laban et al. · Are You Sure? Challenging LLMs Leads to Performance Drops in the FlipFlop Experiment](https://arxiv.org/abs/2311.08596) · 2024 · 部分重合 · 摘要

**研究内容**　在论文的多轮分类实验中，单纯挑战就可能触发改答并降低平均准确率。应分开统计改对与改错。

**差别与检验**　比较无新增证据的质疑与附带位置的质疑，分别统计改对和改错并匹配总成本。

**原文定位**　arXiv 2311.08596v2, abstract

### PS-A05

[Junhyuk Choi et al. · Belief in Authority: Impact of Authority in Multi-Agent Evaluation Framework](https://arxiv.org/abs/2601.04790) · 2026 · 部分重合 · 摘要

**研究内容**　预印本报告角色带来的影响差异，还把权威角色自身的坚持与其他角色的顺从分开。其设置与固定原话只换署名的实验有别。

**差别与检验**　固定话语和位置只换发言者身份，再固定身份换位置，把角色顺从与线索收益分离。

**原文定位**　arXiv 2601.04790, abstract

### PS-A04

[Atticus Geiger et al. · Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability](https://www.jmlr.org/papers/v26/23-0058.html) · 2025 · 理论与方法背景 · 摘要

**研究内容**　作者给出用干预联系高低两层机制的框架。用于此处时，需要先写明抽象变量、允许改变的因素和预期保留的关系。

**差别与检验**　先规定抹去标记、交换位置、替换发言者分别应保持什么，再检验这些干预与机制解释是否相符。

**原文定位**　JMLR 26(83), abstract

<a name="group-13"></a>

## 主体、话语与知识生产 (12)

### LA-15

[Gérard Wajcman · The Hysteric’s Discourse](https://www.lacan.com/hystericdisc.htm) · 1982 · 理论与方法背景 · 段落

**研究内容**　瓦伊克曼讨论一个向权威提出的问题如何促使知识产生，同时保留未被这些知识说尽的部分。

**差别与检验**　要检验对话是否催生知识，需要先界定独立可核验的新结果。

**原文定位**　Opening discussion of questioning and the production of knowledge

### PS-L01

[Jacques Lacan · Le mythe individuel du névrosé](https://www.freud-lacan.com/documents-ged/le-mythe-individuel-du-nevrose-ou-poesie-et-verite-dans-la-nevrose/) · 1953 · 理论与方法背景 · 段落

**研究内容**　拉康把父辈的债务和婚姻选择与后来还债的情境并读。人物与物件换了，若干关系在变形后又出现。这是结构性个案阅读。

**差别与检验**　须事先规定关系怎样变换仍算同一结构，再在未见对话上检验标记能否揭示该关系。

**原文定位**　Rat Man discussion, double dette

### PS-L02

[Jacques Lacan · The Function and Field of Speech and Language in Psychoanalysis](https://web.english.upenn.edu/~cavitch/pdf-library/Lacan_Function_and_Field_of_Speech.pdf#page=23) · 1953 · 理论与方法背景 · 段落

**研究内容**　早期拉康把症状放入可被解读的言语和象征关系中。这里讨论症状怎样有意义，单靠常用词清单无法应用这一主张。

**差别与检验**　要检验同一句话在不同关系中的功能，应固定文字和位置、改变对话关系。

**原文定位**　Rome report, English translation, PDF pp. 23 and 30

### PS-L03

[Jacques Lacan · Le Séminaire III · Les psychoses · 21 March 1956](https://recherche-lacan.gnipl.fr/2013/08/07/liii-les-psychoses-1955-1956-lecon-du-21-mars-1956/) · 1956 · 理论与方法背景 · 段落

**研究内容**　主体可以通过自己所处的位置和行动维持一个尚未说出的问题。疑问句计数只触及字面形式。

**差别与检验**　在问题被说出前封存标记，并让独立评审判断后来形成的问题能否得到新解。

**原文定位**　21 March 1956, question secrète, question bâillonnée

### PS-L04

[Jacques Lacan · Le Séminaire III · Les psychoses · 11 April 1956](https://ecole-lacanienne.net/wp-content/uploads/2016/04/seminaire_seminario_transcription_ALI_1953_1957-1.pdf#page=1224) · 1956 · 理论与方法背景 · 段落

**研究内容**　在回顾癔症的例子时，拉康把问题放在一个意义仍成谜的能指周围。这里的难题涉及主体如何定位自己。

**差别与检验**　与同样生僻或难懂的词配对比较，排除标记仅被罕见用词吸引的解释。

**原文定位**　11 April 1956, the hysterical question, French transcript

### PS-L05

[Jacques Lacan · The Insistence of the Letter in the Unconscious](https://web.english.upenn.edu/~cavitch/pdf-library/Lacan_Insistence_of_the_Letter_in_the_Unconscious.pdf#page=26) · 1957 · 理论与方法背景 · 段落

**研究内容**　拉康以隐喻的替代机制解释分析意义上的症状，又把欲望沿能指链的转移联系到转喻。此处是理论转用，不能把修辞手法当病征。

**差别与检验**　先规定跨文本指代和相邻线索，再验证沿这些关系补读能否产出新证据。

**原文定位**　English translation, pp. 136–137

### PS-L06

[Jacques Lacan · Le Séminaire VI · Le désir et son interprétation](https://ecole-lacanienne.net/wp-content/uploads/2016/04/seminaire_seminario_transcription_ALI_1958_1963.pdf#page=299) · 1959 · 理论与方法背景 · 段落

**研究内容**　癔症一侧维持欲望的未满足，强迫一侧使欲望处于不可能的条件中。这是一组关于欲望位置的历史区分，不能按性别或动作频率给人分类。

**差别与检验**　对持续追问的行为解释应先区分任务根本无解和有解但暂未求出。

**原文定位**　Hamlet discussion, French transcript, PDF p. 299

### PS-L07

[Jacques Lacan · Seminar IX · Identification](https://lacanianworksexchange.net/wp-content/uploads/2023/06/19611115LacanIdentificationSeminarIXtranslatedintoEnglishbyBenHoosonDecember2022.pdf#page=186) · 1962 · 理论与方法背景 · 段落

**研究内容**　环面图让反复的要求和未计入的一圈同时可见。拉康还讨论欲望如何向他者的要求寻求认可。图式本身没有指定可估计的心理参数。

**差别与检验**　图式没有给对话指定坐标，须先确定哪些可观测行动能区分两种循环。

**原文定位**　14 March 1962, B. Hooson translation, PDF pp. 181 and 186

### PS-L08

[Adrian Johnston · Jacques Lacan](https://plato.stanford.edu/entries/lacan/) · 2026 · 理论与方法背景 · 二手

**研究内容**　需要在向人表达时进入他人能理解的规范，还会带出对回应和爱的要求。具体需要得到满足，欲望依然可能延续。 在幻想的图式中，小客体 a 指欲望之因。

**差别与检验**　欲望之因不能直接等同于被圈出的词，需分别检验位置、所指内容和对方回应怎样改变探索。

**原文定位**　Stanford Encyclopedia of Philosophy, §§2.4.1 and 2.4.3

### PS-L09

[Derek Hook · Revisiting the Master-Signifier, or, Mandela and Repression](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.02028/full) · 2016 · 理论与方法背景 · 二手

**研究内容**　主人能指能暂时固定意义，为一串主张提供权威根据。要考察它在特定话语中的作用。词频、注意力峰值和模型特定词元都不能独立认定它。

**差别与检验**　固定证据并分别替换署名与标记位置，检验行动来自权威线索还是该处的内容。

**原文定位**　Discussion of points of fixity and authority

### PS-L10

[Hub Zwart · Lacan’s Dialectics of Knowledge Production](https://link.springer.com/article/10.1007/s10699-022-09832-6) · 2022 · 理论与方法背景 · 二手

**研究内容**　在这套话语图中，分裂主体向处在权威位置的一方发问，可能促使知识产生。话语位置可以变换，不能据此给发问者作临床判断。

**差别与检验**　话语图中的知识产出仍须转成能被第三方核实的新命题，并与等预算无提示讨论比较。

**原文定位**　Online publication, discourse of the hysteric and four positions

### PS-L11

[Jacques Lacan, trans. Qin Wei and Huo Datong · 拉康访谈录 · Interview with Jacques Lacan](https://ptext.nju.edu.cn/info/1180/5598.htm) · 理论与方法背景 · 段落

**研究内容**　中文译文提供一个可直接读的入口。拉康把压抑联系到已在语言中表达的那段话语。请区分译者引介、采访者质疑和受访者的回答。

**差别与检验**　引用访谈作材料时要明确标记来自提问者、回答者还是译者，避免把编辑加工算成互动发现。

**原文定位**　Nanjing University, Chinese translation, opening exchange on repression and speech

<a name="group-14"></a>

## 语言、语用与对话 (7)

### PS-G05

[E. A. Schegloff, G. Jefferson and H. Sacks · The Preference for Self-Correction in the Organization of Repair in Conversation](https://www.cambridge.org/core/journals/language/article/preference-for-selfcorrection-in-the-organization-of-repair-in-conversation/5549B861FDE7180B75FA5C382821875E) · 1977 · 部分重合 · 摘要

**研究内容**　说、听、理解出问题时，交谈者可以发起修复。追问有普通会话功能。记录谁指出问题、谁完成修改，比只看重复更有用。

**差别与检验**　可标明谁发起修复和谁完成修复，但需另测被指出的位置是否提高独立判定的纠错率。

**原文定位**　Language 53, pp. 361–382, abstract

### PS-G01

[Roman Jakobson · Two Aspects of Language and Two Types of Aphasic Disturbances](https://web.mit.edu/morrishalle/pubworks/papers/1956_Jakobson_Halle_Fundamentals_of_Language.pdf#page=92) · 1956 · 理论与方法背景 · 段落

**研究内容**　选择替代依赖相似关系，组合依赖邻接关系。这使隐喻和转喻成为两种可分析的操作。原作讨论失语症，借用时要保留这条界限。

**差别与检验**　应分别改变标记处可替换的词和相邻语境，测哪一项影响接收者的下一步选择。

**原文定位**　Fundamentals of Language, Part II, §V

### PS-G02

[Émile Benveniste · Subjectivity in Language](https://web.vu.lt/flf/n.kersyte/files/2023/02/Benveniste-Emile_Subjectivity-in-Language.pdf#page=2) · 1958 · 理论与方法背景 · 段落

**研究内容**　“我”在一次发话中指向说话者。轮到对方说话，先前的“你”就可以成为“我”。这给出了对话位置的语言学基础。

**差别与检验**　交换发言者后须追踪“这里”实际指向的对象，才能比较标记是否被正确接收。

**原文定位**　English translation, pp. 224–225

### PS-G03

[Cahiers pour l’Analyse digital edition · Subject of the Enunciation / Subject of the Statement](https://cahiers.kingston.ac.uk/concepts/subject-of-the-statement-enunciation.html) · 理论与方法背景 · 二手

**研究内容**　陈述的内容、句中的主语、实际发话的行为和分析理论中的言说主体需要分层。代词能标出部分位置，不能直接揭示全部动机。

**差别与检验**　把句中主语、实际发话者与选择位置的人分别标注，避免把代词误当决策来源。

**原文定位**　Concept entry, opening distinction

### PS-G04

[Mitchell Green · Speech Acts](https://plato.stanford.edu/entries/speech-acts/) · 2020 · 理论与方法背景 · 规范和讲义

**研究内容**　一句话说了什么，与说这句话在做什么可以分开判断。同一句疑问可以询问信息、请求行动，或间接提出挑战。

**差别与检验**　固定位置与证据，改变发话是询问、建议还是命令，区分执行请求与采纳线索。

**原文定位**　Stanford Encyclopedia of Philosophy, §§2.1 and 3.4

### PS-G06

[Brynjar Halldorsson · “Please Help Me” · Excessive Reassurance Seeking as an Interpersonal Process in OCD and Health Anxiety](https://researchportal.bath.ac.uk/en/studentTheses/please-help-me-excessive-reassurance-seeking-as-an-interpersonal-/) · 2015 · 理论与方法背景 · 摘要

**研究内容**　这项研究把向人求保证与寻求支持分开考察。相似问句可以期待不同回应，需查说话者希望对方做什么。

**差别与检验**　在传递相同位置时分开记录请求确认、请求帮助和请求新证据三种交谈目标。

**原文定位**　University of Bath thesis, abstract, study 2

### PS-G07

[Shima Ghahari et al. · Pragmatic Competency and Obsessive-Compulsive Disorder](https://pubmed.ncbi.nlm.nih.gov/28013441/) · 2017 · 理论与方法背景 · 摘要

**研究内容**　一项对照研究发现部分沟通分项有差异，但没有发现语用识别与总体产出显著组差。未显著也不能当作精确等价。

**差别与检验**　临床组间比较没有操纵标记，若主张两种提示等效还须预先规定等效界限。

**原文定位**　Abstract, recognition and production

<a name="group-15"></a>

## 思想史与哲学 (13)

### PS-H01

[William Cullen · First Lines of the Practice of Physic](https://www.scielo.br/j/rlpf/a/PFKZw3RdBnvypTMdfRcgDVv/?lang=en) · 1785 · 理论与方法背景 · 段落

**研究内容**　库伦把原发病不伴发热、不能归于局部病变的感觉或运动异常列入一个广义神经疾病门类。这是十八世纪的分类，范围包括痉挛。

**差别与检验**　早期疾病分类没有涉及两人如何共享一个指向或核验新知识。

**原文定位**　Part II, §§1090–1092, reprinted in 2010

### PS-H02

[Pierre Janet · Les Névroses](https://fr.wikisource.org/wiki/Les_N%C3%A9vroses_%28Janet%29/Deuxi%C3%A8me_Partie/Chapitre_V) · 1909 · 理论与方法背景 · 段落

**研究内容**　雅内认为，神经症影响一项功能中仍在发展的部分，尤其妨碍人根据新的内外情境调整行动。已熟练的活动可以保留。

**差别与检验**　要检验位置提示是否帮助适应新情境，须把新任务与熟练任务分开测试。

**原文定位**　Deuxième partie, chapitre V, §4

### PS-H03

[Alfred Adler · Problems of Neurosis. A Book of Case-Histories](https://adler.school/archivo/adler/original/1929%20Problems%20of%20Neurosis) · 1929 · 理论与方法背景 · 段落

**研究内容**　阿德勒追问症状维持了哪种生活方式。在他的个案解释中，回避考验可以保护优越感、减轻失败的威胁。这种功能解释不说明当事人有意装病。

**差别与检验**　要区分绕开难题与找到捷径，须检验转向新位置后原任务能否更好完成。

**原文定位**　Ch. I, opening and final paragraphs, and ch. V on private logic

### PS-H04

[Daryl Sharp on C. G. Jung · Jung Lexicon](https://www.jungpage.org/learn/jung-lexicon) · 1991 · 理论与方法背景 · 二手

**研究内容**　据夏普整理，荣格从情结引起的人格内部冲突与分离理解神经症，也把某些症状解释为心理系统试图恢复平衡。尝试调节未必成功。

**差别与检验**　调节尝试只能提供解释视角，需单独比较同伴提示和自行纠正的结果。

**原文定位**　Entry on neurosis, citing Collected Works 17 §204 and 18 §§383, 389

### PS-H05

[Erich Fromm · The Psychology of Normalcy](https://fromm-online.org/wp-content/uploads/fromm-titles/1954a-eng.pdf#page=2) · 1954 · 理论与方法背景 · 段落

**研究内容**　弗洛姆区分社会共同塑造的局限和个体显露的神经症。群体接纳可能让局限不易察觉，普遍一致本身不足以判定健康。

**差别与检验**　成员一致可能保留共同错误，须用独立证据给共同答案判分。

**原文定位**　Dissent 1, pp. 140–142

### PS-H06

[Paul Tillich, via Boston University’s Paul Tillich Resources · The Courage to Be](https://people.bu.edu/wwildman/tillich/resources/review_tillich-paul_couragetobe.htm) · 1952 · 理论与方法背景 · 二手

**研究内容**　蒂利希把存在焦虑视为人生的基本处境。他用神经症描述一种应对方式，即为求安全，把自我肯定限制在少数固定条件之内。

**差别与检验**　把探索范围收窄也可能节约资源，须在相同预算下核对遗漏与发现。

**原文定位**　Review by JL of the 2000 edition, discussing pp. 68–69

### PS-H07

[Viktor E. Frankl · Man’s Search for Meaning](https://www.panarchy.org/frankl/meaning.html) · 1962 · 理论与方法背景 · 段落

**研究内容**　弗兰克尔把一类神经症联系到价值冲突和意义追寻受阻。他明确指出，有冲突、有痛苦或追问意义，本身都不足以判作疾病。

**差别与检验**　提问对参与者有意义与产出可复核的新命题需要各自的证据。

**原文定位**　Part II, Existential Frustration and Noögenic Neuroses, online excerpt

### PS-H08

[Georges Canguilhem · The Normal and the Pathological](https://www.ias-research.net/wp-content/uploads/2018/02/Canguilhem_Normal_Pathological.pdf#page=12) · 2009 · 理论与方法背景 · 段落

**研究内容**　康吉莱姆讨论人能否在环境改变时修订旧规范、建立新规范。这是审视健康与病理的一般哲学参照，未给出神经症的专门定义。

**差别与检验**　若提示促使参与者改变成功标准，应保留事先冻结的独立验收标准复核。

**原文定位**　Knowledge of Life, ch. 6, English edition, pp. 132–133

### PS-H09

[Ivan P. Pavlov · Conditioned Reflexes](https://psychclassics.yorku.ca/Pavlov/lecture17) · 1927 · 理论与方法背景 · 段落

**研究内容**　巴甫洛夫报告，一只犬在区分越来越相似的圆和椭圆时，先前学会的辨别反应也受损，并出现明显躁动。他称之为神经症。这是动物实验中的历史用语。

**差别与检验**　动物辨别实验没有同伴标记环节，位置提示实验应匹配刺激本身的辨别难度。

**原文定位**　Lecture XVII, pp. 290–292, Shenger-Krestovnikova’s experiment

### PS-H10

[Susan Mineka and John F. Kihlstrom · Unpredictable and Uncontrollable Events: A New Perspective on Experimental Neurosis](https://www.ocf.berkeley.edu/~jfkihlstrom/PDFs/1970s/1978/Mineka%26K_ExpNeurosis78.pdf#page=1) · 1978 · 理论与方法背景 · 段落

**研究内容**　两位作者重读动物实验，提出关键事件变得不可预测或不可控制的解释，特别区分从来不能预测与原本能预测、后来失去预测能力。这是竞争性假说。

**差别与检验**　将一直无效的标记与先可靠后失效的标记分组，检验既往互动史的影响。

**原文定位**　Journal of Abnormal Psychology 87, pp. 256, 261–263

### PS-P01

[Michel Foucault · Maladie mentale et personnalité](https://philosophie.universite.tours/documents/1954_Michel_Foucault.pdf#page=46) · 1954 · 理论与方法背景 · 段落

**研究内容**　早期福柯把某些退行现象放回儿童教育与成人生活条件的断裂中讨论。这是对特定解释的历史追问，不能覆盖所有神经症。

**差别与检验**　若训练时和评估时的交流规则不同，须先隔离规则改变本身的效果。

**原文定位**　First edition, pp. 84–85, specifically regression

### PS-P02

[Jean-Paul Sartre · Jean-Paul Sartre répond](https://www.pileface.com/sollers/IMG/pdf/Sartre_repond_in_Arc.pdf#page=3) · 1966 · 理论与方法背景 · 段落

**研究内容**　萨特承认神经症结构可以先于反思的主体形成。他接着追问，分析者和来访者能否在移情关系中共同造出新的处境。

**差别与检验**　可用真实互动与等长的预录对话比较，检验相互回应是否带来可复核的新结果。

**原文定位**　L’Arc 30, La psychanalyse et la notion de sujet, transcript pp. 3–4

### PS-P03

[Slavoj Žižek · The Parallax View](https://www.lacan.com/zizparallax.htm) · 2006 · 理论与方法背景 · 段落

**研究内容**　齐泽克追问观察位置变化与对象呈现之间的内在关系。这里借它追问视角的作用。两条算法得到同一答案远不足以确证其本体论。

**差别与检验**　先改变观察位置并固定可用证据，再检验两种视角能否互补查错。

**原文定位**　Excerpt on subject, object and parallax

<a name="group-16"></a>

## 精神分析与分类 (14)

### PS-C01

[American Psychological Association · APA Dictionary of Psychology · neurosis](https://dictionary.apa.org/neurosis) · 2018 · 理论与方法背景 · 规范和讲义

**研究内容**　词典沿用一个历史大类，涉及显著焦虑或其他痛苦体验，并介绍精神分析的冲突解释。两者分属描述和解释两个层次。

**差别与检验**　历史词目没有定义如何比较收到位置提示前后的行动。

**原文定位**　Entry, updated 19 April

### PS-C02

[American Psychological Association · APA Dictionary of Psychology · neuroticism](https://dictionary.apa.org/neuroticism) · 2018 · 理论与方法背景 · 规范和讲义

**研究内容**　大五人格里的神经质是一个连续的特质维度。量表分数不等于神经症的诊断或拉康的结构。

**差别与检验**　特质量表无法替代逐次记录谁标记了哪里、接收者随后查了什么。

**原文定位**　Entry, sense 3

### PS-C03

[World Health Organization · ICD-11 Reference Guide](https://icdcdn.who.int/icd11referenceguide/en-2025-01/refguide.pdf#page=430) · 2025 · 理论与方法背景 · 规范和讲义

**研究内容**　旧版 F40–F48 是含多个疾病的章内分组。跨版本比较应查分组和具体条目，不能直接拿历史大类当单一疾病。

**差别与检验**　跨版分类只帮助统一用词，互动实验仍须独立规定行动和结果的计量单位。

**原文定位**　§3.15, Table 1, ICD-10 F40–F48, printed p. 428

### PS-C04

[World Health Organization · Clinical Descriptions and Diagnostic Requirements for ICD-11 Mental, Behavioural and Neurodevelopmental Disorders](https://www.who.int/publications/i/item/9789240077263) · 2024 · 理论与方法背景 · 规范和讲义

**研究内容**　现行分类分别列出焦虑或恐惧相关障碍、强迫及相关障碍等。旧称强迫性神经症与今天的强迫症要逐项比较。

**差别与检验**　诊断要求用于临床分类，无法给模型的一次追问评定发现价值。

**原文定位**　CDDR, groupings for anxiety or fear-related disorders and obsessive-compulsive or related disorders

### PS-C05

[W. Schneider et al. · Operationalized Psychodynamic Diagnosis in Planning and Evaluating the Psychotherapeutic Process](https://pubmed.ncbi.nlm.nih.gov/18985302/) · 2008 · 理论与方法背景 · 摘要

**研究内容**　这版操作化精神动力学诊断将患病体验与治疗条件、人际关系、冲突、结构和症状分轴描述。观察到症状并未测完其他四轴。

**差别与检验**　可借鉴分轴记录思路，把发话、行为改变和独立核验结果分开编码。

**原文定位**　Abstract, five axes of OPD

### PS-C06

[S. Doering et al. · Reliability and Validity of the German Version of the Structured Interview of Personality Organization (STIPO)](https://link.springer.com/article/10.1186/1471-244X-13-210) · 2013 · 理论与方法背景 · 段落

**研究内容**　在克恩伯格的框架中，神经症水平指人格组织层次。该访谈考察认同、客体关系、防御与现实检验等多项表现，不能从某个口头习惯直接赋级。

**差别与检验**　若要给对话角色编码，须另测标注者一致性，不能沿用临床访谈的信效度。

**原文定位**　Background and seven dimensions of the interview

### PS-F01

[Sigmund Freud · The Neuro-Psychoses of Defence](https://www.lutecium.org/ftp/Freud/pdf/1894_the_neuro_psychoses_of_defence.pdf#page=3) · 1894 · 理论与方法背景 · 段落

**研究内容**　早期防御理论从难以相容的表象出发，讨论表象和情感如何分离或转向。这里解释的是几类不同症状的形成。

**差别与检验**　仅凭表述发生转移不能推断行动转移，须记录接收者实际调取的材料。

**原文定位**　Part I, incompatible ideas and conversion

### PS-F02

[Sigmund Freud · Notes Upon a Case of Obsessional Neurosis](https://s3.amazonaws.com/arena-attachments/423697/5e2a3fb2d5db79593e4ec15448c36cc4.pdf#page=2210) · 1909 · 理论与方法背景 · 段落

**研究内容**　在“鼠人”个案的理论讨论中，弗洛伊德把爱恨冲突、怀疑和强迫联系起来。怀疑可以扩展到已经办完的事。个案解释不能确立普遍因果。

**差别与检验**　在同一问题上重新核查时，要区分已读材料与带来新信息的证据。

**原文定位**　Part II, doubt, memory and ambivalence

### PS-F03

[Sigmund Freud · Remembering, Repeating and Working-Through](https://marcuse.faculty.history.ucsb.edu/classes/201/articles/1914FreudRemembering.pdf#page=3) · 1914 · 理论与方法背景 · 段落

**研究内容**　过去的关系可以在当下行动中重新演出，即使当事人没有把它讲成回忆。应分开记录相似的词与重演的关系。

**差别与检验**　替换说法并互换角色，检验重复的是词句、分工还是下一步动作。

**原文定位**　Acting out, resistance and transference

### PS-F04

[Sigmund Freud · Neurosis and Psychosis](https://lutecium.org/ftp/Freud/pdf/1924_neurosis_and_psychosis.pdf#page=1) · 1924 · 理论与方法背景 · 段落

**研究内容**　在移情神经症的理论里，自我抵御本我的冲动，被压抑的内容借替代形式回来，症状体现双方的妥协。文末另区分自恋性神经症。

**差别与检验**　妥协形成是理论解释，两个行动折中后是否创造新知识仍靠独立核验。

**原文定位**　Opening argument on transference neuroses and concluding distinctions

### PS-F05

[Sigmund Freud · The Loss of Reality in Neurosis and Psychosis](https://www.lutecium.org/ftp/Freud/pdf/1924_the_loss_of_reality_in_neurosis_and_psychosis.pdf#page=1) · 1924 · 理论与方法背景 · 段落

**研究内容**　同年续文把最初的压抑与其后果分开。神经症也可能回避部分现实，简单按是否接触现实二分会漏掉这个变化。

**差别与检验**　须分别记录首次忽略证据与后来拒绝改答，才能定位提示在哪一步起作用。

**原文定位**　Opening two-step account

### PS-F06

[Sigmund Freud · Negation](https://www.lutecium.org/ftp/Freud/pdf/1925_negation.pdf#page=1) · 1925 · 理论与方法背景 · 段落

**研究内容**　否定句能让一种表象进入言说，同时让说话者拒绝认领它。这种分析解释不能用作“听到否定就反过来读”的规则。

**差别与检验**　让相同位置分别伴随肯定、否定和中性措辞，排除语气本身改变行动。

**原文定位**　Opening examples and intellectual acceptance

### PS-F07

[Sigmund Freud · Inhibitions, Symptoms and Anxiety](https://www.lutecium.org/ftp/Freud/pdf/1926_inhibitions_symptoms_and_anxiety.pdf#page=3) · 1926 · 理论与方法背景 · 段落

**研究内容**　抑制指自我功能受到限制。症状在这套理论里承载受阻满足的替代形式。停止行动与形成替代行动要分开解释。

**差别与检验**　标记后停止原行动可能意味着结束或改道，要追踪剩余预算用在哪里。

**原文定位**　End of chapter I and opening of II

### PS-F08

[Karen Horney · The Neurotic Personality of Our Time](https://api.pageplace.de/preview/DT0400.9781136341571_A23829140/preview-9781136341571_A23829140.pdf#page=29) · 1937 · 理论与方法背景 · 段落

**研究内容**　霍妮把恐惧、防御和冲突倾向之间的妥协放在同一幅图里，并要求参照当事人的文化环境。她把这一段称为描述，保留了定义的限度。

**差别与检验**　跨社群比较时应检验参与者对同一标记是否已有不同的惯常解释。

**原文定位**　Chapter 1, pp. 28–29

<a name="group-17"></a>

## 计算模型与行为证据 (11)

### PS-E04

[Daniel J. Burns et al. · Evidence for Proactive Interference Effects in Repetitive Checking Tasks](https://pubmed.ncbi.nlm.nih.gov/40415718/) · 2025 · 部分重合 · 摘要

**研究内容**　虚拟冰箱任务中，末次给出类别线索后，跨试次的下降消失。实验三中同一试次内核查反而改善表现。这支持旧记忆干扰的竞争解释。

**差别与检验**　类别提示可能只帮助排除旧记忆，须与同样能区分试次的位置提示比较，另验是否发现新证据。

**原文定位**　Abstract, experiments 2 and 3

### PS-M01

[Kenneth Mark Colby and John P. Gilbert · Programming a Computer Model of Neurosis](https://www.sciencedirect.com/science/article/abs/pii/0022249664900124) · 1964 · 理论与方法背景 · 摘要

**研究内容**　作者以数据结构和处理程序模拟当时所谓神经症患者的某些言语与非言语表现。输出相似和机制相同是两项独立主张。

**差别与检验**　比较真实标记与按相同频率输出位置的模拟器，判断相似输出是否带来相同后续收益。

**原文定位**　Journal of Mathematical Psychology 1(2), pp. 405–417, abstract (authors also listed by Stanford CASBS)

### PS-M02

[Kenneth Mark Colby · Experimental Treatment of Neurotic Computer Programs](https://jamanetwork.com/journals/jamapsychiatry/article-abstract/488504) · 1964 · 理论与方法背景 · 段落

**研究内容**　同期另一篇文章把心理治疗的计算机模拟作为研究问题。此条仅核对公开引言，不据标题推断模型机制或任何疗效。

**差别与检验**　公开引言不足以重建提示和反馈过程，不能据此认定实验测过位置交流。

**原文定位**　Archives of General Psychiatry 10, pp. 220–227, opening excerpt

### PS-M03

[Roger K. Pitman · A Cybernetic Model of Obsessive-Compulsive Psychopathology](https://pubmed.ncbi.nlm.nih.gov/3608467/) · 1987 · 理论与方法背景 · 摘要

**研究内容**　控制论假说把某些强迫现象解释为行动后误差信号仍然居高不下。目标冲突、比较环节与注意等因素可能给出相似表现。

**差别与检验**　保持实际答题误差不变，分别操纵报错信号与位置提示，检查哪一种触发复查。

**原文定位**　Abstract, comparator and persistent error

### PS-M04

[Patrick Connolly · Expected Free Energy Formalizes Conflict Underlying Defense in Freudian Psychoanalysis](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01264/full) · 2018 · 理论与方法背景 · 段落

**研究内容**　相斥行动的预期自由能接近时，模型可能面临冲突。改变先验的相对精度可以长期偏向一边。作者将这种变化类比于防御。

**差别与检验**　应把行动先验偏好与提示包含的新证据分别改变，避免把原有偏好算成伙伴贡献。

**原文定位**　Frontiers in Psychology 9, 1264, conflict and changes in prior precision

### PS-M05

[Isaac Fradkin et al. · Searching for an Anchor in an Unpredictable World](https://openscholar.huji.ac.il/sites/default/files/itzik-fradkin/files/a_bayesian_model_of_ocd_-_postprint.pdf#page=40) · 2020 · 理论与方法背景 · 段落

**研究内容**　模型把“刚才的状态现在是否还成立”写进主观转移矩阵。对状态延续性信心不足可以增加核查倾向，具体行动还取决于观察和代价。

**差别与检验**　比较环境稳定与变化两种条件下同一提示的效果，并为每次重新核查计费。

**原文定位**　Psychological Review 127, context transition matrix, postprint PDF p. 40

### PS-M06

[Isaac Fradkin et al. · Doubting What You Already Know](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1007634) · 2020 · 理论与方法背景 · 段落

**研究内容**　一般人群样本中，较高强迫症状与估计的转移不确定性相关。该任务没有给出固执沿用旧策略的证据。这里是相关性。

**差别与检验**　个体间相关性无法识别沟通作用，须在同一任务中随机保留或打乱同伴标记。

**原文定位**　PLOS Computational Biology, reversal learning, sample and results

### PS-M07

[Allen Hatcher · Algebraic Topology](https://math.uchicago.edu/~farb/algtop2023/Hatcher.pdf#page=22) · 2002 · 理论与方法背景 · 段落

**研究内容**　环面闭路有两个独立整数绕数。这支撑下文的投影反例。把其中一维赋予心理意义还需要独立论证。

**差别与检验**　投影反例只给出一种信息损失的可能，还须说明多记录哪项行动能区分候选路径。

**原文定位**　Chapter 1, product spaces and the two windings of a torus

### PS-E01

[Marcel van den Hout and Merel Kindt · Repeated Checking Causes Memory Distrust](https://pubmed.ncbi.nlm.nih.gov/12600401/) · 2003 · 理论与方法背景 · 摘要

**研究内容**　作者提出熟悉感增加、感知细节减少和回忆鲜明度下降可以串起核查与记忆信任下降。后续研究质疑哪个操作真正起作用。

**差别与检验**　固定核查次数，比较同伴标记和自行复查对信心与正确率的不同影响。

**原文定位**　Abstract, proposed role of familiarity and vividness

### PS-E02

[Daniel J. Burns et al. · Not All Checking Decreases Memory Confidence](https://pubmed.ncbi.nlm.nih.gov/32470684/) · 2020 · 理论与方法背景 · 摘要

**研究内容**　虚拟炉灶任务中，去掉核查环节仍可见跨试次的信心下降。只增加单次试验内的核查次数并未造成这种下降。

**差别与检验**　将一次交谈内的重复提示和跨任务的累积影响分开，避免误判提示的即时效果。

**原文定位**　Five experiments, abstract

### PS-E03

[Javad Abbasi Jondani et al. · Memory Confidence and Memory Accuracy Deterioration Following Repeated Checking](https://pubmed.ncbi.nlm.nih.gov/37001246/) · 2023 · 理论与方法背景 · 摘要

**研究内容**　29 项研究的合并结果中，记忆信心下降大于准确度下降。作者报告异质性、发表偏倚迹象和从模拟样本外推的限制。

**差别与检验**　分别报告主观确信和独立判分结果，检验信心变化是否掩盖无效甚至错误的行动。

**原文定位**　Systematic review and meta-analysis, results and limitations
