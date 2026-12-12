# 检索记录 · Search log

[总索引 · Index](../INDEX.md) · [逐篇查重 · Related work](SOURCES.md)

2026-12-12 · 定向检索。保留原有 35 条 Transformer 检索和 9 条关于自主提问、科学发现及预测价值的扩展检索。包含论文全文与摘要、作者和会议网站、arXiv 预印本。下列检索式供复查，搜索排序会变化。结果按议题筛选，无法覆盖全部数据库。

The targeted search on 12 December 2026 covered 35 Transformer queries and 9 further queries on autonomous inquiry, scientific discovery and predicting value. Sources included full papers, abstracts, author and conference sites, and arXiv preprints. Topic-based screening limits coverage. Rankings can change as indexes evolve.

## 筛选办法 · Screening method

- 先按“信息何时可见、可付费采取什么动作、代价算在哪里、终点测什么”比较。能通过替换符号得到同一结论的，按已有贡献处理。
- 同一预印本按 arXiv 编号去重。优先核对关键假设、定理、反例和图表。只读到摘要的相邻工作只作碰撞预警。预印本结论按其作者报告记录，未经本项目独立复现。
- 保留最接近的反方，包括能让早期控制器失去意义的延后选择、无需完整检查点的重算、静态摘要与可训练读口。视频与扩散模型等只有词面相似的结果不作直接先例。
- 尚需继续查的方向包括数据库检查点与增量计算、在线算法中带预测的缓存、控制论中的可逆性、非英语技术报告、其他尚未收录的同期工作。空白格不构成首创证明。
- 复查时优先检索最接近工作的引用和新版本。若已有工作同时满足“首次取值前决策、共同出现迟到证据、对照付费重算、终局效果、强廉价基线”，先逐项核对区别，必要时放弃该选题。

- Compare when information becomes available, which actions can be bought, how costs are charged and what outcome is measured. Count a result as prior work if a change of notation recovers it.
- Deduplicate preprints by arXiv ID. Check assumptions, theorems, counterexamples and figures first. Abstracts alone flag possible overlap. Preprint findings reflect the authors’ reports and await independent replication here.
- Keep challenging alternatives in scope, including deferred decisions, recomputation without full checkpoints, static summaries and trainable readouts. A shared term in video or diffusion research alone gives little evidence of a direct precedent.
- Gaps remain in database checkpointing, incremental computation, caching with predictions, reversibility in control theory, non-English reports and concurrent work. A gap in coverage leaves priority open.
- Recheck citations and revisions of the closest papers first. If a study decides before the first read, gives both arms the same late evidence, charges the baseline for recomputation, measures terminal outcomes and tests strong low-cost baselines, compare each detail and drop the question if warranted.

## 三个经典领域的复查入口 · Three fields to revisit

| 领域 · Field | 用于回查的关键词 · Search terms | 判别点 · What to check |
|---|---|---|
| 信息论、统计决策 · Information theory and statistical decision theory | Blackwell comparison of experiments, benefit of side information, conditional probing, usable information, side information vending machine, codetrees | 预测目标是答案还是有符号动作收益。先验、损失和可计算的读出函数族是什么。<br>Is the target the answer or the signed gain from acting? Specify the prior, loss and class of computable readouts. |
| 序贯决策 · Sequential decisions | value of computation, optimal conditional plans, adaptive submodularity, active sensing deadlines, probability of necessity and sufficiency, overlap | 新信号何时到手，观察是否改变后续状态，什么条件下能从边缘得分推断个体效果。<br>When does the signal arrive? Does observing it change future states? When can marginal scores identify individual effects? |
| 查询复杂度 · Query complexity | adaptivity hierarchy, pointer chasing rounds, pre-query retention, query with sketch, frozen KV, depth cache | 能否预处理，后到查询是否未知，按比特还是按块收费，允许哪些更新与并行。<br>Is preprocessing allowed? Is the future query unknown? Check whether costs accrue per bit or block and which updates and parallel reads are allowed. |

## Transformer 的扩展检索原文 · Transformer queries as entered

L 表示论文检索，W 表示一般网页检索。各条均按原始拼写保留，方便复跑。搜索排序会随索引变化。

L marks a literature search and W a general web search. Each query retains its original spelling for reuse.

### A · 误删与终局风险 · Accidental eviction and terminal risk

1. L `sparse attention approximation predicting irreversible error at eviction before committing KV attention history errors lost information causal exact output regret residual recovery risk certificate`
2. L `KV cache compression predict future downstream loss of evicted tokens oracle correct eviction preemptive damage attention dropout learned KV pruning layerwise query effect hidden states`
3. L `cost of missing evidence missed important context error bounds future KV attention retrieval propagation causal information loss sparse attention generation deviation end-to-end per layer error`
4. L `KV cache sparsity regret terminal distribution history contamination recovery rectified sparse attention selective recomputation rollout trajectories attention errors`
5. W `attention KV eviction LLM future token importance bound compression 'irreversible' quality certification output preserving eviction attention cache future retrieval eviction regret arxiv`

### B · 检索、轮数与摘要 · Retrieval, query rounds and summaries

1. L `Transformer theory sparse attention lower bounds multi-hop retrieval pointer chasing memory depth full attention with advice index compressed keys repair long reasoning induction`
2. L `attention cache query communication complexity time space preprocessing provable bounds conditional data structure attention retrieval offline online full vectors softmax`
3. L `recurrent linear attention delta net expressivity lower bound recall attention hybrid transformer overwrite attention associative memory state recovery bound selective state space`
4. L `lookahead anticipation evidence selection how early do models know context retrieval predicting which layer to retrieve delayed correction sparse attention prefetch KV prediction`
5. L `Transformer LLM how much compute to undo error repair replay delayed context retrieve sparse attention cache "correct" error accumulation retention`

### C · 选择时机与风险 · Decision timing and risk

1. L `can selective late retrieval recover missed evidence during attention Long context influence cache eviction weighted causal importance end to end loss oracle trajectory delayed recovery irrecoverable`
2. L `learning a policy to retain which KV entries preserve future reasoning task accuracy counterfactual removals supervision future value anticipatory memory KV eviction`
3. L `when to evict adaptive delay earlier vs later cache KV selection prefill query selective prefetch lookahead budget control delayed correction irreversible cross layer`
4. L `Transformer retrieval attention risk control kv pruning history states coupled causal error bounds next token distribution per head end to end degradation certificates`
5. W `跨层 预测 选择时机 误删 KV 缓存 注意力 提前预判 信息价值 延迟纠错 索引器 预取 KV lookahead indexer 召回 修复`

### D · 递推状态与回退 · Recurrent state and rollback

1. L `Gated DeltaNet state rollback repair reversible update exact inverse early errors intervention propagation error bounds selective recompute recurrence KV editing`
2. L `hybrid transformer recurrent state selective repair recomputation budget kv cache editing linear attention state perturbation restoring prior input hidden states Qwen3.5 rollback`
3. L `selective unlearning editing token rewind state linear transformers delta rule gated delta net reversible checkpoint recovery speculative decoding prior state replay removal tokens`
4. L `theoretical stability error propagation hybrid sequence models softmax recurrent attention sparse retrieval path perturbation key value repair formal downstream logit change`
5. W `linear attention "state" "repair" cache rollback Gated DeltaNet hybrid edited prompt local state recomputation bound arxiv`

### E · 补偿与重算优先级 · Prioritizing compensation and recomputation

1. L `compensation-aware key value cache selection optimize residual after recovery interactions compensation correction previous KV attention cost-aware routing compensation causal loss budget`
2. L `adaptive selection constrained recourse cache systems recourse-aware stochastic optimization value contingent priority reversal information selection recourse two-stage submodular`
3. L `when to repair KV entries triggering repair before compression autoregressive recomputation end-to-end after recovery key value importance crash causal process`
4. L `KV attention intervention choosing recomputation based on future error cost counterfactual block effect predicted residual repair hybrid language model evidence fixed budget replay future consistent`
5. L `LLM sparse attention gating learn minimal set cost expected regret routing proxy counterfactual intervention head delayed supervision retrieval evidence trajectories KV retention`

### F · 提前承诺与延后恢复 · Early commitment and late recovery

1. L `LLM sparse attention without query lookahead evidence early vs late commit across attention layers delayed access answer restoration causal costs retrieval induced KV mismatch carried context late recovery retrospective sparse repair`
2. L `preemptive KV cache eviction predicting "irrecoverable" "recompute" error estimators refresh admission future decoding model accuracy decision repair-aware`
3. L `LLM repair "cache" attention recomputation optimal influence budget unlearning hybrid state patch state before degradation anticipation temporal value of cache memory`
4. L `how early is evidence required reasoning multi-hop delaying access where should information be injected LLM context key attention causal masking lost earlier retrieval bridge`
5. L `key value sparsity joint selection "compensation-aware" retention recovery future utility exact attention approximation selective retrieval marginal effect`

### G · 因果干预与混合缓存 · Causal interventions and hybrid caches

1. L `transformer activation patching evidence localization causal tracing incorrect outputs mediation restoring hidden state limited budgets counterfactual interventions estimation patching pitfalls`
2. L `KV cache recompute replay correction after sparse attention retrieval precommit checkpoint storage rerun tokens past errors future rollout delayed repair selection prefetch`
3. L `selectively recompute tokens prefill earlier stage key value later after inferred request control recurrent recovery context divergence learn when to rewind internal states accuracy`
4. L `quantifying value of context late retrieval after earlier state predictions lost evidence misinformation corrections in-context learning model revision decision LLM rereading preemptive`
5. L `causal precomputation evidence early effect predicting before attention when do language models need to read context layerwise retrieval question answering sparse compression uncertainty`

## H · 形成问题、开放发现与提前选择 · Question formation, open-ended discovery and early selection

1. W `machine learning propose questions before user asks question curiosity driven exploration selecting observations without task reward free exploration future tasks reward-free RL intrinsic motivation information gain learning progress Oudeyer Schmidhuber`
2. W `open-ended question asking discovery machine learning active question generation interesting questions ask LLM research idea selection experimental utility benchmark scientific discovery agents curiosity arxiv self-questioning`
3. L `machine intelligence early promising ideas select promising research questions before experiments scientific discovery ranking feasibility proposal selection predicting research impact opportunity before question novel hypothesis language models`
4. L `pre-query select which evidence to retain unknown future questions KV cache query-agnostic compression multiquery QA selection without question KVzip future queries`
5. L `self generate questions agents without human query autonomously discovering what matters curiosity surprise intrinsically motivated learning scientific question formulation LLM active inquiry open ended question discovery`
6. L `before answer known predict value of thinking extra computation allocation expected value solve predict difficulty early signal accuracy value computation confidence LLM test-time scaling query compute allocation intervention`
7. L `mathematics automatic conjecture generation new questions mathematical discovery interestingness rigorous proofs relevance independently evaluated open-ended theorem generation literature`
8. L `open-ended discovery selecting promising directions before hypotheses active curiosity exploration agent generate research questions verified discoveries problem finding scientific discovery co-scientist`
9. L `learning to ask questions without a task choose what to explore first no questions unprompted salient interesting signals LLM surprise preselection for discovery scientific hypothesis selection`
