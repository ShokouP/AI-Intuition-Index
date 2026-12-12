# 研究索引 · Prior work

[总索引](../INDEX.md) · [English](SOURCES.en.md) · [大问题专区](../BIG_QUESTIONS/README.md) · [检索式](SEARCH_LOG.md) · [双语 CSV](sources.csv)

收录 63 份来源。N 组是为“问题形成之前”追加的 17 份，I、D、C、TR、R 保留原有 46 个检索编号。旧表中 Transformer 组的 T 前缀改为 TR，避免与大问题编号混淆。下面的标题允许简写，链接指向原始来源。

另见[神经症的定义与模型](NEUROSIS.zh-CN.md)。该专题的 [61 条双语阅读记录](neurosis-sources.csv)单独编号，重点区分话语位置、计算模型与可检验的行为。

**证据口径**　“摘要”表示仅按作者摘要定位相邻方向。其余按所列定理、公式、方法或结果段核对，不表示全文复审或独立复现。预印本可能修订。同组工作不能计作独立验证。未检出某种组合不构成优先权证明。

**Reading guide**　N covers problem formation, discovery and anticipation. I covers information, D decisions, C query complexity, TR Transformer mechanisms, and R repair. “摘要” denotes abstract-level screening. IDs in this table are bibliographic. Question IDs appear in [Big Questions](../BIG_QUESTIONS/README.en.md).

## 从人工好奇心到自主发现

| 编号 | 来源 | 阅读范围与关联问题 | 已有工作的边界 |
|---|---|---|---|
| N1 | [Computational Theories of Curiosity-Driven Learning](https://arxiv.org/abs/1802.10546) | 摘要 · T0 T5 | 综述内在动机与自主探索。好奇心本身已有长期研究。 |
| N2 | [Reward-Free Exploration for Reinforcement Learning](https://arxiv.org/abs/2002.02794) | 摘要 · T0 T3 | 先收集轨迹，再给奖励函数。后期给定目标与自行形成问题需分开。 |
| N3 | [Autonomous Question Formation for Large Language Model-Driven AI Systems](https://arxiv.org/abs/2602.01556) | 摘要 · T0 T5 | 将问题形成放在任务选择和执行之前。使用内部、环境和其他智能体的信号。 |
| N4 | [Evaluating LLM on Curiosity-Driven Questioning](https://arxiv.org/abs/2409.17172) | 摘要 · T5 | 从科学陈述生成问题并评估问题质量。评价提问与核查后续发现分开。 |
| N5 | [Absolute Zero](https://arxiv.org/abs/2505.03335) | 摘要 · T1 T5 | 自拟可运行的任务、解决任务并以代码执行器核验。自拟任务加可验证反馈已有实例。 |
| N6 | [AutoDiscovery](https://arxiv.org/abs/2507.00310) | 摘要 · T0 T5 | 以实验前后信念变化的贝叶斯惊异度选择探索方向。惊异度是值得比较的基线。 |
| N7 | [Learning Interestingness in Automated Mathematical Theory Formation](https://arxiv.org/abs/2511.14778) | 摘要 · T0 T5 | FERMAT 中学习数学对象的趣味性，检验对自动理论探索的影响。 |
| N8 | [What makes a theorem interesting?](https://arxiv.org/abs/2611.02905) | 摘要 · T0 T5 | 使用数学家挑选定理的行为研究什么特征预示一个结果值得保留。人类偏好和干预后的发现增益是两类量。 |
| N9 | [Can LLMs Generate Novel Research Ideas?](https://arxiv.org/abs/2409.04109) | 摘要 · T5 | 专家与机器生成研究想法，采用盲评。主观新颖性与后续可核验性分开记录。 |
| N10 | [Re-Search](https://arxiv.org/abs/2611.14487) | 摘要 · T5 | 给定论文问题后，通过提问和反馈尝试重建原论文的核心想法。 |
| N11 | [Sampling Is Not Curiosity](https://arxiv.org/abs/2611.10501) | 摘要 · T0 T5 | 提出预测改进和在线调查的要求。按观点文献看待，不能作为唯一的好奇心定义。 |
| N12 | [Learning How Hard to Think](https://arxiv.org/abs/2410.04707) | 摘要 · T1 T2 | 给定输入与计算预算，预测不同计算量的收益，再决定分配。 |
| N13 | [Nice Fold or Hero Call](https://arxiv.org/abs/2605.11625) | 摘要 · T1 T2 | 区分任务难度和推理计算的预期回报。难题可能不值得继续投入。 |
| N14 | [What Gets Lost in a Handoff?](https://arxiv.org/abs/2612.16320) | 摘要 · T0 T4 | 比较任务定制摘要与通用摘要对当前及未知后续问题的影响。 |
| N15 | [How Query Visibility Changes KV-Cache Compression Rankings](https://arxiv.org/abs/2607.11942) | 摘要 · T0 T2 | 在匹配预算下核对压缩时能否看见问题对排序的影响。 |
| N16 | [Attic-KV](https://arxiv.org/abs/2610.12133) | 摘要 · T0 T3 | 使用预演式问答估计未来可能读取的内容，预先选择缓存。 |
| N17 | [Autonomous Scientific Discovery via Iterative Meta-Reflection](https://arxiv.org/abs/2607.01131) | 摘要 · T0 T5 | DiscoPER 在没有具体预设研究问题时探索数据、执行代码并检验统计结果。与开放式发现直接相关。 |

## 信息、观察与可用性

| 编号 | 原文 | 定位 | 对选题的限制 |
|---|---|---|---|
| I1 | [Blackwell 比较实验定理](https://tamuz.caltech.edu/teaching/info.pdf#page=3) | 讲义定理 3.1 | 在共同的可行决策问题里，较丰富信号若可模拟另一信号，可忽略增量并保底。不能由此假定模拟免费或期限相同。 |
| I2 | [Jiao 等 · 侧信息与对数损失](https://arxiv.org/pdf/1403.4679#page=2) | 定理 1、推论 1 | 最优对数损失的下降对应互信息。有基线时取条件版本。文中唯一性还需数据处理公理与字母表大小条件。准确率不享有这个等式。 |
| I3 | [Xu 等 · Usable Information](https://arxiv.org/pdf/2002.10689#page=4) | §3.2 | 计算能力受限时，处理可提高读出能利用的信息。换了探针函数族，数值也会变。 |
| I4 | [Hewitt 等 · Conditional Probing](https://arxiv.org/pdf/2109.09234#page=2) | 方法 | 在原有特征上再加表示，衡量额外可用性。预测得准与采取该动作有效要分开。 |
| I5 | [Permuter 与 Weissman · Side Information Vending Machine](https://arxiv.org/pdf/0904.2311#page=4) | 定理 1–2 | 观察信息要花成本，动作在消息到达前后可有不同价值。结论依赖源模型与渐近标准。 |
| I6 | [块内记忆与可因果控制的侧信息](https://arxiv.org/pdf/1301.0926#page=4) | 命题 1 | 编码树允许根据已见结果改变块内取证。自适应观察可以按结果分支。 |
| I7 | [Asnani 与 Weissman · Limited Lookahead](https://arxiv.org/pdf/1105.5755#page=17) | §VII | 有限前视、取证成本和实时决策已有刻画。真实提前看到未来符号，与根据当前残差猜未来需求有不同信息集。 |

## 序贯决策、付费思考与识别

| 编号 | 原文 | 定位 | 对选题的限制 |
|---|---|---|---|
| D1 | [Krause 与 Guestrin · Optimal Value of Information](https://las.inf.ethz.ch/files/krause05optimal.pdf#page=4) | 定理 2、推论 5 | 区分一次定好观测和按结果继续取证。链图与局部回报可动态规划，更一般离散多树上的条件计划已很难。 |
| D2 | [Hay 等 · Selecting Computations](https://aima.cs.berkeley.edu/~russell/papers/uai12-meta.pdf#page=4) | 定理 4–5 | 把内部计算当成付费行动。固定单价的模型中，最优期望计算数受完全信息价值除以单价约束。需检查计算是否还直接改变可用的解。 |
| D3 | [Golovin 与 Krause · Adaptive Submodularity](https://arxiv.org/pdf/1003.3967#page=11) | 定义 3、定理 5 | 等成本、适应性单调与适应性次模等条件下有贪心近似保证。新线索使下次读取更值钱时，条件可能失效。 |
| D4 | [Jarrett 等 · Inverse Active Sensing](https://proceedings.mlr.press/v119/jarrett20a/jarrett20a.pdf) | 命题 1–5 | 带随机截止时间的取证、继续与停止。真实硬件拥塞与 Transformer 计算图要另给模型。 |
| D5 | [Tian 与 Pearl · Probabilities of Causation](https://ftp.cs.ucla.edu/pub/stat_ser/R271-A.pdf#page=15) | 式 23 | 两组边缘正确率只约束单向翻转率的区间。同题配对还要约定如何共享外部随机数。 |
| D6 | [Khan 等 · Off-policy Evaluation Beyond Overlap](https://faculty.washington.edu/msaveski/assets/publications/2024_ope_lipschitz/paper.pdf#page=5) | 定理 4.5 | 单步、一定平滑性条件下，未覆盖动作可获部分识别界。多步自生成轨迹不能从原生终值直接还原。 |

## 轮数、预处理和 Transformer 下界

| 编号 | 原文 | 定位 | 对选题的限制 |
|---|---|---|---|
| C1 | [Canonne 与 Gur · Adaptivity Hierarchy](https://arxiv.org/pdf/1702.05678#page=11) | 引理 4.4 | 部分指针问题即使允许随机化和线性查询，少一轮仍要付代价。必须保留原来的查询类别。 |
| C2 | [An Exact Rounds-versus-Queries Trade-off for Pointer Chasing](https://arxiv.org/pdf/2510.08577v5#page=7) | v5 定理 4.1 | k 张独立原始表、每张 m≥2 个位置、确定性最坏情况、1≤d≤k 轮，逐格查询数恰为 (k−d)m+d。只据 v5。无免费学习键。 |
| C3 | [Query-with-Sketch](https://arxiv.org/pdf/2609.18024#page=13) | 定义 2.1、引理 2.5 | 允许先给输入摘要再自适应询问。需控制摘要之后剩下的困难度。其具体应用不能直接移植到任意检索任务。 |
| C4 | [Pre-Query Retention](https://arxiv.org/pdf/2610.25098#page=7) | 定理 5 | 先写摘要、后给查询、再读有限个原始字。在覆盖全部布尔查询等强条件下有精确保留界。自然语言提问的类小得多。 |
| C5 | [Transformer 的序贯复合下界](https://arxiv.org/pdf/2412.02975#page=2) | 定理 1.1、推论 1.2 | 为特定函数复合任务给出因果 Transformer 深度与规模分离。层数与原始查询轮数不能随意等同。 |
| C6 | [How Much Cache Does Reasoning Need?](https://arxiv.org/pdf/2604.17935#page=7) | 定理 3.8–3.9 | 均匀置换上，预先固定与受局部性限制的动态缓存，整链命中概率可强烈分离。指标是整链命中。 |
| C7 | [Expressivity Gains and Frozen-KV Bottlenecks](https://arxiv.org/pdf/2612.12433#page=6) | 定理 4–5 | 双向指针任务、有限精度、未上下文化输入缓存及特定分区带宽条件下，冻结至少 k 轮，可更新构造用 ⌈log₂(k+1)⌉ 轮。可更新端会并行改写多个位置。不能直接推出真实预填缓存的等费优势。 |

## Transformer 中的检索与反馈

| 编号 | 原文 | 定位 | 对选题的限制 |
|---|---|---|---|
| TR1 | [MiniMax Sparse Attention 2](https://arxiv.org/pdf/2612.07395#page=15) | §3.3、表 5 | 目标层可用前两层的 MoE 前残差选择历史块。表 5 的无适配消融与训练后要分读。选上下文块与选专家不同。 |
| TR2 | [MFlashKV](https://arxiv.org/pdf/2612.09588#page=12) | 图 7、§5 | 训练后目标层直接消费提前选出的 Top-k。该工作与 T1 属同一路线，不计作独立架构复现。 |
| TR3 | [EarlySelectKV](https://arxiv.org/abs/2611.01715) | 摘要 | 较早状态给出代理查询，目标层用真实查询算注意力。把早选和晚算拆开已有先例。 |
| TR4 | [Janus](https://arxiv.org/pdf/2609.36938#page=6) | 预取路径 | 提前预测，目标层再准确选并补齐缺块。补齐发生在消费前，适合做保持语义的速度基线。 |
| TR5 | [Predict, Reuse, and Repair](https://arxiv.org/abs/2606.30389) | 摘要 | 选择尚在进行时推测计算，得知真集合再合并遗漏块。当前头内修正与改写已提交的后续状态要分开。 |
| TR6 | [ForesightKV](https://arxiv.org/abs/2602.03203) | 摘要 | 用未来注意力制作训练标签。测的是保留优先级，未来量不可直接放进在线输入。 |
| TR7 | [Learning What Matters](https://arxiv.org/abs/2607.21692) | 摘要 | 以掩蔽对答案的影响检查因果证据集，检验注意力标签的局限。单纯主张注意力不等于证据已经太宽。 |
| TR8 | [Cross-Loop Query Handoff](https://arxiv.org/pdf/2610.34639#page=1) | 摘要、干预设计 | 后轮查询可重定向两跳检索。自然问题的救回效果较小，且仅在所测较大模型复现。事后移植查询是机制诊断。 |
| TR9 | [EchoKV](https://arxiv.org/pdf/2611.05903#page=2) | 反馈设计 | 保留窗口影响后续查询生成，查询反馈再修改保留集合。只说会根据新线索纠正检索已撞题。 |
| TR10 | [Draft-Guided Eviction](https://arxiv.org/abs/2609.33334) | 摘要 | 先用全缓存拟出两个词元再决定淘汰。恢复注意力质量也未必恢复任务分数。 |
| TR11 | [DeferKV](https://arxiv.org/abs/2610.06286) | 摘要 | 把淘汰推迟到第一次真实解码。新方法须与可行的最迟决定比较。 |

## 补偿、状态修复与风险

| 编号 | 原文 | 定位 | 对选题的限制 |
|---|---|---|---|
| R1 | [CompKV](https://arxiv.org/pdf/2609.26300#page=17) | 式 4、附录 A.5 式 34–35 | 同样多精读块，补偿算子不同可改变最优保留集合。目标是注意力分布的局部 KL。 |
| R2 | [Where Should a KV-Cache Repair Budget Go?](https://arxiv.org/pdf/2611.06397#page=5) | 七组对照 | 复用非前缀块时，依当前缓存重算目标块，七组均胜过植入完整前向的目标 KV，四组通过 Holm 校正。不能据此推出任一迟到证据都要回放。 |
| R3 | [Sparse Attention with Entropy-Triggered KV Refresh](https://arxiv.org/pdf/2611.38285#page=2) | SparseRepairer | 按当前熵触发全历史稠密刷新，区分修复积累误差与只改当前注意力。强晚决策对照。 |
| R4 | [Exact Record Omission in Delta Attention](https://arxiv.org/pdf/2609.06872#page=4) | 定理 1 | 精确算术下，边界差异传输恰成立当且仅当后续新增偏差的累积项抵消。判条件需要两轨迹中的量。 |
| R5 | [Budgeted KV-Cache Repair for Evolving Contexts](https://arxiv.org/abs/2610.17338) | 摘要 | 删除上下文片段后，既存 KV 仍含其影响，在有限重算额度下修复。要固定本题的原始文本和干预时刻。 |
| R6 | [PatchKV](https://arxiv.org/abs/2609.26219) | 摘要 | 中部编辑后局部重算并处理远处受影响块。仅用“原文相同但历史不同”不足以主张新颖。 |
| R7 | [Tail-Replay](https://arxiv.org/pdf/2608.30310#page=1) | 方法 | 少量近期记录可近似重建混合模型递推态。短回放本身已有工程先例。 |
| R8 | [SuffixReplay](https://arxiv.org/abs/2609.33477) | 摘要 | 利用衰减近似恢复任意受支持页面边界的状态。是反驳“必须提前存全态”的便宜替代。 |
| R9 | [HiState](https://arxiv.org/abs/2610.41508) | 摘要 | 按层级管理混合模型检查点，动态调节间距与淘汰。只做检查点位置优化新意不足。 |
| R10 | [KVLearn](https://arxiv.org/pdf/2610.28637#page=6) | §4.3、式 10 | 保留决策已考虑重算、传输、存储。服务端复用效用和任务正确率分开。 |
| R11 | [Behavior-Preserving KV Cache Compression](https://arxiv.org/abs/2610.06479) | 摘要 | 用预测输出分布变化评估候选淘汰。应作为强局部估计量。 |
| R12 | [Risk-Controlled KV-Cache Eviction](https://arxiv.org/abs/2609.27981) | 摘要 | 控制相对完整缓存的显著效用退化频率。总体认证和读取前逐题决定用途不同。 |
| R13 | [Error Certificates for KV-Cache Eviction](https://arxiv.org/abs/2607.21475) | 摘要 | 以已知概率随机保留尾项，估计逐步淘汰误差。终局分支切换仍需论证。 |
| R14 | [Fast to Start, Slow to Finish](https://arxiv.org/abs/2611.41720) | 摘要 | 对位置无关缓存以完整轨迹回放诊断推理损害。首词延迟不足以反映完成请求的代价。 |
| R15 | [How to use and interpret activation patching](https://arxiv.org/abs/2404.15255) | 教程摘要 | 机制干预需明确定义破坏、恢复和评分。移植所得的改善不足以说明在线可达到。 |
