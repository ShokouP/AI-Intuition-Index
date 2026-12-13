# Prior work and open tests · AI Intuition Index

[Index](../INDEX.en.md) · [中文](OVERLAP.md) · [Search the index](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work) · [CSV](overlap.csv) · [JSON](overlap.json)

> **Twinkle** · Can a model anticipate which information and computations will determine success or failure before it solves a problem?

## How to read the index

This targeted search through 2026-12-12 covers **243 entries**. Read the result alongside the remaining test. A direct precedent covers a specific mechanism or a strong comparison. The labels do not establish a complete solution, a similarity percentage or a claim to priority.

Remove the AI- prefix to look up an ID in the [AI catalogue](SOURCES.en.md). Remove PS- for the [interdisciplinary sources](neurosis-sources.csv). Clinical and philosophical concepts alone provide no experimental evidence about AI.

FC covers gain prediction, LA the lookahead review and adjacent work, DLG joint inquiry, ARC and REF earlier technical readings, and FM and PG public formal or engineering records. We count reading entries. Two dated lectures can belong to one volume. Preprints are grouped by arXiv ID. Years can refer to the first posting or to the edition used. A blank year is unconfirmed.

To reproduce the [CSV and both pages](build_overlap.py), run `python -I -B index/build_overlap.py --check` from the repository root. To regenerate them after editing the JSON, omit `--check`.

**Start here**  [FC-05](#fc-05) · [FC-07](#fc-07) · [FC-13](#fc-13) · [AI-TR1](#ai-tr1) · [AI-TR8](#ai-tr8) · [AI-N3](#ai-n3) · [DLG-05](#dlg-05) · [DLG-07](#dlg-07) · [PS-L10](#ps-l10)

**Overlap**　Direct precedent 53 · Partial overlap 76 · Theoretical and methodological background 114

**Evidence reviewed**　Passage 109 · Abstract 114 · Reference or lecture notes 13 · Secondary source 7 · Unverified lead 0

## Contents

- [Forecasting the value of evidence and compute](#group-01) (17)
- [Lookahead and indexing](#group-02) (17)
- [Marks and discovery](#group-03) (22)
- [Joint attention and collaboration](#group-04) (14)
- [Value and usability of information](#group-05) (15)
- [Decisions, causality and stopping](#group-06) (11)
- [Query complexity and memory](#group-07) (7)
- [Recovery and state repair](#group-08) (15)
- [Recurrence, routing and adaptive depth](#group-09) (26)
- [Selection costs and attention](#group-10) (7)
- [Mathematical and evaluation tools](#group-11) (30)
- [Authority and mechanism identification](#group-12) (5)
- [Subject, discourse and knowledge](#group-13) (12)
- [Language, pragmatics and dialogue](#group-14) (7)
- [History and philosophy](#group-15) (13)
- [Psychoanalysis and classification](#group-16) (14)
- [Computational and behavioural evidence](#group-17) (11)

<a name="group-01"></a>

## Forecasting the value of evidence and compute (17)

### FC-01

[Beyond the Query: Do Retrieval Signals Improve Adaptive Multimodal RAG Routing?](https://arxiv.org/abs/2609.12437) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Across document, audio and video tasks, adding retrieval signals to matched query-only routers did not reliably improve run-or-skip decisions.

**Open test**  Nominate one piece of evidence in advance and compare final accuracy against a cost-matched query-only selector.

**Source location**  Abstract, arXiv v1

### FC-02

[EviCast: Forecasting Retrieval Gains Through Shared Response Calibration](https://arxiv.org/abs/2611.02387) · 2026 · Direct precedent · Abstract

**Finding or proposal**  EviCast combines a generator’s calibrated responses to controlled evidence states with each retriever’s evidence distribution to forecast net deployment utility. Its extension models bridge and answer evidence jointly.

**Open test**  Beyond configuration averages, freeze a utility ranking per question and verify it by substituting individual evidence items and rerunning.

**Source location**  Abstract, arXiv v1

### FC-03

[Predicting the Benefit of Retrieval Augmentation in Open-Domain Question Answering](https://arxiv.org/abs/2604.07985) · 2026 · Direct precedent · Abstract

**Finding or proposal**  An internal probe narrowed the gap between post-retrieval, pre-generation forecasts and post-generation methods. Selecting retrieval use per question beat always using it.

**Open test**  Test which passage is pivotal both before retrieval and after candidate inspection, charging for acquisition and probing.

**Source location**  Abstract, arXiv v3

### FC-05

[CoBRA: Learning Tool-Use Boundaries via Counterfactual Margins](https://arxiv.org/abs/2609.00967) · 2026 · Direct precedent · Abstract

**Finding or proposal**  CoBRA pairs tool-assisted and unaided trajectories from one base model and learns the call decision from reward differences. The authors report gains in tool efficiency and boundary-sensitive accuracy on retrieval-centered tasks.

**Open test**  Within one prefix, vary the evidence item or call time and test whether the forecast beats alternatives of equal cost.

**Source location**  Abstract, arXiv v1

### FC-07

[Bridge Evidence: Static Retrieval Utility Does Not Predict Causal Utility in Multi-Step Agentic Search](https://arxiv.org/abs/2607.15253) · 2026 · Direct precedent · Abstract

**Finding or proposal**  On HotpotQA, the authors removed each read document and replayed the continuation, combining changes in answer quality, next retrieval and turn count. Static and trajectory utility had near-zero rank correlation.

**Open test**  Commit to a ranking before fully reading candidate documents, then verify final correctness separately from retrieval quality and turn count.

**Source location**  Abstract, arXiv v1

### FC-09

[Depth as a Candidate Source: Portfolio Allocation for Recurrent Test-Time Scaling in Large Language Models](https://arxiv.org/abs/2611.12293) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Deeper recurrence can lose correct shallow solutions. At matched candidate counts and nominal costs, mixed depths increased coverage by at least one correct candidate. Feedback allocation generally matched or beat uniform allocation.

**Open test**  Before reaching a target depth, predict which pass will correct the answer and score the deployed selection including selection cost.

**Source location**  Abstract, arXiv v1

### FC-11

[Re-FORC: Adaptive Reward Prediction for Efficient Chain-of-Thought Reasoning](https://arxiv.org/abs/2511.02130) · 2025 · Direct precedent · Abstract

**Finding or proposal**  Re-FORC trains a lightweight adapter to forecast future reward as a function of remaining reasoning tokens, guiding early stopping, model and length selection, and adaptive compute.

**Open test**  Keep token count fixed, move the same extra computation between steps and test whether its expected benefit can be ranked in advance.

**Source location**  Abstract, arXiv v2

### FC-13

[The Value of Thinking: Learning When to Reason in Hybrid Decision Models](https://arxiv.org/abs/2611.16961) · 2026 · Direct precedent · Abstract

**Finding or proposal**  HDM uses one frozen backbone for fast decisions and full reasoning. A router estimates the expected utility gain of the slow mode from the initial forward pass and compares it with a request-specific price.

**Open test**  Among cases routed to slow reasoning, compare equally costly steps and predict which one actually improves the final outcome.

**Source location**  Abstract, arXiv v1

### FC-17

[When to Think and When to Look: Uncertainty-Guided Lookback](https://arxiv.org/abs/2511.15613) · 2025 · Direct precedent · Abstract

**Finding or proposal**  Successful visual reasoning traces more often contained phrases referring back to the image. The authors combined uncertainty, lookback prompts and breadth search and reported gains under fixed model families and token budgets.

**Open test**  Fix search breadth and prompt length, select the image region and timing before looking back, then test whether swapping either reduces final accuracy.

**Source location**  Abstract, arXiv v3

### FC-04

[RPO: Retrieval Preference Optimization for Robust Retrieval-Augmented Generation](https://arxiv.org/abs/2501.13726) · 2025 · Partial overlap · Abstract

**Finding or proposal**  RPO incorporates an internal relevance representation into the reward model, integrating retrieval assessment and generation. The authors report accuracy gains over the RAG comparison across four datasets.

**Open test**  Match relevance and test whether an early ranking predicts which passage removals turn correct answers wrong or wrong answers correct.

**Source location**  Abstract, arXiv v2

### FC-06

[Deciphering the Interplay of Parametric and Non-parametric Memory in Retrieval-augmented Language Models](https://arxiv.org/abs/2410.05162) · 2024 · Partial overlap · Abstract

**Finding or proposal**  Mediation analysis and controlled experiments on Atlas distinguish relevance assessment from encoding that supports copying. Atlas favored context when both knowledge sources were available.

**Open test**  Turn retrospective mechanism findings into a pre-generation signal predicting which intervention will change final correctness.

**Source location**  Abstract, arXiv v1

### FC-08

[Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://arxiv.org/abs/2310.11511) · 2023 · Partial overlap · Abstract

**Finding or proposal**  Self-RAG uses special tokens for on-demand retrieval and assessment of passages and generations. The authors report gains in QA, reasoning, fact verification and long-form citation accuracy.

**Open test**  Freeze the passage choice before generation, test substitutions one at a time and isolate the contribution of post-generation critique.

**Source location**  Abstract, arXiv v1

### FC-10

[CoordRoute: Coordinated Multi-Model Routing for Maximum Compute-Budget Utility](https://arxiv.org/abs/2611.34161) · 2026 · Partial overlap · Abstract

**Finding or proposal**  CoordRoute predicts relative model demand, prices the opportunity cost of reserving compute for later requests and corrects decisions during generation. It reports higher aggregate satisfaction on two service traces.

**Open test**  Separate initial routing from in-flight corrections and compare alternative computation steps within the same question on final correctness.

**Source location**  Abstract, arXiv v1

### FC-12

[Scaling over Scaling: Exploring Test-Time Scaling Plateau in Large Reasoning Models](https://arxiv.org/abs/2505.20522) · 2025 · Partial overlap · Abstract

**Finding or proposal**  TTSPM derives saturation points for parallel and sequential test-time scaling under a probabilistic model and evaluates them on math and science reasoning benchmarks.

**Open test**  At comparable budgets, test whether choosing where to compute in advance yields more correct answers than a common saturation rule.

**Source location**  Abstract, arXiv v2

### FC-14

[When More Thinking Hurts: Overthinking in LLM Test-Time Compute Scaling](https://arxiv.org/abs/2604.10739) · 2026 · Partial overlap · Abstract

**Finding or proposal**  At higher budgets, marginal returns diminished and longer reasoning sometimes coincided with abandoning correct answers. Preferred lengths varied with difficulty.

**Open test**  Branch into stopping and continuing from the same prefix and test whether an earlier signal separates imminent corrections from reversals.

**Source location**  Abstract, arXiv v1

### FC-15

[Not All Errors Are Equal: Consequence-Aware Reasoning Compute Allocation](https://arxiv.org/abs/2606.04402) · 2026 · Partial overlap · Abstract

**Finding or proposal**  The scheduler estimates failure consequences before solving and prioritizes premium compute accordingly. On SWE-bench Lite, it improved success on high-consequence tasks under a fixed budget.

**Open test**  Hold the cost of failure fixed and predict which extra step reduces error probability and by how much.

**Source location**  Abstract, arXiv v2

### FC-16

[CODA: Difficulty-Aware Compute Allocation for Adaptive Reasoning](https://arxiv.org/abs/2603.08659) · 2026 · Partial overlap · Abstract

**Finding or proposal**  CODA estimates difficulty from grouped rollouts and adjusts length rewards with two gates. The authors report fewer tokens on easy tasks and greater deliberation on hard ones.

**Open test**  Within difficulty-matched questions, test the incremental predictive value of a preselected step and account for the cost of obtaining the difficulty signal.

**Source location**  Abstract, arXiv v2

<a name="group-02"></a>

## Lookahead and indexing (17)

### AI-TR1

[MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale](https://arxiv.org/pdf/2612.07395#page=15) · 2026 · Direct precedent · Passage

**Finding or proposal**  Uses an earlier pre-MoE residual for selecting history blocks two layers ahead. Compare adapted and unadapted variants separately. Selecting history blocks differs from selecting experts.

**Open test**  When history blocks are selected two layers ahead, does the action consistently take effect before reliable answer decoding once readout and transfer are charged?

**Source location**  §3.3, Table 5

### AI-TR2

[MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving](https://arxiv.org/pdf/2612.09588#page=12) · 2026 · Direct precedent · Passage

**Finding or proposal**  The trained target layer directly uses the early selection. This shares the approach of AI-TR1.

**Open test**  When the target layer uses the early selection directly, does the earliest layer that selects within the error tolerance retain a timing advantage on held-out tasks?

**Source location**  Figure 7, §5

### AI-TR3

[EarlySelectKV: Anticipatory KV Selection via Cross-Layer Query Proxies](https://arxiv.org/abs/2611.01715) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Proxy queries select early while the true query performs the final attention computation.

**Open test**  When a proxy query selects blocks before attention uses the true query, is the interval between those steps long enough for the required evidence transfer?

**Source location**  Abstract

### AI-TR4

[Efficient Agentic LLM Serving over SSD-based Sparse KV Storage](https://arxiv.org/pdf/2609.36938#page=6) · 2026 · Direct precedent · Passage

**Finding or proposal**  Predicts blocks and fetches missing ones before use, a useful semantics-preserving prefetch comparison.

**Open test**  If missing blocks arrive only after the model has used the incomplete set, how many cases can continuing from the old state or paying for replay each rescue?

**Source location**  Prefetch path

### AI-TR8

[Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://arxiv.org/pdf/2610.34639#page=1) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Later-loop queries can redirect two-hop retrieval. The authors report smaller effects on natural questions. Transplanting a query is a diagnostic intervention.

**Open test**  When a later query can redirect retrieval, can an online policy generate that redirection in time and improve accuracy on held-out questions?

**Source location**  Abstract and intervention design

### AI-TR9

[EchoKV: Self-Corrective KV Cache Eviction via Iterative Query Feedback](https://arxiv.org/pdf/2611.05903#page=2) · 2026 · Direct precedent · Passage

**Finding or proposal**  The retained workspace affects future queries, which inform a later revision of the eviction decision.

**Open test**  If later queries can revise the retained set, which states at risk of early eviction are still worth paying to checkpoint before the first read?

**Source location**  Feedback design

### AI-TR10

[When to Evict, Not What to Keep: Draft-Guided Eviction for Training-Free KV-Cache Compression](https://arxiv.org/abs/2609.33334) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Delays eviction until two draft tokens have been generated. Restoring attention mass need not restore task quality.

**Open test**  After charging for keeping the full cache and drafting two tokens, which requests need an earlier eviction decision to meet the deadline?

**Source location**  Abstract

### AI-TR11

[DeferKV: Rethinking Eviction Timing for One-Shot KV Cache Compression](https://arxiv.org/abs/2610.06286) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Defers eviction to an actual decoding step. Compare against the latest feasible decision.

**Open test**  When eviction can wait until the first actual decoding step, which resource can an earlier decision preserve that would be irrecoverable by then?

**Source location**  Abstract

### LA-01

[SparDA: Sparse Decoupled Attention for Efficient Long-Context LLM Inference](https://arxiv.org/abs/2606.04511) · 2026 · Direct precedent · Passage

**Finding or proposal**  An indexer predicts next-layer blocks from the current state so transfers can overlap computation.

**Open test**  Check separately whether attention supervision predicts action value before the answer can be read.

**Source location**  SparDA · Eqs. 3–5

### LA-05

[Coverage-Verified Sparse Attention: Closed-Loop Quality Control for Long-Context LLM Decoding](https://arxiv.org/abs/2611.10634) · 2026 · Direct precedent · Passage

**Finding or proposal**  Coverage checks trigger wider reads for under-covered attention heads.

**Open test**  Measure recovery cost and final factual corrections alongside attention coverage.

**Source location**  CVSA · coverage check and recovery

### LA-06

[MLIPS: Multi-Layer Indexer Pool Sharing](https://arxiv.org/abs/2610.27438) · 2026 · Direct precedent · Abstract

**Finding or proposal**  A producer supplies a broad pool for later layers to score independently.

**Open test**  Can later computation recover evidence omitted from the pool?

**Source location**  Abstract

### LA-11

[PRKV: Page Restructed KV Cache for High Accuracy and Efficiency LLM Generation](https://aclanthology.org/2026.emnlp-main.100/) · 2026 · Direct precedent · Passage

**Finding or proposal**  Resident tokens are combined with dynamic page selection using the current query.

**Open test**  Match actual transfers and deadlines to price a slot reserved for a late choice.

**Source location**  PRKV · §2.5 and Algorithm 2

### AI-TR5

[Predict, Reuse, and Repair: Accelerating Dynamic Sparse Attention for Long-Context LLM Decoding](https://arxiv.org/abs/2606.30389) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Speculates during selection and combines missed blocks after the final set is known. The repair is inside the current attention operation.

**Open test**  If speculative results have already shaped later state, which computations must be repeated after merging the missing blocks to restore the final answer?

**Source location**  Abstract

### AI-TR6

[ForesightKV: Optimizing KV Cache Eviction for Reasoning Models by Learning Long-Term Contribution](https://arxiv.org/abs/2602.03203) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Distills future attention into an eviction policy. Future supervision is unavailable at inference time.

**Open test**  With retention labels derived from future attention during training, when can current signals alone first identify the action with the higher final payoff at deployment?

**Source location**  Abstract

### AI-TR7

[Learning What Matters: Causal Evidence Sets for Global Context Pruning](https://arxiv.org/abs/2607.21692) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Evaluates causal evidence sets with masking. Attention scores can disagree with the evidence an answer depends on.

**Open test**  Once masking identifies evidence that affects the answer, can a predictor tell before the first read which omissions will require recomputation to recover?

**Source location**  Abstract

### LA-02

[Discovering the Gems in Early Layers: Accelerating Long-Context LLMs with 1000x Input Token Reduction](https://arxiv.org/abs/2409.17422) · 2024 · Partial overlap · Abstract

**Finding or proposal**  Early layers select relevant tokens for generation on a shortened input.

**Open test**  Compare the ability to answer early with the ability to select early.

**Source location**  GemFilter · Abstract

### LA-03

[Multi-step Retriever-Reader Interaction for Scalable Open-domain Question Answering](https://arxiv.org/abs/1905.05733) · 2019 · Partial overlap · Abstract

**Finding or proposal**  Reader state redirects later searches in a multi-step retrieval loop.

**Open test**  Separate external search costs from rereading within a layer.

**Source location**  Abstract

<a name="group-03"></a>

## Marks and discovery (22)

### AI-N3

[Autonomous Question Formation for Large Language Model-Driven AI Systems](https://arxiv.org/abs/2602.01556) · 2026 · Direct precedent · Abstract

**Finding or proposal**  The proposed framework forms questions ahead of task selection using internal, environmental and multi-agent signals.

**Open test**  In an autonomous question formation workflow, does giving an independent investigator only the location selected before the question improve the rate of verified discoveries?

**Source location**  Abstract · T0 T5

### AI-N5

[Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/abs/2505.03335) · 2025 · Direct precedent · Abstract

**Finding or proposal**  The model proposes and solves tasks with a code executor providing verification. Self-generated tasks with verifiable feedback have a direct precedent.

**Open test**  For self-proposed tasks with executable checks, can a location chosen while the answer remains hard to predict help another system pose and solve more tasks?

**Source location**  Abstract · T1 T5

### AI-N6

[AutoDiscovery: Open-ended Scientific Discovery via Bayesian Surprise](https://arxiv.org/abs/2507.00310) · 2025 · Direct precedent · Abstract

**Finding or proposal**  Bayesian surprise after experiments guides scientific exploration. Surprise is a strong comparison policy.

**Open test**  After charging for marking, do clues selected before a question yield more independently verified findings than exploration guided directly by Bayesian surprise?

**Source location**  Abstract · T0 T5

### AI-N7

[Learning Interestingness in Automated Mathematical Theory Formation](https://arxiv.org/abs/2511.14778) · 2025 · Direct precedent · Abstract

**Finding or proposal**  FERMAT supports learned measures of mathematical interestingness and evaluates their influence on theory formation.

**Open test**  With the same budget available to a mathematical interestingness scorer, can an early location mark lead an independent investigator to more verifiable new results?

**Source location**  Abstract · T0 T5

### AI-N12

[Learning How Hard to Think: Input-Adaptive Allocation of LM Computation](https://arxiv.org/abs/2410.04707) · 2024 · Direct precedent · Abstract

**Finding or proposal**  Predicts rewards as a function of the input and computation budget to allocate inference resources.

**Open test**  When computation is allocated by expected return, how much answer accuracy does the earliest useful allocation signal add under the same readout budget?

**Source location**  Abstract · T1 T2

### AI-N13

[Nice Fold or Hero Call: Learning Budget-Efficient Thinking under Policy-Dependent Solvability](https://arxiv.org/abs/2605.11625) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Distinguishes difficulty from the expected return on reasoning. Very hard questions can have low returns.

**Open test**  After controlling for difficulty, can predicted returns select a better reasoning budget before the answer readout improves materially?

**Source location**  Abstract · T1 T2

### AI-N15

[How Query Visibility Changes KV-Cache Compression Rankings: A Matched-Budget Audit](https://arxiv.org/abs/2607.11942) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Compares cache compression methods under matched budgets while varying question visibility.

**Open test**  When the query is hidden during compression, at what point does selecting a location in advance pay for decoding and transmitting it?

**Source location**  Abstract · T0 T2

### AI-N16

[Rehearse Everything, Remember Nothing: Attic-KV Rehearses What Will Be Read](https://arxiv.org/abs/2610.12133) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Uses rehearsal with questions and answers to anticipate future cache reads before a query is given.

**Open test**  With the same access for a late policy and rehearsal costs included, which resource constraint still gives early cache selection a strict advantage?

**Source location**  Abstract · T0 T3

### AI-N17

[Autonomous Scientific Discovery via Iterative Meta-Reflection](https://arxiv.org/abs/2607.01131) · 2026 · Direct precedent · Abstract

**Finding or proposal**  DiscoPER explores datasets without a specific research objective, executes code and applies statistical tests. A close precedent for open inquiry.

**Open test**  In data exploration without a preset question, does randomly retaining or erasing an early mark change the number of verified discoveries an independent investigator makes per dataset?

**Source location**  Abstract · T0 T5

### LA-08

[Layer-Order Inversion: Rethinking Latent Multi-Hop Reasoning in Large Language Models](https://arxiv.org/abs/2601.03542) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Later-hop answers can become decodable before bridge entities.

**Open test**  Intervene to check whether a decodable answer drives a decision.

**Source location**  Abstract

### LA-09

[The Illusion of Insight in Reasoning Models](https://arxiv.org/abs/2601.00514) · 2026 · Direct precedent · Abstract

**Finding or proposal**  The authors study abrupt shifts in reasoning traces and report infrequent accuracy gains from those shifts.

**Open test**  Test whether a bare mark helps a partner produce a verifiable finding.

**Source location**  Aha moments · Abstract

### AI-N2

[Reward-Free Exploration for Reinforcement Learning](https://arxiv.org/abs/2002.02794) · 2020 · Partial overlap · Abstract

**Finding or proposal**  The agent collects trajectories before receiving a reward function. A subsequently specified objective differs from a question the agent originates.

**Open test**  In a setting where rewards arrive after exploration, do early marks beat waiting for the task when both sides can revisit the source?

**Source location**  Abstract · T0 T3

### AI-N4

[What Would You Ask When You First Saw a^2+b^2=c^2? Evaluating LLM on Curiosity-Driven Questioning](https://arxiv.org/abs/2409.17172) · 2024 · Partial overlap · Abstract

**Finding or proposal**  Models ask questions about a scientific statement. Scoring those questions and verifying a subsequent discovery are different evaluations.

**Open test**  Even for highly rated questions about scientific statements, does an earlier mark help investigators solve more of them under a fixed budget?

**Source location**  Abstract · T5

### AI-N8

[What makes a theorem interesting? Operationalizing interestingness for open-ended exploration](https://arxiv.org/abs/2611.02905) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Studies which features predict theorems selected by mathematicians. Human selection and the effect of intervening on a mark are different quantities.

**Open test**  If marks identify theorems mathematicians would keep, does randomly swapping those marks change the number of subsequent verified discoveries?

**Source location**  Abstract · T0 T5

### AI-N9

[Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers](https://arxiv.org/abs/2409.04109) · 2024 · Partial overlap · Abstract

**Finding or proposal**  Expert reviewers compare research ideas from researchers and models under blinding. A novelty rating and independent verification answer different questions.

**Open test**  Beyond blinded novelty ratings of research ideas, does an early mark increase the number of independently verified results per source?

**Source location**  Abstract · T5

### AI-N10

[Re-Search: Dissecting LLM Ideation Through a Two-Player Questioning Game](https://arxiv.org/abs/2611.14487) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Given a research problem, a model asks questions to rediscover a paper’s central idea. The research problem is supplied.

**Open test**  If the supplied research problem is removed and only a location is marked, can the investigator formulate a question worth testing and find evidence?

**Source location**  Abstract · T5

### AI-N14

[What Gets Lost in a Handoff? Query Awareness and Information Reuse Across Questions](https://arxiv.org/abs/2612.16320) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Studies how query-specific and generic handoffs affect immediate and held-out questions.

**Open test**  When both parties can reread the source, does handing off a location instead of a summary reduce the need to recompute earlier conclusions on later questions?

**Source location**  Abstract · T0 T4

### LA-04

[Hopping Too Late: Exploring the Limitations of Large Language Models on Multi-Hop Queries](https://arxiv.org/abs/2406.12775) · 2024 · Partial overlap · Abstract

**Finding or proposal**  In the two-hop cases studied, resolving a bridge entity can leave few layers for extraction.

**Open test**  Test whether the order reverses on other questions, as in LA-08.

**Source location**  Abstract

### LA-12

[Insights into LLM Long-Context Failures: When Transformers Know but Don’t Tell](https://aclanthology.org/2024.findings-emnlp.447/) · 2024 · Partial overlap · Passage

**Finding or proposal**  A model can represent the right document location yet give the wrong answer.

**Open test**  Can a policy exploit location information to reduce cost or improve the final score?

**Source location**  Gao et al. · Figs. 2, 3 and 10

### AI-N1

[Computational Theories of Curiosity-Driven Learning](https://arxiv.org/abs/1802.10546) · 2018 · Theoretical and methodological background · Abstract

**Finding or proposal**  A survey of intrinsic motivation and curiosity-driven exploration. Curiosity has a substantial research history.

**Open test**  How many additional verified findings does another investigator gain from a location marked before a question forms, across the mechanisms of curiosity covered by the survey?

**Source location**  Abstract · T0 T5

### AI-N11

[Sampling Is Not Curiosity: Why LLM Agents Should Investigate](https://arxiv.org/abs/2611.10501) · 2026 · Theoretical and methodological background · Abstract

**Finding or proposal**  A position on curiosity emphasizing predictive improvement and investigation. Treat it as one account of curiosity.

**Open test**  Under a view of curiosity based on predictive improvement, how do verified outcomes change when the early mark is erased and its cost returned to exploration?

**Source location**  Abstract · T0 T5

### LA-07

[Eliciting Latent Predictions from Transformers with the Tuned Lens](https://arxiv.org/abs/2303.08112) · 2023 · Theoretical and methodological background · Abstract

**Finding or proposal**  Per-layer trained probes trace predictions decodable from hidden states.

**Open test**  Time answer decoding separately from identifying a useful recomputation.

**Source location**  Tuned Lens · Abstract

<a name="group-04"></a>

## Joint attention and collaboration (14)

### DLG-05

[Coordinating Cognition: The Costs and Benefits of Shared Gaze During Collaborative Search](https://pubmed.ncbi.nlm.nih.gov/17617394/) · 2008 · Direct precedent · Abstract

**Finding or proposal**  When looking for an O among Qs, pairs seeing each other’s gaze searched faster than solo participants. Adding speech to shared gaze slowed search.

**Open test**  The target was specified and gaze was exchanged continuously. A single location sent before either party finds the answer still needs a matched total search budget.

**Source location**  Abstract

### DLG-07

[Harmful Effects of Preexisting Inappropriate Highlighting on Reading Comprehension and Metacognitive Accuracy](https://pubmed.ncbi.nlm.nih.gov/19650523/) · 2009 · Direct precedent · Abstract

**Finding or proposal**  Misleading highlights impaired comprehension. For these passages, students’ ratings of comprehension and answer accuracy correlated negatively with their test scores.

**Open test**  It offers a misleading-mark control but does not compare one sender-selected location fixed before question disclosure against no mark at the same budget.

**Source location**  Abstract

### DLG-02

[Transactive Memory in Close Relationships](https://dtg.sites.fas.harvard.edu/DANWEGNER/pub/Wegner%2CErber%2C%26Raymond1991.pdf#page=4) · 1991 · Partial overlap · Passage

**Finding or proposal**  Dating partners and newly paired strangers studied together and recalled separately. Couples recalled more distinct items without assigned categories, but the advantage reversed under imposed assignments.

**Open test**  Communication during study was prohibited, so the experiment cannot estimate the added effect of passing a location to a partner.

**Source location**  Results, Figure 1 and planned comparisons, p. 926

### DLG-04

[Twelve-Month-Olds Communicate Helpfully and Appropriately for Knowledgeable and Ignorant Partners](https://pubmed.ncbi.nlm.nih.gov/18721918/) · 2008 · Partial overlap · Abstract

**Finding or proposal**  In two experiments, twelve-month-olds pointed more often to a sought object when the adult had not seen it fall than when the adult had.

**Open test**  The sender knew the location. The study measured pointing frequency, leaving the recipient’s net gain from a mark made before the answer is known untested.

**Source location**  Abstract

### DLG-06

[Joint Attention Supports Working Memory When Gaze Cues Are Reliable and Task-Relevant](https://pmc.ncbi.nlm.nih.gov/articles/PMC12672612/) · 2026 · Partial overlap · Passage

**Finding or proposal**  With 50% cue validity and instructions that gaze was uninformative, sensitivity did not differ significantly by validity. With 75% validity and predictive instructions, valid cues improved sensitivity.

**Open test**  The experimenters set the cues and varied both reliability and instructions. This does not establish that a partner can select a useful location unaided.

**Source location**  Experiments 1 and 2, design and results, Tables 1–2. Online 2025, volume 88 (2026)

### DLG-08

[Optimally Interacting Minds](https://pubmed.ncbi.nlm.nih.gov/20798320/) · 2010 · Partial overlap · Abstract

**Finding or proposal**  On a visual discrimination task, freely communicating pairs of similar sensitivity outperformed their better member. Widely mismatched pairs did worse. A confidence-sharing model accounted for this pattern.

**Open test**  Communication followed individual judgments. An equally costly one-location signal sent before forming a judgment remains to be tested.

**Source location**  Abstract

### DLG-09

[Pooling of Unshared Information in Group Decision Making: Biased Information Sampling During Discussion](https://www.uni-muenster.de/imperia/md/content/psyifp/aeechterhoff/vorlesungkommunikation/stasser_titus_unsharedinfogroupdisc_jpsp1985.pdf#page=10) · 1985 · Partial overlap · Passage

**Finding or proposal**  In a simulated election, pooling members’ information could have corrected their biases. Discussion tended to reinforce evidence favoring the initial front-runner and did not reliably identify the best candidate under full information.

**Open test**  The goal and candidates were known. The study did not isolate pointing to one overlooked item against equally costly free discussion.

**Source location**  Abstract and discussion of the unshared conditions, pp. 1467, 1476

### DLG-10

[Groups Perform Better Than the Best Individuals on Letters-to-Numbers Problems: Effects of Group Size](https://pdodds.w3.uvm.edu/files/papers/others/everything/laughlin2006a.pdf#page=6) · 2006 · Partial overlap · Passage

**Finding or proposal**  On letters-to-numbers puzzles, groups of three to five solved problems in fewer trials than the best of an equal number working separately. Pairs showed no significant advantage over the best individual.

**Open test**  Trial count does not sum participants’ time and communication costs. Messages were not restricted to a single location.

**Source location**  Discussion, Group Versus Individual Performance, p. 649

### DLG-11

[Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance](https://aiweb.cs.washington.edu/ai/pubs/bansal-chi21.pdf#page=2) · 2021 · Partial overlap · Passage

**Finding or proposal**  All three tasks exhibited human–AI performance exceeding either party alone. Explanations did not further improve team performance over recommendations with confidence, yet increased acceptance of incorrect recommendations.

**Open test**  The AI had already proposed an answer. The study does not isolate the effect of an earlier location cue containing no answer.

**Source location**  Introduction and Figure 1, PDF p. 2

### DLG-12

[Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) · 2022 · Partial overlap · Abstract

**Finding or proposal**  Sampling multiple reasoning paths for the same question and aggregating by final answer improved over greedy decoding on the tested arithmetic and commonsense benchmarks.

**Open test**  Independent samples can converge on the same answer. That agreement cannot estimate what sharing one location between paths adds.

**Source location**  Abstract, arXiv submission in 2022, ICLR 2023

### DLG-13

[Improving Factuality and Reasoning in Language Models through Multiagent Debate](https://proceedings.mlr.press/v235/du24e.html) · 2024 · Partial overlap · Abstract

**Finding or proposal**  Several model instances proposed answers, then exchanged and revised them over multiple rounds. The authors reported improvements on several mathematical and strategic reasoning tasks.

**Open test**  Agents share answers and rationales. The contribution of a single early location at fixed total cost is not separated from repeated full solutions.

**Source location**  Abstract, ICML 2024

### DLG-14

[Debate or Vote: Which Yields Better Decisions in Multi-Agent Large Language Models?](https://proceedings.neurips.cc/paper_files/paper/2025/file/934252acd87f254d5d4672fbde283bd2-Paper-Conference.pdf#page=4) · 2025 · Partial overlap · Passage

**Finding or proposal**  Across seven language benchmarks with homogeneous agents, majority voting over initial answers accounted for most observed gains. Debate did not reliably outperform voting.

**Open test**  A matched budget still needs to pit a single location exchange against reinvesting its cost in independent samples for voting.

**Source location**  Figures 1–2, Table 1 and the comparison on pp. 4–5

### DLG-01

[How a Cockpit Remembers Its Speeds](https://pages.ucsd.edu/~johnson/COGS102B/Hutchins95.pdf#page=8) · 1995 · Theoretical and methodological background · Passage

**Finding or proposal**  Hutchins traced how crews set speed markers for later action and cross-checks during landing. People, physical markers and procedures jointly implement the memory task.

**Open test**  The operational goal was known, and intact, swapped and absent marks were not compared at equal workload.

**Source location**  Figure 3 and surrounding discussion of speed bugs and cross-checks, PDF pp. 8–10

### DLG-03

[Participatory Sense-Making: An Enactive Approach to Social Cognition](https://hannedejaegher.net/wp-content/uploads/2009/11/dejaegherdipaolo07participatorysensemaking.pdf#page=13) · 2007 · Theoretical and methodological background · Passage

**Finding or proposal**  De Jaegher and Di Paolo propose that coordination during interaction can reshape individual understanding and generate meanings unavailable to either participant alone. This is a theoretical proposal.

**Open test**  There is no single mark fixed in advance or independent scoring of whether it led to a better question.

**Source location**  Definition of participatory sense-making, p. 497

<a name="group-05"></a>

## Value and usability of information (15)

### AI-I3

[A Theory of Usable Information Under Computational Constraints](https://arxiv.org/pdf/2002.10689#page=4) · 2020 · Partial overlap · Passage

**Finding or proposal**  Computational constraints make information accessible to a particular readout family a meaningful quantity.

**Open test**  With the readout family and budget fixed, can the same representation reveal which computation pays off while adding little answer accuracy?

**Source location**  §3.2

### AI-I4

[Conditional probing: measuring usable information beyond a baseline](https://arxiv.org/pdf/2109.09234#page=2) · 2021 · Partial overlap · Passage

**Finding or proposal**  Tests what a representation adds beyond baseline features. Predicting an outcome alone does not establish intervention value.

**Open test**  After adding a representation to baseline features, does the gain measured by a conditional probe translate into net value confirmed by running both actions on the same cases?

**Source location**  Method

### AI-I5

[Source Coding with a Side Information "Vending Machine"](https://arxiv.org/pdf/0904.2311#page=4) · 2009 · Partial overlap · Passage

**Finding or proposal**  The timing of a costly action relative to receiving a message can matter under the source and coding assumptions of this paper.

**Open test**  Under a single request’s cost and time limits, which restrictions on action make paying for evidence before a message arrives preferable to waiting?

**Source location**  Theorem 1–2

### AI-I6

[Source Coding with in-Block Memory and Causally Controllable Side Information](https://arxiv.org/pdf/1301.0926#page=4) · 2013 · Partial overlap · Passage

**Finding or proposal**  A code tree can branch on earlier outcomes to choose the next observation within a block.

**Open test**  With observation choices conditioned on prior results and equal access to all index keys, does reserving a later choice cover its waiting and transfer costs?

**Source location**  Proposition 1

### AI-I7

[On Real Time Coding with Limited Lookahead](https://arxiv.org/pdf/1105.5755#page=17) · 2011 · Partial overlap · Passage

**Finding or proposal**  Real-time coding with limited lookahead. Observing future symbols differs from forecasting future demand from a present state.

**Open test**  When future demand must be forecast from the current state, is there time to change the read after prediction and transfer finish?

**Source location**  §VII

### REF-07

[MacKay — Information-Based Objective Functions for Active Data Selection](https://authors.library.caltech.edu/records/efefp-2j353) · 1992 · Partial overlap · Abstract

**Finding or proposal**  Candidate measurements are ranked by expected information gain under a chosen model and hypothesis space.

**Open test**  For marks made before a question exists, the additional test is whether information gain translates into verified discoveries.

**Source location**  Neural Computation 4(4), pp. 590–604, abstract

### AI-I1

[Blackwell’s comparison of experiments](https://tamuz.caltech.edu/teaching/info.pdf#page=3) · Theoretical and methodological background · Passage

**Finding or proposal**  Blackwell comparison of experiments. With common feasible decisions, a more informative experiment can simulate a less informative one. The simulation may cost resources.

**Open test**  When simulating another signal has a cost, can a richer observation improve net action value while the accuracy gain stays within a prespecified equivalence margin?

**Source location**  Lecture notes, Theorem 3.1

### AI-I2

[Justification of Logarithmic Loss via the Benefit of Side Information](https://arxiv.org/pdf/1403.4679#page=2) · 2014 · Theoretical and methodological background · Passage

**Finding or proposal**  For optimal log loss, the benefit of side information is mutual information. Conditioning adds a baseline. Accuracy needs its own analysis.

**Open test**  Moving from optimal log loss to a constrained readout requires separate estimates of the change in answer accuracy and the net benefit of using the signal to choose an action.

**Source location**  Theorem 1, Corollary 1

### REF-19

[QuantEcon — Blackwell’s Theorem on Comparing Experiments](https://python.quantecon.org/blackwell_kihlstrom.html) · 2026 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  The lecture relates the value of finer information to convex ordering of posterior beliefs and concave measures of uncertainty.

**Open test**  Pricing a particular signal requires the available actions, their payoffs and the cost of acquiring the signal.

**Source location**  Theorem 30.2 on posterior spreads and Section 30.7 on uncertainty reduction

### REF-22

[Blackwell — Equivalent Comparisons of Experiments](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-24/issue-2/Equivalent-Comparisons-of-Experiments/10.1214/aoms/1177729032.full) · 1953 · Theoretical and methodological background · Passage

**Finding or proposal**  For statistical experiments, random garbling characterizes when one observation can match the other’s expected utility across decision problems.

**Open test**  For a particular pair of actions, one must still identify which observations change the optimal choice and account for acquisition cost.

**Source location**  Annals of Mathematical Statistics 24(2), pp. 265–272, equivalent comparison criteria

### REF-23

[Monitoring Experts — Comparison of Combined Experiments](https://onlinelibrary.wiley.com/doi/full/10.3982/TE4017) · 2021 · Theoretical and methodological background · Secondary source

**Finding or proposal**  The article cites a result on combining conditionally independent experiments that preserves the information order under a common extra experiment.

**Open test**  If additional observation consumes resources needed for subsequent actions, the feasible action set must be recomputed.

**Source location**  Secondary citation of Blackwell and Girshick (1954), Theorem 12.3.1, p. 332

### REF-24

[Strassen — The Existence of Probability Measures with Given Marginals](https://doi.org/10.1214/aoms/1177700153) · 1965 · Theoretical and methodological background · Abstract

**Finding or proposal**  The paper gives necessary and sufficient conditions for a sequence of probability measures to occur as the marginals of a martingale.

**Open test**  Turning existence into a usable information-processing step requires a transformation that can be computed within budget.

**Source location**  Annals of Mathematical Statistics 36(2), pp. 423–439, abstract referring to Theorem 8

### REF-25

[Polyanskiy and Wu — Lectures on f-Divergences](https://people.lids.mit.edu/yp/homepage/data/LN_fdiv.pdf) · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  The notes present Pinsker’s inequality, which upper-bounds total variation distance in terms of relative entropy.

**Open test**  Using local output divergence to decide whether replay is worthwhile requires a bound on the final score over the full trajectory.

**Source location**  Lecture notes on f-divergences, Pinsker’s inequality

### ARC-02

[Information-Theoretic Bounds for Adaptive Sparse Recovery](https://arxiv.org/abs/1402.5731) · 2014 · Theoretical and methodological background · Passage

**Finding or proposal**  For adaptive measurements, the authors bound the samples needed to recover a sparse support using information gained per observation.

**Open test**  A sample lower bound for recovering the full support may cease to apply when only the more rewarding action must be identified.

**Source location**  Adaptive measurement model and Fano bound for support recovery

### ARC-21

[Weighted Garbling](https://arxiv.org/abs/2410.21694) · 2024 · Theoretical and methodological background · Abstract

**Finding or proposal**  Weighted garbling characterizes the fraction of another experiment’s information value that an experiment can guarantee across static decision problems.

**Open test**  If obtaining or decoding a signal consumes the action budget, net value must be recalculated over the remaining feasible actions.

**Source location**  Abstract on weighted garbling and comparison of experiments

<a name="group-06"></a>

## Decisions, causality and stopping (11)

### AI-D1

[Krause and Guestrin · Optimal Value of Information](https://las.inf.ethz.ch/files/krause05optimal.pdf#page=4) · 2005 · Partial overlap · Passage

**Finding or proposal**  Compares fixed and conditional observation plans. Chain structure admits dynamic programming in specific settings. More general conditional plans can be hard.

**Open test**  When both fixed and conditional observation plans are feasible, which write prevents later sensing from recovering the early payoff under the same budget?

**Source location**  Theorem 2, Corollary 5

### AI-D2

[Hay et al. · Selecting Computations](https://aima.cs.berkeley.edu/~russell/papers/uai12-meta.pdf#page=4) · 2012 · Partial overlap · Passage

**Finding or proposal**  Models internal computations as costly actions. In its fixed-cost setting the value of perfect information bounds the expected number of optimal computations after division by their unit cost.

**Open test**  When a computation can also produce a candidate solution, how much gain comes from choosing the computation and how much from predicting the answer better at equal readout cost?

**Source location**  Theorem 4–5

### AI-D4

[Jarrett et al. · Inverse Active Sensing](https://proceedings.mlr.press/v119/jarrett20a/jarrett20a.pdf) · 2020 · Partial overlap · Passage

**Finding or proposal**  Models active sensing under stochastic deadlines. Inference queues and network state require separate assumptions.

**Open test**  After mapping a stochastic deadline to actual transfer and computation queues, which exhausted resource prevents a later decision from matching the early payoff?

**Source location**  Proposition 1–5

### REF-08

[Kaelbling, Littman and Cassandra — Planning and Acting in Partially Observable Stochastic Domains](https://people.csail.mit.edu/lpk/papers/aij98-pomdp.pdf) · 1998 · Partial overlap · Abstract

**Finding or proposal**  Partially observable planning treats state transitions, observations, belief updates and the value of future actions together.

**Open test**  For decisions to read or stop, the model needs observations available before the deadline and the cost of obtaining them.

**Source location**  Belief-state updates and planning under partial observability

### REF-14

[Ross et al. — Online Planning Algorithms for POMDPs](https://pmc.ncbi.nlm.nih.gov/articles/PMC2748358/) · 2008 · Partial overlap · Passage

**Finding or proposal**  The survey describes piecewise-linear convex finite-horizon value functions and how full lookahead attenuates leaf-value errors in a discounted model.

**Open test**  An online policy that explores few branches or estimates transitions needs separate error terms for pruning and model estimation.

**Source location**  Finite-horizon value functions and the discounted full-depth lookahead error bound

### REF-15

[Approximate Solutions to Optimal Stopping Problems](https://papers.nips.cc/paper/1297-approximate-solutions-to-optimal-stopping-problems) · 1996 · Partial overlap · Abstract

**Finding or proposal**  The abstract describes convergence and error analysis for linear approximation of continuation values in discounted Markov-chain stopping problems.

**Open test**  Using this result for inference requires checking the state assumptions and explaining how an online policy estimates the return from continuing.

**Source location**  Abstract, discounted stopping on an irreducible aperiodic Markov chain

### REF-26

[Schulman et al. — Trust Region Policy Optimization](https://proceedings.mlr.press/v37/schulman15.pdf) · 2015 · Partial overlap · Passage

**Finding or proposal**  The difference in discounted returns can be expressed by accumulating the old policy’s action advantages along trajectories visited by the new policy.

**Open test**  Estimating the effect of repeated interventions requires the histories visited by the new policy and the cost of each action.

**Source location**  Section 2, expected return difference under the new policy’s visitation distribution

### AI-D3

[Adaptive Submodularity: Theory and Applications in Active Learning and Stochastic Optimization](https://arxiv.org/pdf/1003.3967#page=11) · 2010 · Theoretical and methodological background · Passage

**Finding or proposal**  Adaptive monotonicity and adaptive submodularity support a greedy approximation guarantee. Clues can increase the value of later observations, violating diminishing returns.

**Open test**  When the first clue raises the marginal value of the next read, how much does greedy sensing lose relative to reserving one conditional choice?

**Source location**  Definition 3, Theorem 5

### AI-D5

[Tian and Pearl · Probabilities of Causation](https://ftp.cs.ucla.edu/pub/stat_ser/R271-A.pdf#page=15) · 2000 · Theoretical and methodological background · Passage

**Finding or proposal**  Marginal success probabilities only bound one-sided changes of outcome. Estimating paired effects requires a coupling.

**Open test**  Identifying which cases replay rescues or harms requires specifying how the two branches share randomness and collecting paired outcomes for each case.

**Source location**  Eq. 23

### AI-D6

[Khan et al. · Off-policy Evaluation Beyond Overlap](https://faculty.washington.edu/msaveski/assets/publications/2024_ope_lipschitz/paper.pdf#page=5) · 2024 · Theoretical and methodological background · Passage

**Finding or proposal**  Single-step off-policy evaluation with partial coverage and smoothness. Native outcomes cannot freely identify new multi-step trajectories.

**Open test**  When rereading and replay produce different multistep trajectories, how much of the per-case payoff difference can be identified from the original policy’s final scores alone?

**Source location**  Theorem 4.5

### ARC-12

[Adaptivity in Adaptive Submodularity](https://arxiv.org/abs/1911.03620) · 2019 · Theoretical and methodological background · Passage

**Finding or proposal**  The authors study how fewer sequential decision rounds affect approximation quality under adaptive monotonicity and adaptive submodularity.

**Open test**  If the first clue makes a second read more valuable, the diminishing returns assumption behind the guarantee needs to be checked again.

**Source location**  Conditional expected marginal gain and adaptivity guarantees

<a name="group-07"></a>

## Query complexity and memory (7)

### AI-C3

[Systematic Data Structure Lower Bounds via the Query-with-Sketch Model](https://arxiv.org/pdf/2609.18024#page=13) · 2026 · Partial overlap · Passage

**Finding or proposal**  Algorithms may see a sketch before probing the original input. A lower bound must address what remains difficult after the sketch.

**Open test**  With the same preprocessing sketch and source access on both sides, how much further can a location marked before the query narrow the search?

**Source location**  Definition 2.1, Lemma 2.5

### AI-C4

[Pre-Query Retention with Bounded Bit and Word Retrieval](https://arxiv.org/pdf/2610.25098#page=7) · 2026 · Partial overlap · Passage

**Finding or proposal**  Retain information before a query and later probe a limited number of words. Exact bounds rely on assumptions about the query class.

**Open test**  For natural-language questions posed later, how many additional cases does retaining one location solve compared with waiting to reread the source?

**Source location**  Theorem 5

### AI-C6

[How Much Cache Does Reasoning Need? Depth-Cache Tradeoffs in KV-Compressed Transformers](https://arxiv.org/pdf/2604.17935#page=7) · 2026 · Partial overlap · Passage

**Finding or proposal**  Whole-chain hit probabilities can separate oblivious and locality-restricted adaptive caches on a random permutation.

**Open test**  When a locality-restricted adaptive cache raises the probability of hitting a whole chain, does it also improve final answer accuracy after charging for updates?

**Source location**  Theorem 3.8–3.9

### AI-C7

[Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers](https://arxiv.org/pdf/2612.12433#page=6) · 2026 · Partial overlap · Passage

**Finding or proposal**  Theorems 4 and 5 separate frozen and writable caches for a particular bidirectional pointer task under finite precision, bandwidth and input assumptions. Updating multiple positions has a cost.

**Open test**  With contextualized input caches and a charge for every parallel write, do the rounds saved by a writable cache still let an action take effect sooner?

**Source location**  Theorem 4–5

### AI-C1

[An Adaptivity Hierarchy Theorem for Property Testing](https://arxiv.org/pdf/1702.05678#page=11) · 2017 · Theoretical and methodological background · Passage

**Finding or proposal**  A hierarchy for limited rounds of queries, including lower bounds for particular randomized linear queries. Retain the exact query model.

**Open test**  Applying a query-round lower bound to early reads requires specifying the parallel queries available per layer and the action lost with one fewer round.

**Source location**  Lemma 4.4

### AI-C2

[An Exact Rounds-versus-Queries Trade-off for Pointer Chasing, Machine-Checked in Lean 4](https://arxiv.org/pdf/2510.08577v5#page=7) · 2025 · Theoretical and methodological background · Passage

**Finding or proposal**  Version 5. For deterministic worst-case individual cell reads from k independent tables of m cells, the exact cost at 1 ≤ d ≤ k rounds is (k−d)m+d. There is no free learned index.

**Open test**  If learned index keys are visible first, how much of the round cost of probing raw pointer tables survives in actual retrieval?

**Source location**  v5 Theorem 4.1

### AI-C5

[Theoretical limitations of multi-layer Transformer](https://arxiv.org/pdf/2412.02975#page=2) · 2024 · Theoretical and methodological background · Passage

**Finding or proposal**  Depth and size separation for causal Transformers on specific sequential composition tasks. A layer need not equal one raw probe.

**Open test**  Relating a depth bound for sequential composition to usable time requires finding the layer where decoding finishes and the action can take effect before its deadline.

**Source location**  Theorem 1.1, Corollary 1.2

<a name="group-08"></a>

## Recovery and state repair (15)

### AI-R1

[CompKV: Compensation-Aware KV Selection for Long-Context LLM Inference](https://arxiv.org/pdf/2609.26300#page=17) · 2026 · Direct precedent · Passage

**Finding or proposal**  Changing the compensation rule can change the best set of blocks at the same exact-read budget under a local attention KL objective.

**Open test**  When a compensation rule changes which retained set minimizes local attention error, can that change predict the final score difference between replay and rereading before the first read?

**Source location**  Eq. 4, Appendix A.5 Eq. 34–35

### AI-R2

[Where Should a KV-Cache Repair Budget Go? Distractor Structure and Contextual Compatibility in Non-Prefix Reuse](https://arxiv.org/pdf/2611.06397#page=5) · 2026 · Direct precedent · Passage

**Finding or proposal**  In non-prefix reuse, recomputing the target in the reused context beat inserting its full-prefill KV in seven settings, four after Holm correction. This scope matters.

**Open test**  With the source and initial selection fixed and the same late evidence available to both policies, which cases still justify paying to recompute the target block?

**Source location**  Seven comparisons

### AI-R3

[Sparse Attention with Entropy-Triggered KV Refresh](https://arxiv.org/pdf/2611.38285#page=2) · 2026 · Direct precedent · Passage

**Finding or proposal**  Uses entropy to trigger a dense history refresh, a strong alternative to correcting only current attention.

**Open test**  Against a full-history refresh triggered by current entropy, can an earlier signal identify cases where short replay beats rereading at a lower decision cost?

**Source location**  SparseRepairer

### AI-R7

[Tail-Replay: Escaping the Curse of Linear Attention in Prefix Caching for Hybrid LLMs](https://arxiv.org/pdf/2608.30310#page=1) · 2026 · Direct precedent · Passage

**Finding or proposal**  Approximates hybrid recurrent state through a recent suffix. Short replay has engineering precedents.

**Open test**  After reconstructing recurrent state from recent records alone, on which cases does the absence of an earlier full checkpoint still change the final answer?

**Source location**  Method

### AI-R8

[Just Let Linear States Forget the Distant Past: Prefix Caching via Suffix Replay for Hybrid LLMs](https://arxiv.org/abs/2609.33477) · 2026 · Direct precedent · Abstract

**Finding or proposal**  Reconstructs state near a page boundary using decay, a cheaper alternative to a full early checkpoint.

**Open test**  If a short suffix can reconstruct state at a page boundary, what error tolerance or deadline still requires a full checkpoint in advance?

**Source location**  Abstract

### AI-R4

[Exact Record Omission in Delta Attention: A Transport Criterion, Its Cost, and a Replay Certificate](https://arxiv.org/pdf/2609.06872#page=4) · 2026 · Partial overlap · Passage

**Finding or proposal**  Exact boundary transport depends on cancellation of accumulated subsequent forcing terms. The diagnostic uses information from both trajectories.

**Open test**  Using only information available before the first read, can one predict whether later discrepancies between the two trajectories will cancel enough to preserve the final answer?

**Source location**  Theorem 1

### AI-R5

[Budgeted KV-Cache Repair for Evolving Contexts](https://arxiv.org/abs/2610.17338) · 2026 · Partial overlap · Abstract

**Finding or proposal**  After context deletion, residual influence may require repair under a limited recomputation budget. Hold text fixed in a separate timing experiment.

**Open test**  With the source unchanged and only evidence arrival times varying, which cases merit spending a limited recomputation budget on replay?

**Source location**  Abstract

### AI-R6

[PatchKV: Efficient KV Cache Recovery for Dynamically Edited LLM Contexts](https://arxiv.org/abs/2609.26219) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Addresses local and nonlocal effects of interior edits. Identical suffix tokens can retain different histories.

**Open test**  If an interior edit is replaced by a delayed correction in an unchanged source, can one tell before the first read which distant computations will also need to be repeated?

**Source location**  Abstract

### AI-R9

[HiState: Hierarchical Prefix Cache Management for Hybrid LLM Serving in Agentic Workloads](https://arxiv.org/abs/2610.41508) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Uses hierarchical management for hybrid checkpoints, including adaptive spacing and eviction.

**Open test**  With adaptive checkpoint spacing across levels, which overwrite still prevents the latest feasible checkpoint policy from matching early storage?

**Source location**  Abstract

### AI-R10

[To Keep or Not to Keep: Learning KV Cache Retention in Disaggregated LLM Serving Systems](https://arxiv.org/pdf/2610.28637#page=6) · 2026 · Partial overlap · Passage

**Finding or proposal**  Retention scoring already includes recomputation, transfer and storage. System utility and task success need separate evaluation.

**Open test**  After charging for recomputation, transfer and storage, on which requests does early retention improve accuracy relative to later reconstruction?

**Source location**  §4.3, Eq. 10

### AI-R11

[Behavior-Preserving KV Cache Compression](https://arxiv.org/abs/2610.06479) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Estimates the effect of eviction on predictive output distributions. This is a strong local comparison.

**Open test**  Can a predicted distribution shift before eviction distinguish cases where rereading suffices from those where only paid replay yields a correct answer?

**Source location**  Abstract

### AI-R12

[Risk-Controlled KV-Cache Eviction: From Memory Budgets to Risk Targets](https://arxiv.org/abs/2609.27981) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Targets the population frequency of substantial degradation relative to full KV. A per-input early decision poses an additional question.

**Open test**  Given a bound on aggregate degradation risk, how can one identify before the first read which requests replay will help or hurt relative to rereading?

**Source location**  Abstract

### AI-R13

[Error Certificates for KV-Cache Eviction via Randomized Design](https://arxiv.org/abs/2607.21475) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Known inclusion probabilities support stepwise error estimation. A claim about final trajectories needs extra argument.

**Open test**  Can a stepwise error estimate from random retention predict which omission will make rereading and replay lead to different answers in later generation?

**Source location**  Abstract

### AI-R14

[Fast to Start, Slow to Finish: Revisiting Position-Independent Caching for Reasoning Models](https://arxiv.org/abs/2611.41720) · 2026 · Partial overlap · Abstract

**Finding or proposal**  Replays reference trajectories to diagnose position-independent cache damage. Time to first token can miss completion costs.

**Open test**  Without access to a full reference trajectory, can a predictor estimate before the first read how much final accuracy the time spent recomputing for repair will buy?

**Source location**  Abstract

### AI-R15

[How to use and interpret activation patching](https://arxiv.org/abs/2404.15255) · 2024 · Theoretical and methodological background · Abstract

**Finding or proposal**  Guidance on activation patching, including corruption, restoration and metrics. A transplant effect alone gives no deployable policy.

**Open test**  When the correct activation for patching is unavailable online, can the system choose an effective repair under the same evidence access and budget?

**Source location**  Tutorial abstract

<a name="group-09"></a>

## Recurrence, routing and adaptive depth (26)

### ARC-08

[Adaptive Computation Time for Recurrent Neural Networks](https://arxiv.org/abs/1603.08983) · 2016 · Direct precedent · Abstract

**Finding or proposal**  Adaptive Computation Time lets a recurrent network learn how many internal steps to allocate to each input.

**Open test**  With matched readout costs, can the network judge whether another step pays off before it can reliably predict the answer?

**Source location**  Abstract on Adaptive Computation Time for recurrent networks

### ARC-14

[PonderNet: Learning to Ponder](https://arxiv.org/abs/2107.05407) · 2021 · Direct precedent · Abstract

**Finding or proposal**  PonderNet learns when to halt through end-to-end training to trade predictive performance against computation.

**Open test**  With equal training and readout budgets, does the halting signal become usable before the answer can be predicted reliably?

**Source location**  Abstract on learned halting and computation cost

### ARC-18

[Pre-gated MoE: An Algorithm-System Co-Design for Fast and Scalable Mixture-of-Expert Inference](https://arxiv.org/abs/2308.12066) · 2023 · Direct precedent · Abstract

**Finding or proposal**  Pre-gating anticipates which experts are needed so that CPU-to-GPU weight transfers can be scheduled earlier.

**Open test**  With transfer budgets and deadlines matched, can the early signal improve the executed expert combination and final answer quality?

**Source location**  Abstract on pre-gating and expert weight transfer

### ARC-23

[Fate: Fast Edge Inference of Mixture-of-Experts Models via Cross-Layer Gate](https://arxiv.org/abs/2502.12224) · 2025 · Direct precedent · Abstract

**Finding or proposal**  Fate predicts expert demand from cross-layer gate information to support prefetching and cache management.

**Open test**  If predictions can change which experts execute, do transfer savings offset the loss from choosing the wrong experts?

**Source location**  Abstract on cross-layer expert prediction and prefetching

### ARC-24

[Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524) · 2025 · Direct precedent · Abstract

**Finding or proposal**  Mixture-of-Recursions shares a recursive module across tokens, routes them to different depths and studies cache policies.

**Open test**  With the same total budget for fixed-depth policies, which early cues still distinguish cases where one more pass helps the final answer from those where it hurts?

**Source location**  Abstract on recursion routing, parameter sharing and cache policies

### ARC-30

[When Are Experts Misrouted? Counterfactual Routing Analysis in Mixture-of-Experts Language Models](https://arxiv.org/abs/2605.07260) · 2026 · Direct precedent · Passage

**Finding or proposal**  Holding the model fixed, the authors sample equal-compute routes for the same token and score them by the probability assigned to the next token in a verified trajectory.

**Open test**  Without seeing subsequent tokens, which low-cost observations identify a route that improves final task accuracy?

**Source location**  Section 3.1, sampled alternative routes and routing-quality metrics

### ARC-31

[Sparse Layers are Critical to Scaling Looped Language Models](https://arxiv.org/abs/2605.09165) · 2026 · Direct precedent · Abstract

**Finding or proposal**  The authors report that shared layers in looped MoE models activate different experts across passes and compare quality against computation with early exits.

**Open test**  Against a fixed loop schedule at equal cost, can one identify before another pass which inputs benefit from changing experts?

**Source location**  Abstract on cross-loop routing divergence and early exits

### ARC-33

[Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872) · 2026 · Direct precedent · Abstract

**Finding or proposal**  At inference time the authors repeat a contiguous middle block of a frozen model and use damped substeps to mitigate degradation from naive repetition.

**Open test**  With the same candidate intervals and costs, does choosing the loop interval per input outperform the best fixed interval?

**Source location**  Abstract on repeating a frozen middle block with damped updates

### ARC-34

[CHASE: Cache-Hole-Adapted Skip Exit for Looped State-Space Language Models](https://arxiv.org/abs/2607.10110) · 2026 · Direct precedent · Abstract

**Finding or proposal**  CHASE examines missing deeper state updates after early exits in looped Mamba and adapts the model through continued training for skipped updates.

**Open test**  Before exiting, can one identify the inputs for which paying to save state enables a short replay that improves the answer?

**Source location**  Abstract on skipped recurrent state updates and cache-hole adaptation

### ARC-36

[Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://arxiv.org/abs/2607.14427) · 2026 · Direct precedent · Abstract

**Finding or proposal**  The authors measure how convergence depth varies by token and test stopping based on output stability across successive passes.

**Open test**  After charging for the readouts used to detect stability, can this stopping signal beat a fixed depth at equal cost on new tasks?

**Source location**  Abstract on token-level convergence and stability-based stopping

### ARC-37

[Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts](https://arxiv.org/abs/2607.20519) · 2026 · Direct precedent · Abstract

**Finding or proposal**  The authors distinguish how a halting gate shapes supervision at each depth from how it chooses a readout along the resulting trajectory at inference time.

**Open test**  With trajectory formation fixed, does the earliest signal that selects a useful exit online precede reliable answer decoding?

**Source location**  Abstract on learned halting, depth supervision and trajectory readouts

### ARC-40

[Prefetch-Steered Routing: Deterministic Cache-Aware Expert Selection for Offloaded Mixture-of-Experts Decoding](https://arxiv.org/abs/2610.34721) · 2026 · Direct precedent · Passage

**Finding or proposal**  The authors steer expert selection with a deterministic logical cache and compare paired score differences between the decoding engine and evaluation harness on tasks including IFEval.

**Open test**  With the logical cache and transfer budget fixed, can an extra signal predict whether changing the expert route will help or hurt final task performance?

**Source location**  Section 6.1 on paired decoding comparisons including IFEval

### ARC-42

[Learning When to Think: Adaptive Internal Computation for Reinforcement Learning](https://arxiv.org/abs/2611.10822) · 2026 · Direct precedent · Abstract

**Finding or proposal**  The authors jointly train action and stopping policies and show when ideal state-dependent allocation beats state-independent schedules at the same mean depth.

**Open test**  Under a hard per-request limit with a charge for reading the signal, which observable states still identify when extra computation pays off?

**Source location**  Abstract on state-dependent allocation at matched expected depth

### ARC-43

[Evolving Loop Programs: Discovering How Frozen Transformers Should Loop](https://arxiv.org/abs/2611.41108) · 2026 · Direct precedent · Abstract

**Finding or proposal**  The authors jointly search loop placement, state updates and execution controls offline and retain programs offering different quality and cost tradeoffs.

**Open test**  With the candidate set fixed and online selection costs included, does choosing a program per input still beat the best fixed program?

**Source location**  Abstract on offline search over loop structure, state updates and execution controls

### LA-10

[One Model to Loop Them All: Elastic Latent Recurrence for Language Models](https://arxiv.org/abs/2610.12582) · 2026 · Partial overlap · Passage

**Finding or proposal**  The study compares updated routing with reusing the first pass’s expert choices and weights.

**Open test**  Parameter selection and evidence selection need distinct gain estimates.

**Source location**  ELR · cross-loop route replay

### PG-1783

[DEQ Universal Transformer + Seed-LoRA + Mixture of Depths](https://github.com/openai/parameter-golf/pull/1783) · 2026 · Partial overlap · Reference or lecture notes

**Finding or proposal**  A public engineering submission combines fixed-point iteration with depth selection.

**Open test**  A submission alone cannot replace a paired test of advance predictions about recomputation.

**Source location**  Public engineering submission, PR 1783 description

### ARC-22

[DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products](https://arxiv.org/abs/2502.10297) · 2025 · Partial overlap · Passage

**Finding or proposal**  DeltaProduct updates recurrent state with products of generalized Householder transformations and analyzes finite-precision state tracking.

**Open test**  Whether these updates recover a correct answer after late evidence arrives requires comparing continuation from the old state with replay of affected steps.

**Source location**  DeltaProduct state transition and finite-precision state tracking

### ARC-25

[Optimal Stopping vs Best-of-N for Inference Time Optimization](https://arxiv.org/abs/2510.01394) · 2025 · Partial overlap · Abstract

**Finding or proposal**  The authors study whether to pay for another candidate generation when the reward distribution is unknown.

**Open test**  When further computation changes the state of a single reasoning trajectory, can a sampling rule predict the payoff difference between continuing and answering now?

**Source location**  Abstract on sequential sampling with unknown reward distributions

### ARC-29

[Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999) · 2026 · Partial overlap · Abstract

**Finding or proposal**  In single-block Universal Transformer experiments on Sudoku-Extreme, the authors report that the number of memory tokens affects solution quality and halting depth.

**Open test**  With memory capacity and total computation fixed, which early states identify cases that merit extra iterations?

**Source location**  Abstract on memory tokens and halting in Sudoku-Extreme

### ARC-35

[Spectral Margins and Memory Routing in Looped Transformers](https://arxiv.org/abs/2607.10681) · 2026 · Partial overlap · Abstract

**Finding or proposal**  In a small looped Transformer, the authors observe that a perturbation can grow over one step near a locally stable fixed point.

**Open test**  Whether brief amplification changes a later read or the final answer must be tested along actual trajectories.

**Source location**  Abstract on local stability, carry and transient growth

### ARC-38

[Decoding Looped Transformers Better for (Almost) Free](https://arxiv.org/abs/2610.02185) · 2026 · Partial overlap · Abstract

**Finding or proposal**  LoopCD contrasts early and final predictions or hidden states to guide next-token selection.

**Open test**  Before computing the final pass, can the available passes alone reveal whether continuing is worthwhile?

**Source location**  Abstract on contrastive decoding with early and final recurrent passes

### ARC-39

[Answer Delivery Under a Shared Token Budget: An Audited Study of Stopping and Finalization](https://arxiv.org/abs/2610.26384) · 2026 · Partial overlap · Abstract

**Finding or proposal**  The authors charge a finalization cue to a shared token budget and use ablations to separate its effect from the stopping rule.

**Open test**  After reserving enough budget to deliver an answer, which prefixes justify stopping early and which merit further reasoning?

**Source location**  Abstract on charged finalization cues and delivered answers

### ARC-41

[Early Stopping in Large Reasoning Models: A Survey and Empirical Audit of Efficiency and Reliability](https://arxiv.org/abs/2611.00166) · 2026 · Partial overlap · Abstract

**Finding or proposal**  The authors replay several early stopping methods on common reasoning trajectories and count tokens used for verification and answering.

**Open test**  If computing the stopping signal also changes later generation, does the ranking of methods persist in online execution at equal cost?

**Source location**  Abstract on trajectory replay and token accounting for early stopping

### LA-13

[Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538) · 2017 · Theoretical and methodological background · Abstract

**Finding or proposal**  Sparse gating selects experts per input and separates capacity from compute per example.

**Open test**  Measure the net value of paying to change a route.

**Source location**  Abstract

### ARC-15

[Contraction Theory for Nonlinear Stability Analysis and Learning-based Control: A Tutorial Overview](https://arxiv.org/abs/2110.00675) · 2021 · Theoretical and methodological background · Passage

**Finding or proposal**  The tutorial bounds deviations of disturbed discrete-time trajectories under contraction in a uniformly positive definite metric.

**Open test**  Applying this bound after a reread requires handling discrete block switches and checking whether the final answer changes.

**Source location**  Theorem 2.8 on discrete-time contraction with disturbances

### ARC-19

[How Sparse Attention Approximates Exact Attention? Your Attention is Naturally n^C-Sparse](https://arxiv.org/abs/2404.02690) · 2024 · Theoretical and methodological background · Passage

**Finding or proposal**  Under stated input assumptions, the authors analyze errors in normalized attention weights when only large entries are retained.

**Open test**  The weight error must be propagated through values and downstream computation to decide whether an omission merits replay.

**Source location**  Theorem 6.1 on approximation of normalized attention weights

<a name="group-10"></a>

## Selection costs and attention (7)

### LA-14

[I/O Complexity of Attention, or How Optimal is FlashAttention?](https://proceedings.mlr.press/v235/saha24a.html) · 2024 · Theoretical and methodological background · Abstract

**Finding or proposal**  The paper bounds I/O for exact attention in distinct memory regimes.

**Open test**  Selective approximate reading requires a separate cost analysis.

**Source location**  ICML 2024 · Abstract

### REF-09

[Williams, Waterman and Patterson — Roofline](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/Archive/EECS-2008-134.pdf#page=3) · 2008 · Theoretical and methodological background · Passage

**Finding or proposal**  Roofline combines peak compute throughput, memory bandwidth and operational intensity to bound attainable performance.

**Open test**  Comparing read policies requires their actual data transfers, cache reuse and waiting times.

**Source location**  Berkeley technical report EECS-2008-134, operational intensity and memory bandwidth

### REF-10

[Dean and Barroso — The Tail at Scale](https://research.google/pubs/the-tail-at-scale/) · 2013 · Theoretical and methodological background · Abstract

**Finding or proposal**  The article examines how slow individual operations affect end-to-end latency in distributed services and how to mitigate the tail.

**Open test**  An adaptive-compute evaluation must connect additional actions to queueing and completion times for other requests in the same workload.

**Source location**  Tail latency and variability in large-scale services

### ARC-13

[Attention is Not All You Need: Pure Attention Loses Rank Doubly Exponentially with Depth](https://arxiv.org/abs/2103.03404) · 2021 · Theoretical and methodological background · Passage

**Finding or proposal**  Under weight constraints, a path decomposition shows rapid convergence toward token-uniform outputs in pure self-attention without skip connections or feedforward layers.

**Open test**  With residual and expert branches present, when does the signal that distinguishes useful actions actually decay?

**Source location**  Path decomposition and rank collapse without skip connections or MLPs

### ARC-17

[Fast Attention Requires Bounded Entries](https://arxiv.org/abs/2302.13214) · 2023 · Theoretical and methodological background · Passage

**Finding or proposal**  Under conditions including logarithmic dimension, the authors relate attainable runtimes for approximate attention to input entry magnitudes.

**Open test**  Turning a complexity bound into an action deadline requires readout cost, evidence transfer and available parallelism.

**Source location**  Bounded-entry approximation algorithm and conditional time lower bound

### ARC-20

[On Fine-Grained I/O Complexity of Attention Backward Passes](https://arxiv.org/abs/2410.09397) · 2024 · Theoretical and methodological background · Passage

**Finding or proposal**  The paper studies data movement for attention backward passes in a memory hierarchy and examines restrictions on sparse matrix multiplication.

**Open test**  The payoff from early retrieval at inference depends on the forward access pattern and whether transfer finishes before the action.

**Source location**  Red-blue pebble model and sparse semiring matrix multiplication

### ARC-32

[Approaching I/O-optimality for Approximate Attention](https://arxiv.org/abs/2605.23751) · 2026 · Theoretical and methodological background · Passage

**Finding or proposal**  The paper studies how to reduce transfers for approximate attention under a memory hierarchy and an elementwise additive error criterion.

**Open test**  Determining how late block selection can wait requires accounting jointly for available bandwidth, selection cost and the deadline.

**Source location**  Elementwise additive error criterion and fast-memory I/O model

<a name="group-11"></a>

## Mathematical and evaluation tools (30)

### REF-02

[Let’s Verify Step by Step](https://cdn.openai.com/improving-mathematical-reasoning-with-process-supervision/Lets_Verify_Step_by_Step.pdf) · 2023 · Partial overlap · Abstract

**Finding or proposal**  The study compares process and outcome supervision and explores active selection of reasoning steps for annotation.

**Open test**  Scoring labeled steps and predicting the net value of an extra step online require different evaluations.

**Source location**  Process supervision, active learning and best-of-N selection

### REF-03

[Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](https://cdn.openai.com/pdf/34f2ada6-870f-4c26-9790-fd8def56387f/CoT_Monitoring.pdf) · 2025 · Partial overlap · Abstract

**Finding or proposal**  The study examines how monitoring reasoning can reveal reward hacking and how optimizing against a monitor can make such behavior harder to detect.

**Open test**  Once a monitor guides decisions, its ability to predict the payoff of the next action needs a fresh test.

**Source location**  Monitoring experiments and the risk of obfuscation

### REF-06

[Nisan and Wigderson — Rounds in Communication Complexity Revisited](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NOAM/ROUNDS/SICOMP/FINAL/final.pdf) · 1993 · Partial overlap · Abstract

**Finding or proposal**  The paper studies communication under round limits and shows that removing an interaction round can substantially change the required communication.

**Open test**  Transferring a separation to repeated retrieval requires identifying the parties, their private inputs and the messages they can exchange.

**Source location**  Abstract, exponential gap between k and k − 1 rounds

### REF-17

[Deshpande et al. — Matrix Approximation and Projective Clustering via Volume Sampling](https://theoryofcomputing.org/articles/v002a012/v002a012.pdf) · 2006 · Partial overlap · Passage

**Finding or proposal**  Sampling probabilities are updated using squared row residuals outside the current subspace, with an expected low-rank approximation bound under the stated sample sizes.

**Open test**  A retrieval policy must obtain residual information cheaply and connect changes in matrix approximation error to final answers.

**Source location**  Theorem 1.2, adaptive row sampling and expected squared Frobenius error

### REF-01

[Muthukrishnan — Data Streams: Algorithms and Applications](https://www.researchwithrutgers.org/en/publications/data-streams-algorithms-and-applications/) · 2005 · Theoretical and methodological background · Abstract

**Finding or proposal**  The survey treats sequential data processing with limited memory, separating pass count, space and approximation accuracy.

**Open test**  A comparison of early storage and later rereading must specify whether the source remains accessible and what another pass costs.

**Source location**  2005 survey abstract, Rutgers record

### FM-129

[Exponential State Costs for Two-Way Automata](https://github.com/openai/math/blob/main/lean/docs/129.md) · 2026 · Theoretical and methodological background · Passage

**Finding or proposal**  The formalization covers large state costs of operations such as complementing two-way automata.

**Open test**  Transferring the bound to attention would require a reduction.

**Source location**  Formalization scope · 129

### FM-139

[Subpolynomial Query Complexity for Log-Concave Sampling](https://github.com/openai/math/blob/main/lean/docs/139.md) · 2026 · Theoretical and methodological background · Passage

**Finding or proposal**  This result prices exact value and gradient queries in an adaptive sampling problem.

**Open test**  Physical memory traffic needs separate accounting.

**Source location**  Formalization scope · 139

### FM-140

[Memory–Sample Lower Bounds for Noiseless Gaussian Regression](https://github.com/openai/math/blob/main/lean/docs/140.md) · 2026 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  This line of work connects finite memory and precision to sample requirements for noiseless Gaussian regression.

**Open test**  An independent mapping from model state to the storage constraint is required.

**Source location**  Formalization scope · 140

### REF-04

[Alur et al. — Hybrid Automata](https://www.cis.upenn.edu/~alur/Hybrid93.html) · 1993 · Theoretical and methodological background · Abstract

**Finding or proposal**  Hybrid automata describe discrete mode switches and continuous evolution within one system.

**Open test**  A particular inference procedure still needs explicit switching conditions, readable states and writeback rules.

**Source location**  Hybrid automata and discrete transitions between modes

### REF-05

[Lamport — The TLA+ Hyperbook](https://lamport.azurewebsites.net/tla/hyperbook.html) · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  The manual uses state variables, initial conditions and next-state relations to specify allowable executions and reason about their properties.

**Open test**  Testing whether replay restores behavior requires a precise list of observable caches, counters and outputs.

**Source location**  Specification of initial states, next-state actions and invariants

### REF-11

[CompCert C — Semantic Preservation](https://compcert.org/man/manual001.html) · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  The manual states compiler correctness in terms of observable behavior and explains how semantic preservation is established across compilation passes.

**Open test**  Cache replay needs its own observable behavior and a relation between the original and recomputed executions.

**Source location**  CompCert C manual, semantic preservation and compiler correctness

### REF-12

[Jiang, Sontag and Wang — Discrete-Time Input-to-State Stability](https://sontaglab.org/FTPDIR/dt-iss-ifac.pdf) · 1999 · Theoretical and methodological background · Passage

**Finding or proposal**  Under the stated Lyapunov conditions, a decaying term for the initial state and a term for input magnitude bound the state of a discrete-time system.

**Open test**  Comparing two reasoning paths after a correction needs bounds on their separation and on readout sensitivity to that separation.

**Source location**  ISS Lyapunov sufficient condition and the state bound in terms of initial state and input norm

### REF-13

[Greenbaum, Pták and Strakoš — Any Nonincreasing Convergence Curve Is Possible for GMRES](https://epubs.siam.org/doi/10.1137/S0895479894275030) · 1996 · Theoretical and methodological background · Passage

**Finding or proposal**  For GMRES, a matrix with prescribed eigenvalues and an initial residual can realize a prescribed positive nonincreasing sequence of residual norms.

**Open test**  The construction limits spectrum-only forecasts of iterative progress. Model stopping still depends on the task payoff from further computation.

**Source location**  Main existence theorem for prescribed GMRES residual norms and eigenvalues

### REF-16

[Bayer, Bürger and Allgöwer — Incremental Input-to-State Stability in Discrete Time](https://skoge.folk.ntnu.no/prost/proceedings/ecc-2013/data/papers/0403.pdf) · 2013 · Theoretical and methodological background · Passage

**Finding or proposal**  Under incremental Lyapunov conditions, the distance between two trajectories is controlled by initial-state and input differences.

**Open test**  To compare rereading and replay, first establish that both executions share the same dynamics with different inputs.

**Source location**  Incremental ISS definition and sufficient condition using a two-state Lyapunov function

### REF-18

[Bhatnagar and Bezáková — Coupling](https://simons.berkeley.edu/sites/default/files/docs/4191/coupling.pdf) · 2016 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  The notes characterize total variation distance as the minimum disagreement probability over couplings of two distributions.

**Open test**  To infer multi-step output differences, conditional distributions must be controlled along histories that have yet to diverge.

**Source location**  Lecture notes, coupling characterization of total variation distance

### REF-20

[Cambridge Statistical Laboratory — The Rao–Blackwell Theorem](https://www.statslab.cam.ac.uk/~rrw1/stats/S03.pdf) · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  Under squared loss, conditioning an estimator on a sufficient statistic weakly reduces its mean squared error.

**Open test**  Even when estimation error falls, the conditional ranking of two actions may stay the same.

**Source location**  Lecture notes, Rao–Blackwell theorem and the law of total variance

### REF-21

[den Hollander — Probability Theory: The Coupling Method](https://mathematicaster.org/teaching/lcs22/hollander_coupling.pdf) · 2012 · Theoretical and methodological background · Passage

**Finding or proposal**  A maximal coupling attains total variation as the probability of unequal draws. Measurable maps cannot increase this distance.

**Open test**  A paired comparison needs the actual joint construction of the two outcomes. Maximal coupling gives an extremal construction.

**Source location**  Theorem 2.12 and Corollary 2.9, maximal coupling and measurable maps

### ARC-01

[Joint Spectral Radius and Path-Complete Graph Lyapunov Functions](https://arxiv.org/abs/1111.3427) · 2011 · Theoretical and methodological background · Passage

**Finding or proposal**  Path-complete graphs certify stability of switched matrix systems through Lyapunov inequalities on their edges.

**Open test**  Deciding whether one more loop corrects an answer requires linking state changes to a finite-step readout and its cost.

**Source location**  Path-complete graph definition and Lyapunov inequalities on edges

### ARC-03

[A useful variant of the Davis–Kahan theorem for statisticians](https://arxiv.org/abs/1405.0680) · 2014 · Theoretical and methodological background · Passage

**Finding or proposal**  The paper bounds eigenspace estimation error using a population eigenvalue gap and the size of a matrix perturbation.

**Open test**  To guarantee unchanged block or expert selection, one must also check whether subspace error can erase the score margin between candidates.

**Source location**  Davis–Kahan variant for symmetric matrices with a population eigenvalue gap

### ARC-04

[Approximating Nash Equilibria and Dense Subgraphs via an Approximate Version of Carathéodory's Theorem](https://arxiv.org/abs/1406.2296) · 2014 · Theoretical and methodological background · Passage

**Finding or proposal**  An approximate Carathéodory theorem bounds the error of approximating a convex combination by an average of a small number of vectors in a specified norm.

**Open test**  If experts must be chosen before computing their outputs, how can a suitable subset be found cheaply enough to meet the error target?

**Source location**  Approximate Carathéodory theorem for finite p at least two

### ARC-05

[A New Selection Operator for the Discrete Empirical Interpolation Method -- improved a priori error bound and extensions](https://arxiv.org/abs/1505.00370) · 2015 · Theoretical and methodological background · Passage

**Finding or proposal**  Q-DEIM selects observation coordinates by pivoted QR and reconstructs a vector in a given basis.

**Open test**  If coordinates are retained for a future query, does reconstruction error predict the final accuracy benefit of that selection?

**Source location**  Q-DEIM coordinate selection by pivoted QR and interpolation formula

### ARC-06

[Generalization in Adaptive Data Analysis and Holdout Reuse](https://arxiv.org/abs/1506.02629) · 2015 · Theoretical and methodological background · Passage

**Finding or proposal**  The paper studies how to bound generalization error when previous holdout results guide the choice of the next analysis.

**Open test**  After accounting for repeated testing, independent verification must still measure whether a mark increases valid findings per source.

**Source location**  Adaptive holdout reuse and approximate max-information

### ARC-07

[Fast Learning Requires Good Memory: A Time-Space Lower Bound for Parity Learning](https://arxiv.org/abs/1602.05161) · 2016 · Theoretical and methodological background · Abstract

**Finding or proposal**  In the parity learning setting studied, an algorithm needs either quadratic memory or exponentially many samples.

**Open test**  When a model can reread inputs or keep a sketch, the cost of recovering information after a missed write needs a separate analysis.

**Source location**  Abstract on learning parity with limited memory

### ARC-09

[Tight Space-Approximation Tradeoff for the Multi-Pass Streaming Set Cover Problem](https://arxiv.org/abs/1703.01847) · 2017 · Theoretical and methodological background · Abstract

**Finding or proposal**  The streaming set cover results relate the number of passes, memory and approximation quality.

**Open test**  Applying this tradeoff to repeated model reads requires accounting for how parallel access and intermediate sketches change the cost of a missed read.

**Source location**  Abstract on passes, memory and approximation in streaming set cover

### ARC-10

[Selective Classification for Deep Neural Networks](https://arxiv.org/abs/1705.08500) · 2017 · Theoretical and methodological background · Passage

**Finding or proposal**  SGR uses labeled data to choose a confidence threshold and control classification risk among accepted examples under its assumptions.

**Open test**  Identifying inputs that benefit most from more computation also requires comparing actual scores from stopping and continuing on the same inputs.

**Source location**  SGR algorithm and binomial risk bounds for accepted samples

### ARC-11

[Computing the Kreiss Constant of a Matrix](https://arxiv.org/abs/1907.06537) · 2019 · Theoretical and methodological background · Abstract

**Finding or proposal**  The paper develops numerical algorithms for computing Kreiss constants that characterize transient matrix amplification.

**Open test**  Which amplification changes a finite-loop readout depends on reachable states, perturbation directions and the output map.

**Source location**  Abstract on global algorithms for computing Kreiss constants

### ARC-16

[Game-theoretic statistics and safe anytime-valid inference](https://arxiv.org/abs/2210.01948) · 2022 · Theoretical and methodological background · Passage

**Finding or proposal**  The authors describe test martingales and e-processes that keep sequential evidence valid at data-dependent stopping times.

**Open test**  Even when optional stopping is statistically valid, how much computation can early termination save while preserving correct answers?

**Source location**  Test martingales and e-processes for anytime-valid inference

### ARC-26

[Softmax is 1/2-Lipschitz: A tight bound across all ℓp norms](https://arxiv.org/abs/2510.23012) · 2025 · Theoretical and methodological background · Abstract

**Finding or proposal**  The paper proves that standard softmax has a sharp global Lipschitz constant of one half for every p-norm with p ≥ 1.

**Open test**  If a small score change swaps a selected expert, the resulting output change from switching the set needs a separate bound.

**Source location**  Abstract on the sharp softmax Lipschitz constant across p-norms

### ARC-27

[Sample Complexity of Agnostic Multiclass Classification: Natarajan Dimension Strikes Back](https://arxiv.org/abs/2511.12659) · 2025 · Theoretical and methodological background · Abstract

**Finding or proposal**  The authors give multiclass sample complexity bounds involving both Natarajan and DS dimensions.

**Open test**  Estimating sample needs for input-dependent expert selection still requires specifying the policy class and the actual loss from choosing a wrong expert.

**Source location**  Abstract on agnostic multiclass sample complexity

### ARC-28

[Schur-MI: Fast Mutual Information for Robotic Information Gathering](https://arxiv.org/abs/2602.12346) · 2026 · Theoretical and methodological background · Passage

**Finding or proposal**  Schur-MI uses Schur complements and reusable intermediate results to speed up mutual information calculations for robotic sensing with Gaussian processes.

**Open test**  Whether a location with high mutual information merits an early mark depends on how that mark changes downstream actions and scores.

**Source location**  Gaussian process mutual information via a Schur complement factorization

<a name="group-12"></a>

## Authority and mechanism identification (5)

### PS-A01

[Aaron Fisher, Cynthia Rudin and Francesca Dominici · All Models Are Wrong, but Many Are Useful](https://www.jmlr.org/papers/v20/18-760.html) · 2019 · Partial overlap · Abstract

**Finding or proposal**  Well-performing models can rely on different variables. The authors study the range of variable importance in a specified model class, a statistical precedent for the same-answer question.

**Open test**  Swap marks between equally successful models to test whether reliance on different variables yields complementary discoveries.

**Source location**  JMLR 20(177), abstract

### PS-A02

[Mrinank Sharma et al. · Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548) · 2023 · Partial overlap · Abstract

**Finding or proposal**  The models studied could accommodate user opinions. Separate expressed opinion from factual evidence when examining why an answer changed.

**Open test**  Vary the partner’s stated preference independently of evidence quality at the mark to identify what drives revisions.

**Source location**  arXiv 2310.13548, abstract

### PS-A03

[Philippe Laban et al. · Are You Sure? Challenging LLMs Leads to Performance Drops in the FlipFlop Experiment](https://arxiv.org/abs/2311.08596) · 2024 · Partial overlap · Abstract

**Finding or proposal**  A bare challenge could trigger a change of answer and lower average accuracy in these classification tasks. Count corrections separately from newly introduced errors.

**Open test**  Compare bare challenges with location-bearing ones at equal cost, counting corrections and newly introduced errors separately.

**Source location**  arXiv 2311.08596v2, abstract

### PS-A05

[Junhyuk Choi et al. · Belief in Authority: Impact of Authority in Multi-Agent Evaluation Framework](https://arxiv.org/abs/2601.04790) · 2026 · Partial overlap · Abstract

**Finding or proposal**  The preprint reports different effects of authority roles and separates persistence by the designated authority from conformity by others. Its setup differs from relabelling a fixed utterance.

**Open test**  Change speaker identity with message and location fixed, then vary location with identity fixed to separate deference from cue value.

**Source location**  arXiv 2601.04790, abstract

### PS-A04

[Atticus Geiger et al. · Causal Abstraction: A Theoretical Foundation for Mechanistic Interpretability](https://www.jmlr.org/papers/v26/23-0058.html) · 2025 · Theoretical and methodological background · Abstract

**Finding or proposal**  The framework links levels of description through interventions. Applying it here calls for explicit variables, permissible changes and the relations they are expected to preserve.

**Open test**  Specify what erasure, location swaps and speaker changes should preserve, then test whether the proposed mechanism predicts those interventions.

**Source location**  JMLR 26(83), abstract

<a name="group-13"></a>

## Subject, discourse and knowledge (12)

### LA-15

[Gérard Wajcman · The Hysteric’s Discourse](https://www.lacan.com/hystericdisc.htm) · 1982 · Theoretical and methodological background · Passage

**Finding or proposal**  Wajcman analyses how a question addressed to authority can elicit knowledge while leaving part of the questioner’s position unaccounted for.

**Open test**  Testing knowledge production calls for an independent criterion of novelty and verification.

**Source location**  Opening discussion of questioning and the production of knowledge

### PS-L01

[Jacques Lacan · Le mythe individuel du névrosé](https://www.freud-lacan.com/documents-ged/le-mythe-individuel-du-nevrose-ou-poesie-et-verite-dans-la-nevrose/) · 1953 · Theoretical and methodological background · Passage

**Finding or proposal**  Lacan reads an earlier generation’s debts and marriage choices alongside a later repayment scenario. Some relations recur in transformed roles despite changes of people and objects. This is a structural case reading.

**Open test**  Specify in advance which transformations preserve a relation, then test whether a mark reveals it in unseen dialogues.

**Source location**  Rat Man discussion, double dette

### PS-L02

[Jacques Lacan · The Function and Field of Speech and Language in Psychoanalysis](https://web.english.upenn.edu/~cavitch/pdf-library/Lacan_Function_and_Field_of_Speech.pdf#page=23) · 1953 · Theoretical and methodological background · Passage

**Finding or proposal**  Early Lacan situates symptoms in interpretable relations of speech and symbolism. His account of how a symptom acquires meaning cannot be applied from word frequencies alone.

**Open test**  Hold wording and location fixed while varying the conversational relationship to test whether the same utterance functions differently.

**Source location**  Rome report, English translation, PDF pp. 23 and 30

### PS-L03

[Jacques Lacan · Le Séminaire III · Les psychoses · 21 March 1956](https://recherche-lacan.gnipl.fr/2013/08/07/liii-les-psychoses-1955-1956-lecon-du-21-mars-1956/) · 1956 · Theoretical and methodological background · Passage

**Finding or proposal**  A subject can sustain an unformulated question through a position and a course of conduct. Counting interrogative sentences captures only surface form.

**Open test**  Seal the mark before a question is articulated and have independent judges check whether the eventual question yields a new result.

**Source location**  21 March 1956, question secrète, question bâillonnée

### PS-L04

[Jacques Lacan · Le Séminaire III · Les psychoses · 11 April 1956](https://ecole-lacanienne.net/wp-content/uploads/2016/04/seminaire_seminario_transcription_ALI_1953_1957-1.pdf#page=1224) · 1956 · Theoretical and methodological background · Passage

**Finding or proposal**  Returning to hysteria, Lacan centres the question on a signifier whose meaning remains enigmatic. The difficulty concerns how a subject situates itself.

**Open test**  Compare marks with equally rare or obscure words to rule out selection driven solely by lexical rarity.

**Source location**  11 April 1956, the hysterical question, French transcript

### PS-L05

[Jacques Lacan · The Insistence of the Letter in the Unconscious](https://web.english.upenn.edu/~cavitch/pdf-library/Lacan_Insistence_of_the_Letter_in_the_Unconscious.pdf#page=26) · 1957 · Theoretical and methodological background · Passage

**Finding or proposal**  Lacan relates symptom formation to metaphoric substitution and the movement of desire to metonymy. This theoretical use of rhetoric gives no symptom test based on figures of speech.

**Open test**  Specify cross-text references and neighboring cues in advance, then test whether following those links yields new evidence.

**Source location**  English translation, pp. 136–137

### PS-L06

[Jacques Lacan · Le Séminaire VI · Le désir et son interprétation](https://ecole-lacanienne.net/wp-content/uploads/2016/04/seminaire_seminario_transcription_ALI_1958_1963.pdf#page=299) · 1959 · Theoretical and methodological background · Passage

**Finding or proposal**  Lacan contrasts sustaining desire as unsatisfied in hysteria with sustaining it as impossible in obsession. This historical distinction about desire cannot classify people by gender or action counts.

**Open test**  Interpret persistent questioning only after separating unsolvable tasks from solvable tasks with no solution found yet.

**Source location**  Hamlet discussion, French transcript, PDF p. 299

### PS-L07

[Jacques Lacan · Seminar IX · Identification](https://lacanianworksexchange.net/wp-content/uploads/2023/06/19611115LacanIdentificationSeminarIXtranslatedintoEnglishbyBenHoosonDecember2022.pdf#page=186) · 1962 · Theoretical and methodological background · Passage

**Finding or proposal**  The torus depicts repeated demands and an uncounted circuit. Lacan also discusses seeking sanction for desire in the Other’s demand. The diagram supplies no estimable psychological parameter on its own.

**Open test**  The diagram supplies no dialogue coordinates. First specify observable actions that could distinguish the two cycles.

**Source location**  14 March 1962, B. Hooson translation, PDF pp. 181 and 186

### PS-L08

[Adrian Johnston · Jacques Lacan](https://plato.stanford.edu/entries/lacan/) · 2026 · Theoretical and methodological background · Secondary source

**Finding or proposal**  In being addressed to someone, a need enters shared conventions and can carry a demand for response and love. Desire may persist after a specific need is met. In the formula of fantasy, objet petit a is the object-cause of desire.

**Open test**  The cause of desire cannot be identified with a highlighted word. Test separately how location, referent and the other party’s response affect exploration.

**Source location**  Stanford Encyclopedia of Philosophy, §§2.4.1 and 2.4.3

### PS-L09

[Derek Hook · Revisiting the Master-Signifier, or, Mandela and Repression](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.02028/full) · 2016 · Theoretical and methodological background · Secondary source

**Finding or proposal**  A master signifier may provisionally fix meaning and anchor the authority of other claims. Its function in context matters. Neither token identity nor frequency nor an attention peak alone establishes that role.

**Open test**  Hold evidence fixed and vary attribution and location separately to distinguish authority effects from the value of the marked passage.

**Source location**  Discussion of points of fixity and authority

### PS-L10

[Hub Zwart · Lacan’s Dialectics of Knowledge Production](https://link.springer.com/article/10.1007/s10699-022-09832-6) · 2022 · Theoretical and methodological background · Secondary source

**Finding or proposal**  In this discourse diagram a divided subject addresses a position of authority, potentially eliciting knowledge. Participants can change positions. A clinical judgement about the questioner does not follow.

**Open test**  Translate knowledge production in the discourse schema into new claims a third party can check, then compare with unprompted discussion at equal cost.

**Source location**  Online publication, discourse of the hysteric and four positions

### PS-L11

[Jacques Lacan, trans. Qin Wei and Huo Datong · 拉康访谈录 · Interview with Jacques Lacan](https://ptext.nju.edu.cn/info/1180/5598.htm) · Theoretical and methodological background · Passage

**Finding or proposal**  This Chinese translation connects repression with discourse already articulated in language. Separate the introduction, the interviewer’s objections and Lacan’s responses.

**Open test**  When using an interview, identify marks by interviewer, respondent and translator separately so editorial input does not count as an interactive discovery.

**Source location**  Nanjing University, Chinese translation, opening exchange on repression and speech

<a name="group-14"></a>

## Language, pragmatics and dialogue (7)

### PS-G05

[E. A. Schegloff, G. Jefferson and H. Sacks · The Preference for Self-Correction in the Organization of Repair in Conversation](https://www.cambridge.org/core/journals/language/article/preference-for-selfcorrection-in-the-organization-of-repair-in-conversation/5549B861FDE7180B75FA5C382821875E) · 1977 · Partial overlap · Abstract

**Finding or proposal**  Participants initiate repair when speaking, hearing or understanding runs into trouble. Tracking who flags a problem and who resolves it gives a conversational explanation for some repetition.

**Open test**  Who initiates and completes repair can be coded, but the effect of the indicated location on independently scored corrections still needs testing.

**Source location**  Language 53, pp. 361–382, abstract

### PS-G01

[Roman Jakobson · Two Aspects of Language and Two Types of Aphasic Disturbances](https://web.mit.edu/morrishalle/pubworks/papers/1956_Jakobson_Halle_Fundamentals_of_Language.pdf#page=92) · 1956 · Theoretical and methodological background · Passage

**Finding or proposal**  Selection and substitution rely on similarity, combination on contiguity. This frames two operations behind metaphor and metonymy. The original clinical discussion concerned aphasia.

**Open test**  Vary alternatives at the marked word and the adjacent context separately to see which changes the next choice.

**Source location**  Fundamentals of Language, Part II, §V

### PS-G02

[Émile Benveniste · Subjectivity in Language](https://web.vu.lt/flf/n.kersyte/files/2023/02/Benveniste-Emile_Subjectivity-in-Language.pdf#page=2) · 1958 · Theoretical and methodological background · Passage

**Finding or proposal**  In an utterance, “I” indexes its speaker. As turns change, the earlier “you” can become “I”. This supplies a linguistic basis for positions in dialogue.

**Open test**  After a speaker change, resolve the referent of “here” before comparing how accurately the mark was received.

**Source location**  English translation, pp. 224–225

### PS-G03

[Cahiers pour l’Analyse digital edition · Subject of the Enunciation / Subject of the Statement](https://cahiers.kingston.ac.uk/concepts/subject-of-the-statement-enunciation.html) · Theoretical and methodological background · Secondary source

**Finding or proposal**  Distinguish what is stated, the grammatical subject, the act of speaking and the theorized subject of enunciation. Pronouns identify some positions without revealing all motives.

**Open test**  Annotate grammatical subject, speaker and location selector separately so pronouns do not stand in for the source of a decision.

**Source location**  Concept entry, opening distinction

### PS-G04

[Mitchell Green · Speech Acts](https://plato.stanford.edu/entries/speech-acts/) · 2020 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  What an utterance says can be distinguished from what the speaker does with it. A question can seek information, request action or indirectly issue a challenge.

**Open test**  Hold location and evidence fixed while varying question, suggestion and command to distinguish compliance from cue use.

**Source location**  Stanford Encyclopedia of Philosophy, §§2.1 and 3.4

### PS-G06

[Brynjar Halldorsson · “Please Help Me” · Excessive Reassurance Seeking as an Interpersonal Process in OCD and Health Anxiety](https://researchportal.bath.ac.uk/en/studentTheses/please-help-me-excessive-reassurance-seeking-as-an-interpersonal-/) · 2015 · Theoretical and methodological background · Abstract

**Finding or proposal**  The thesis studies reassurance seeking alongside support seeking. Similar questions can invite different responses, so the intended role of the other person matters.

**Open test**  For the same location, distinguish requests for confirmation, support and fresh evidence.

**Source location**  University of Bath thesis, abstract, study 2

### PS-G07

[Shima Ghahari et al. · Pragmatic Competency and Obsessive-Compulsive Disorder](https://pubmed.ncbi.nlm.nih.gov/28013441/) · 2017 · Theoretical and methodological background · Abstract

**Finding or proposal**  A comparison reported differences on some communication subscales but no significant group difference in pragmatic recognition or overall production. Non-significance does not establish equivalence.

**Open test**  The clinical groups were not a cue manipulation. Claims of equivalent cue effects require a prespecified equivalence margin.

**Source location**  Abstract, recognition and production

<a name="group-15"></a>

## History and philosophy (13)

### PS-H01

[William Cullen · First Lines of the Practice of Physic](https://www.scielo.br/j/rlpf/a/PFKZw3RdBnvypTMdfRcgDVv/?lang=en) · 1785 · Theoretical and methodological background · Passage

**Finding or proposal**  Cullen grouped disturbances of sensation or motion without primary fever or a local cause under a broad class of nervous diseases. This eighteenth-century category included spasms.

**Open test**  This early classification does not address how two people share a pointer or verify a discovery.

**Source location**  Part II, §§1090–1092, reprinted in 2010

### PS-H02

[Pierre Janet · Les Névroses](https://fr.wikisource.org/wiki/Les_N%C3%A9vroses_%28Janet%29/Deuxi%C3%A8me_Partie/Chapitre_V) · 1909 · Theoretical and methodological background · Passage

**Finding or proposal**  Janet located neurosis in the developing part of a function, especially the ability to adjust conduct to new internal or external circumstances. Familiar routines can remain intact.

**Open test**  Testing whether a location cue aids adaptation requires separate comparisons on unfamiliar and practiced tasks.

**Source location**  Deuxième partie, chapitre V, §4

### PS-H03

[Alfred Adler · Problems of Neurosis. A Book of Case-Histories](https://adler.school/archivo/adler/original/1929%20Problems%20of%20Neurosis) · 1929 · Theoretical and methodological background · Passage

**Finding or proposal**  Adler asked what style of life a symptom sustains. In his case interpretations, avoiding a test may protect a sense of superiority and lessen the threat of defeat. This functional reading does not imply deliberate feigning.

**Open test**  To distinguish avoidance from a shortcut, test whether moving to the marked location improves completion of the original task.

**Source location**  Ch. I, opening and final paragraphs, and ch. V on private logic

### PS-H04

[Daryl Sharp on C. G. Jung · Jung Lexicon](https://www.jungpage.org/learn/jung-lexicon) · 1991 · Theoretical and methodological background · Secondary source

**Finding or proposal**  Sharp presents Jung’s account of conflict and dissociation within the personality as complexes become active. A symptom can also represent an attempt to restore balance, which may fail.

**Open test**  Self-regulation is an interpretive lens. Partner cues and unaided correction need a separate outcome comparison.

**Source location**  Entry on neurosis, citing Collected Works 17 §204 and 18 §§383, 389

### PS-H05

[Erich Fromm · The Psychology of Normalcy](https://fromm-online.org/wp-content/uploads/fromm-titles/1954a-eng.pdf#page=2) · 1954 · Theoretical and methodological background · Passage

**Finding or proposal**  Fromm distinguished socially patterned limitations from manifest individual neurosis. Social acceptance can mask limitations, so conformity alone cannot establish health.

**Open test**  Consensus can preserve a shared error. Score the joint answer against independent evidence.

**Source location**  Dissent 1, pp. 140–142

### PS-H06

[Paul Tillich, via Boston University’s Paul Tillich Resources · The Courage to Be](https://people.bu.edu/wwildman/tillich/resources/review_tillich-paul_couragetobe.htm) · 1952 · Theoretical and methodological background · Secondary source

**Finding or proposal**  Tillich treats existential anxiety as part of the human condition. His account of neurosis describes a response that seeks safety by restricting self-affirmation to a narrow, fixed set of conditions.

**Open test**  Narrowing a search may conserve resources. Compare both missed and verified findings at equal cost.

**Source location**  Review by JL of the 2000 edition, discussing pp. 68–69

### PS-H07

[Viktor E. Frankl · Man’s Search for Meaning](https://www.panarchy.org/frankl/meaning.html) · 1962 · Theoretical and methodological background · Passage

**Finding or proposal**  Frankl linked one class of neuroses to value conflicts and a frustrated search for meaning. He explicitly cautioned that conflict, suffering or asking about meaning need not indicate illness.

**Open test**  A question’s personal significance and its yield of independently checkable new claims need separate evidence.

**Source location**  Part II, Existential Frustration and Noögenic Neuroses, online excerpt

### PS-H08

[Georges Canguilhem · The Normal and the Pathological](https://www.ias-research.net/wp-content/uploads/2018/02/Canguilhem_Normal_Pathological.pdf#page=12) · 2009 · Theoretical and methodological background · Passage

**Finding or proposal**  Canguilhem asks whether a person can revise existing norms and establish new ones as circumstances change. This is a philosophical account of health and pathology in general, with no specific definition of neurosis.

**Open test**  If a cue changes participants’ criteria for success, retain a separate evaluation rule fixed before the interaction.

**Source location**  Knowledge of Life, ch. 6, English edition, pp. 132–133

### PS-H09

[Ivan P. Pavlov · Conditioned Reflexes](https://psychclassics.yorku.ca/Pavlov/lecture17) · 1927 · Theoretical and methodological background · Passage

**Finding or proposal**  Pavlov reported that as a dog faced increasingly similar circles and ellipses, it lost earlier discriminations and became agitated. He used the term neurosis for this result in an animal experiment.

**Open test**  No partner supplied a mark in this animal study. Match stimulus discriminability in a location-cue experiment.

**Source location**  Lecture XVII, pp. 290–292, Shenger-Krestovnikova’s experiment

### PS-H10

[Susan Mineka and John F. Kihlstrom · Unpredictable and Uncontrollable Events: A New Perspective on Experimental Neurosis](https://www.ocf.berkeley.edu/~jfkihlstrom/PDFs/1970s/1978/Mineka%26K_ExpNeurosis78.pdf#page=1) · 1978 · Theoretical and methodological background · Passage

**Finding or proposal**  Revisiting animal studies, the authors proposed that important events became unpredictable or uncontrollable. This competing account distinguishes a loss of prior predictability from its absence from the outset.

**Open test**  Separate cues that were never informative from cues that lost their reliability to test the effect of interaction history.

**Source location**  Journal of Abnormal Psychology 87, pp. 256, 261–263

### PS-P01

[Michel Foucault · Maladie mentale et personnalité](https://philosophie.universite.tours/documents/1954_Michel_Foucault.pdf#page=46) · 1954 · Theoretical and methodological background · Passage

**Finding or proposal**  In his early book, Foucault relates some accounts of regression to a discontinuity between childhood education and adult life. This historical argument has a restricted target.

**Open test**  If communication rules change from training to evaluation, isolate that change before attributing an effect to the mark.

**Source location**  First edition, pp. 84–85, specifically regression

### PS-P02

[Jean-Paul Sartre · Jean-Paul Sartre répond](https://www.pileface.com/sollers/IMG/pdf/Sartre_repond_in_Arc.pdf#page=3) · 1966 · Theoretical and methodological background · Passage

**Finding or proposal**  Sartre allows that a neurotic structure can precede the reflective subject. He then asks how analyst and patient might create a new situation through what they do in transference.

**Open test**  Compare live exchange with a length-matched replay to test whether reciprocal responses produce new checkable results.

**Source location**  L’Arc 30, La psychanalyse et la notion de sujet, transcript pp. 3–4

### PS-P03

[Slavoj Žižek · The Parallax View](https://www.lacan.com/zizparallax.htm) · 2006 · Theoretical and methodological background · Passage

**Finding or proposal**  Žižek links a shift in perspective to how the object itself appears. This motivates a question about viewpoints. Agreement between algorithms cannot establish his ontological claim.

**Open test**  Vary vantage point while holding available evidence fixed, then test whether the perspectives catch complementary errors.

**Source location**  Excerpt on subject, object and parallax

<a name="group-16"></a>

## Psychoanalysis and classification (14)

### PS-C01

[American Psychological Association · APA Dictionary of Psychology · neurosis](https://dictionary.apa.org/neurosis) · 2018 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  The historical umbrella describes substantial anxiety or other distress. The entry also gives a psychoanalytic account of conflict, a different level of explanation.

**Open test**  The historical entry gives no way to compare actions before and after a location cue.

**Source location**  Entry, updated 19 April

### PS-C02

[American Psychological Association · APA Dictionary of Psychology · neuroticism](https://dictionary.apa.org/neuroticism) · 2018 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  In the Big Five, neuroticism is a dimensional personality trait. A scale score establishes neither a diagnosis nor a Lacanian structure.

**Open test**  Trait scores cannot replace trial-level records of who marked which location and what the recipient checked next.

**Source location**  Entry, sense 3

### PS-C03

[World Health Organization · ICD-11 Reference Guide](https://icdcdn.who.int/icd11referenceguide/en-2025-01/refguide.pdf#page=430) · 2025 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  ICD-10 F40–F48 was a block covering several conditions. Compare groupings and individual entities across editions before interpreting a historical label.

**Open test**  The crosswalk aligns terminology only. An interaction study must separately specify how to measure actions and outcomes.

**Source location**  §3.15, Table 1, ICD-10 F40–F48, printed p. 428

### PS-C04

[World Health Organization · Clinical Descriptions and Diagnostic Requirements for ICD-11 Mental, Behavioural and Neurodevelopmental Disorders](https://www.who.int/publications/i/item/9789240077263) · 2024 · Theoretical and methodological background · Reference or lecture notes

**Finding or proposal**  The manual distinguishes anxiety or fear-related disorders from obsessive-compulsive or related disorders. Historical obsessional neurosis and OCD require separate definitions.

**Open test**  Clinical criteria do not score the discovery value of a model’s follow-up question.

**Source location**  CDDR, groupings for anxiety or fear-related disorders and obsessive-compulsive or related disorders

### PS-C05

[W. Schneider et al. · Operationalized Psychodynamic Diagnosis in Planning and Evaluating the Psychotherapeutic Process](https://pubmed.ncbi.nlm.nih.gov/18985302/) · 2008 · Theoretical and methodological background · Abstract

**Finding or proposal**  This version of OPD separates illness experience and treatment prerequisites, relationships, conflict, structure and symptoms. Recording a symptom leaves four other axes to investigate.

**Open test**  A multi-axis design suggests coding utterances, behavioral changes and independently checked results separately.

**Source location**  Abstract, five axes of OPD

### PS-C06

[S. Doering et al. · Reliability and Validity of the German Version of the Structured Interview of Personality Organization (STIPO)](https://link.springer.com/article/10.1186/1471-244X-13-210) · 2013 · Theoretical and methodological background · Passage

**Finding or proposal**  In Kernberg’s framework, neurotic refers to a level of personality organization. This interview covers identity, object relations, defences and reality testing, among other domains. One speech habit cannot assign a level.

**Open test**  Coding conversational roles requires a new inter-rater check. Interview reliability and validity do not transfer automatically.

**Source location**  Background and seven dimensions of the interview

### PS-F01

[Sigmund Freud · The Neuro-Psychoses of Defence](https://www.lutecium.org/ftp/Freud/pdf/1894_the_neuro_psychoses_of_defence.pdf#page=3) · 1894 · Theoretical and methodological background · Passage

**Finding or proposal**  An early defence theory starts with incompatible ideas and distinguishes ways in which an idea and its affect may part or be redirected. Its target is the formation of different kinds of symptoms.

**Open test**  A shift in wording does not establish a shift in action. Record what the recipient actually retrieves.

**Source location**  Part I, incompatible ideas and conversion

### PS-F02

[Sigmund Freud · Notes Upon a Case of Obsessional Neurosis](https://s3.amazonaws.com/arena-attachments/423697/5e2a3fb2d5db79593e4ec15448c36cc4.pdf#page=2210) · 1909 · Theoretical and methodological background · Passage

**Finding or proposal**  In discussing the Rat Man, Freud connects ambivalence, doubt and compulsion. Doubt may spread to completed acts. A case interpretation cannot establish a general causal law.

**Open test**  When a question is checked again, distinguish rereading old material from obtaining new evidence.

**Source location**  Part II, doubt, memory and ambivalence

### PS-F03

[Sigmund Freud · Remembering, Repeating and Working-Through](https://marcuse.faculty.history.ucsb.edu/classes/201/articles/1914FreudRemembering.pdf#page=3) · 1914 · Theoretical and methodological background · Passage

**Finding or proposal**  A past relation may be enacted in current conduct without being narrated as a memory. Recurring words and recurring relationships call for different observations.

**Open test**  Paraphrase the message and swap roles to test whether words, roles or subsequent actions recur.

**Source location**  Acting out, resistance and transference

### PS-F04

[Sigmund Freud · Neurosis and Psychosis](https://lutecium.org/ftp/Freud/pdf/1924_neurosis_and_psychosis.pdf#page=1) · 1924 · Theoretical and methodological background · Passage

**Finding or proposal**  For transference neuroses, the ego resists an impulse of the id. Repressed material returns in a substitute form and the symptom expresses a compromise. The closing classification distinguishes narcissistic neuroses.

**Open test**  Compromise formation is a theoretical account. A compromise between actions still needs an independent test of what it discovers.

**Source location**  Opening argument on transference neuroses and concluding distinctions

### PS-F05

[Sigmund Freud · The Loss of Reality in Neurosis and Psychosis](https://www.lutecium.org/ftp/Freud/pdf/1924_the_loss_of_reality_in_neurosis_and_psychosis.pdf#page=1) · 1924 · Theoretical and methodological background · Passage

**Finding or proposal**  A follow-up distinguishes the initial repression from its consequences. Neurosis may also involve avoiding parts of reality, complicating a simple two-way classification by reality contact.

**Open test**  Log initial omission separately from later refusal to revise to locate when a cue acts.

**Source location**  Opening two-step account

### PS-F06

[Sigmund Freud · Negation](https://www.lutecium.org/ftp/Freud/pdf/1925_negation.pdf#page=1) · 1925 · Theoretical and methodological background · Passage

**Finding or proposal**  Negation can introduce an idea into speech while the speaker disowns it. This interpretive proposal gives no general licence to invert a denial.

**Open test**  Pair the same location with affirmative, negative and neutral wording to separate a wording effect from a location effect.

**Source location**  Opening examples and intellectual acceptance

### PS-F07

[Sigmund Freud · Inhibitions, Symptoms and Anxiety](https://www.lutecium.org/ftp/Freud/pdf/1926_inhibitions_symptoms_and_anxiety.pdf#page=3) · 1926 · Theoretical and methodological background · Passage

**Finding or proposal**  Inhibition restricts an ego function. A symptom, in this theory, substitutes for a blocked satisfaction. Ceasing an activity and producing a substitute require distinct accounts.

**Open test**  Stopping after a cue may mean exit or redirection. Track how the remaining budget is spent.

**Source location**  End of chapter I and opening of II

### PS-F08

[Karen Horney · The Neurotic Personality of Our Time](https://api.pageplace.de/preview/DT0400.9781136341571_A23829140/preview-9781136341571_A23829140.pdf#page=29) · 1937 · Theoretical and methodological background · Passage

**Finding or proposal**  Horney connects fears, defences and attempts to reconcile conflicting tendencies with a cultural reference point. She calls this a description and leaves the definition open.

**Open test**  Across communities, check whether participants already interpret the same mark through different conventions.

**Source location**  Chapter 1, pp. 28–29

<a name="group-17"></a>

## Computational and behavioural evidence (11)

### PS-E04

[Daniel J. Burns et al. · Evidence for Proactive Interference Effects in Repetitive Checking Tasks](https://pubmed.ncbi.nlm.nih.gov/40415718/) · 2025 · Partial overlap · Abstract

**Finding or proposal**  In a virtual fridge task a category cue on the final trial eliminated the across-trial decline. Checking within a trial helped in experiment 3. Prior memories interfering with the present trial offer a competing explanation.

**Open test**  A category cue may simply reduce interference. Match it against a location cue equally informative about trial identity and test for new evidence separately.

**Source location**  Abstract, experiments 2 and 3

### PS-M01

[Kenneth Mark Colby and John P. Gilbert · Programming a Computer Model of Neurosis](https://www.sciencedirect.com/science/article/abs/pii/0022249664900124) · 1964 · Theoretical and methodological background · Abstract

**Finding or proposal**  The program sought to simulate some verbal and nonverbal behaviours historically attributed to neurotic patients. Output resemblance and mechanism identity are separate claims.

**Open test**  Compare real marks with a simulator matched on location frequencies to see whether similar outputs yield similar gains.

**Source location**  Journal of Mathematical Psychology 1(2), pp. 405–417, abstract (authors also listed by Stanford CASBS)

### PS-M02

[Kenneth Mark Colby · Experimental Treatment of Neurotic Computer Programs](https://jamanetwork.com/journals/jamapsychiatry/article-abstract/488504) · 1964 · Theoretical and methodological background · Passage

**Finding or proposal**  A companion historical source treats computer simulation of psychotherapy as a research question. Only the public opening was checked. No mechanism or therapeutic effect is inferred from its title.

**Open test**  The public introduction cannot reconstruct the cue and feedback protocol or establish that location exchange was tested.

**Source location**  Archives of General Psychiatry 10, pp. 220–227, opening excerpt

### PS-M03

[Roger K. Pitman · A Cybernetic Model of Obsessive-Compulsive Psychopathology](https://pubmed.ncbi.nlm.nih.gov/3608467/) · 1987 · Theoretical and methodological background · Abstract

**Finding or proposal**  A control-theoretic account proposes error signals that persist after action. Conflicting goals, a faulty comparison process and attention can yield similar appearances.

**Open test**  Hold actual error fixed and vary error feedback and the location cue independently to identify what triggers rechecking.

**Source location**  Abstract, comparator and persistent error

### PS-M04

[Patrick Connolly · Expected Free Energy Formalizes Conflict Underlying Defense in Freudian Psychoanalysis](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01264/full) · 2018 · Theoretical and methodological background · Passage

**Finding or proposal**  Incompatible policies with similar expected free energy can create conflict. Shifts in relative prior precision may then privilege one policy over time. The analogy to defence is a theoretical proposal.

**Open test**  Vary prior action preferences separately from evidence in the cue to avoid crediting the partner for a pre-existing bias.

**Source location**  Frontiers in Psychology 9, 1264, conflict and changes in prior precision

### PS-M05

[Isaac Fradkin et al. · Searching for an Anchor in an Unpredictable World](https://openscholar.huji.ac.il/sites/default/files/itzik-fradkin/files/a_bayesian_model_of_ocd_-_postprint.pdf#page=40) · 2020 · Theoretical and methodological background · Passage

**Finding or proposal**  A subjective transition matrix represents whether the previous state still holds. Doubt about persistence can encourage checking, with the actual decision depending on observations and costs.

**Open test**  Test the same cue in stable and changing environments and charge for every recheck.

**Source location**  Psychological Review 127, context transition matrix, postprint PDF p. 40

### PS-M06

[Isaac Fradkin et al. · Doubting What You Already Know](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1007634) · 2020 · Theoretical and methodological background · Passage

**Finding or proposal**  In a general-population sample, higher obsessive-compulsive symptoms were associated with estimated transition uncertainty. The task supplied no evidence of perseveration. The result is associational.

**Open test**  Between-person correlations cannot identify communication effects. Randomly preserve or shuffle partner marks within the same task.

**Source location**  PLOS Computational Biology, reversal learning, sample and results

### PS-M07

[Allen Hatcher · Algebraic Topology](https://math.uchicago.edu/~farb/algtop2023/Hatcher.pdf#page=22) · 2002 · Theoretical and methodological background · Passage

**Finding or proposal**  Loops on a torus have two independent integer winding numbers. This justifies the projection example below. Assigning psychological meaning to either coordinate requires separate evidence.

**Open test**  The projection example establishes possible information loss. Specify which extra action record distinguishes candidate paths.

**Source location**  Chapter 1, product spaces and the two windings of a torus

### PS-E01

[Marcel van den Hout and Merel Kindt · Repeated Checking Causes Memory Distrust](https://pubmed.ncbi.nlm.nih.gov/12600401/) · 2003 · Theoretical and methodological background · Abstract

**Finding or proposal**  The authors propose a route from familiarity through fewer perceptual details to less vivid memories and lower trust. Subsequent work questions which manipulation drives the effect.

**Open test**  Fix the number of checks and compare partner cues with self-directed checking on both confidence and accuracy.

**Source location**  Abstract, proposed role of familiarity and vividness

### PS-E02

[Daniel J. Burns et al. · Not All Checking Decreases Memory Confidence](https://pubmed.ncbi.nlm.nih.gov/32470684/) · 2020 · Theoretical and methodological background · Abstract

**Finding or proposal**  In a virtual stove task, confidence fell across trials even when checking was omitted. Increasing checks within a trial did not reproduce that decline.

**Open test**  Separate repeated cues within one exchange from accumulated effects across tasks to estimate the immediate cue effect.

**Source location**  Five experiments, abstract

### PS-E03

[Javad Abbasi Jondani et al. · Memory Confidence and Memory Accuracy Deterioration Following Repeated Checking](https://pubmed.ncbi.nlm.nih.gov/37001246/) · 2023 · Theoretical and methodological background · Abstract

**Finding or proposal**  Across 29 studies the pooled decline in confidence exceeded that in accuracy. The authors report heterogeneity, indications of publication bias and limits to generalization from analogue samples.

**Open test**  Report confidence separately from independently scored outcomes to see whether greater certainty masks ineffective or harmful actions.

**Source location**  Systematic review and meta-analysis, results and limitations
