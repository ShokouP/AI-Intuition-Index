# Prior work · AI直觉索引 · AI Intuition Index

[中文及原文定位](SOURCES.md) · [Home](../README.en.md) · [Index](../INDEX.en.md) · [Big Questions](../BIG_QUESTIONS/README.en.md) · [Bilingual CSV](sources.csv)

A targeted reading list of 63 sources. “Body” means that a theorem, method, figure or other relevant passage was checked. “Abstract” entries flag related directions only. The Chinese table gives more precise locators. Preprints may change. Inclusion does not imply independent replication, and absence is no evidence of priority.

See also [Neurosis: Definitions and Models](NEUROSIS.en.md). Its [61 bilingual entries](neurosis-sources.csv) use a separate numbering scheme and distinguish discourse positions, computational models and testable behaviour.

Start with **N3, N5, N6, N7 and N17** for work on self-generated questions and discovery. **N12 and TR1** cover allocating computation and selecting evidence. **R1–R4** are close precedents for repair. These labels identify sources. Research questions use T0–T5.

## Question formation, discovery and preparation

| ID | Source | Scope | What it covers |
|---|---|---|---|
| N1 | [Computational Theories of Curiosity-Driven Learning](https://arxiv.org/abs/1802.10546) | Abstract | A survey of intrinsic motivation and curiosity-driven exploration. Curiosity has a substantial research history. |
| N2 | [Reward-Free Exploration for Reinforcement Learning](https://arxiv.org/abs/2002.02794) | Abstract | The agent collects trajectories before receiving a reward function. A subsequently specified objective differs from a question the agent originates. |
| N3 | [Autonomous Question Formation for Large Language Model-Driven AI Systems](https://arxiv.org/abs/2602.01556) | Abstract | The proposed framework forms questions ahead of task selection using internal, environmental and multi-agent signals. |
| N4 | [Evaluating LLM on Curiosity-Driven Questioning](https://arxiv.org/abs/2409.17172) | Abstract | Models ask questions about a scientific statement. Scoring those questions and verifying a subsequent discovery are different evaluations. |
| N5 | [Absolute Zero](https://arxiv.org/abs/2505.03335) | Abstract | The model proposes and solves tasks with a code executor providing verification. Self-generated tasks with verifiable feedback have a direct precedent. |
| N6 | [AutoDiscovery](https://arxiv.org/abs/2507.00310) | Abstract | Bayesian surprise after experiments guides scientific exploration. Surprise is a strong comparison policy. |
| N7 | [Learning Interestingness in Automated Mathematical Theory Formation](https://arxiv.org/abs/2511.14778) | Abstract | FERMAT supports learned measures of mathematical interestingness and evaluates their influence on theory formation. |
| N8 | [What makes a theorem interesting?](https://arxiv.org/abs/2611.02905) | Abstract | Studies which features predict theorems selected by mathematicians. Human selection and the effect of intervening on a mark are different quantities. |
| N9 | [Can LLMs Generate Novel Research Ideas?](https://arxiv.org/abs/2409.04109) | Abstract | Expert reviewers compare research ideas from researchers and models under blinding. A novelty rating and independent verification answer different questions. |
| N10 | [Re-Search](https://arxiv.org/abs/2611.14487) | Abstract | Given a research problem, a model asks questions to rediscover a paper’s central idea. The research problem is supplied. |
| N11 | [Sampling Is Not Curiosity](https://arxiv.org/abs/2611.10501) | Abstract | A position on curiosity emphasizing predictive improvement and investigation. Treat it as one account of curiosity. |
| N12 | [Learning How Hard to Think](https://arxiv.org/abs/2410.04707) | Abstract | Predicts rewards as a function of the input and computation budget to allocate inference resources. |
| N13 | [Nice Fold or Hero Call](https://arxiv.org/abs/2605.11625) | Abstract | Distinguishes difficulty from the expected return on reasoning. Very hard questions can have low returns. |
| N14 | [What Gets Lost in a Handoff?](https://arxiv.org/abs/2612.16320) | Abstract | Studies how query-specific and generic handoffs affect immediate and held-out questions. |
| N15 | [How Query Visibility Changes KV-Cache Compression Rankings](https://arxiv.org/abs/2607.11942) | Abstract | Compares cache compression methods under matched budgets while varying question visibility. |
| N16 | [Attic-KV](https://arxiv.org/abs/2610.12133) | Abstract | Uses rehearsal with questions and answers to anticipate future cache reads before a query is given. |
| N17 | [Autonomous Scientific Discovery via Iterative Meta-Reflection](https://arxiv.org/abs/2607.01131) | Abstract | DiscoPER explores datasets without a specific research objective, executes code and applies statistical tests. A close precedent for open inquiry. |

## Information and constrained prediction

| ID | Source | Scope | What it covers |
|---|---|---|---|
| I1 | [Blackwell’s comparison of experiments](https://tamuz.caltech.edu/teaching/info.pdf#page=3) | Body | Blackwell comparison of experiments. With common feasible decisions, a more informative experiment can simulate a less informative one. The simulation may cost resources. |
| I2 | [Jiao et al. · Side information and logarithmic loss](https://arxiv.org/pdf/1403.4679#page=2) | Body | For optimal log loss, the benefit of side information is mutual information. Conditioning adds a baseline. Accuracy needs its own analysis. |
| I3 | [Xu et al. · Usable Information](https://arxiv.org/pdf/2002.10689#page=4) | Body | Computational constraints make information accessible to a particular readout family a meaningful quantity. |
| I4 | [Hewitt et al. · Conditional Probing](https://arxiv.org/pdf/2109.09234#page=2) | Body | Tests what a representation adds beyond baseline features. Predicting an outcome alone does not establish intervention value. |
| I5 | [Permuter and Weissman · Side Information Vending Machine](https://arxiv.org/pdf/0904.2311#page=4) | Body | The timing of a costly action relative to receiving a message can matter under the source and coding assumptions of this paper. |
| I6 | [Source coding with in-block memory and causally controllable side information](https://arxiv.org/pdf/1301.0926#page=4) | Body | A code tree can branch on earlier outcomes to choose the next observation within a block. |
| I7 | [Asnani and Weissman · Limited Lookahead](https://arxiv.org/pdf/1105.5755#page=17) | Body | Real-time coding with limited lookahead. Observing future symbols differs from forecasting future demand from a present state. |

## Sequential decisions and identification

| ID | Source | Scope | What it covers |
|---|---|---|---|
| D1 | [Krause and Guestrin · Optimal Value of Information](https://las.inf.ethz.ch/files/krause05optimal.pdf#page=4) | Body | Compares fixed and conditional observation plans. Chain structure admits dynamic programming in specific settings. More general conditional plans can be hard. |
| D2 | [Hay et al. · Selecting Computations](https://aima.cs.berkeley.edu/~russell/papers/uai12-meta.pdf#page=4) | Body | Models internal computations as costly actions. In its fixed-cost setting the value of perfect information bounds the expected number of optimal computations after division by their unit cost. |
| D3 | [Golovin and Krause · Adaptive Submodularity](https://arxiv.org/pdf/1003.3967#page=11) | Body | Adaptive monotonicity and adaptive submodularity support a greedy approximation guarantee. Clues can increase the value of later observations, violating diminishing returns. |
| D4 | [Jarrett et al. · Inverse Active Sensing](https://proceedings.mlr.press/v119/jarrett20a/jarrett20a.pdf) | Body | Models active sensing under stochastic deadlines. Inference queues and network state require separate assumptions. |
| D5 | [Tian and Pearl · Probabilities of Causation](https://ftp.cs.ucla.edu/pub/stat_ser/R271-A.pdf#page=15) | Body | Marginal success probabilities only bound one-sided changes of outcome. Estimating paired effects requires a coupling. |
| D6 | [Khan et al. · Off-policy Evaluation Beyond Overlap](https://faculty.washington.edu/msaveski/assets/publications/2024_ope_lipschitz/paper.pdf#page=5) | Body | Single-step off-policy evaluation with partial coverage and smoothness. Native outcomes cannot freely identify new multi-step trajectories. |

## Queries, preprocessing and complexity

| ID | Source | Scope | What it covers |
|---|---|---|---|
| C1 | [Canonne and Gur · Adaptivity Hierarchy](https://arxiv.org/pdf/1702.05678#page=11) | Body | A hierarchy for limited rounds of queries, including lower bounds for particular randomized linear queries. Retain the exact query model. |
| C2 | [An Exact Rounds-versus-Queries Trade-off for Pointer Chasing](https://arxiv.org/pdf/2510.08577v5#page=7) | Body | Version 5. For deterministic worst-case individual cell reads from k independent tables of m cells, the exact cost at 1 ≤ d ≤ k rounds is (k−d)m+d. There is no free learned index. |
| C3 | [Query-with-Sketch](https://arxiv.org/pdf/2609.18024#page=13) | Body | Algorithms may see a sketch before probing the original input. A lower bound must address what remains difficult after the sketch. |
| C4 | [Pre-Query Retention](https://arxiv.org/pdf/2610.25098#page=7) | Body | Retain information before a query and later probe a limited number of words. Exact bounds rely on assumptions about the query class. |
| C5 | [Sequential composition lower bounds for Transformers](https://arxiv.org/pdf/2412.02975#page=2) | Body | Depth and size separation for causal Transformers on specific sequential composition tasks. A layer need not equal one raw probe. |
| C6 | [How Much Cache Does Reasoning Need?](https://arxiv.org/pdf/2604.17935#page=7) | Body | Whole-chain hit probabilities can separate oblivious and locality-restricted adaptive caches on a random permutation. |
| C7 | [Expressivity Gains and Frozen-KV Bottlenecks](https://arxiv.org/pdf/2612.12433#page=6) | Body | Theorems 4 and 5 separate frozen and writable caches for a particular bidirectional pointer task under finite precision, bandwidth and input assumptions. Updating multiple positions has a cost. |

## Retrieval, feedback and timing

| ID | Source | Scope | What it covers |
|---|---|---|---|
| TR1 | [MiniMax Sparse Attention 2](https://arxiv.org/pdf/2612.07395#page=15) | Body | Uses an earlier pre-MoE residual for selecting history blocks two layers ahead. Compare adapted and unadapted variants separately. Selecting history blocks differs from selecting experts. |
| TR2 | [MFlashKV](https://arxiv.org/pdf/2612.09588#page=12) | Body | The trained target layer directly uses the early selection. This shares the approach of TR1. |
| TR3 | [EarlySelectKV](https://arxiv.org/abs/2611.01715) | Abstract | Proxy queries select early while the true query performs the final attention computation. |
| TR4 | [Janus](https://arxiv.org/pdf/2609.36938#page=6) | Body | Predicts blocks and fetches missing ones before use, a useful semantics-preserving prefetch comparison. |
| TR5 | [Predict, Reuse, and Repair](https://arxiv.org/abs/2606.30389) | Abstract | Speculates during selection and combines missed blocks after the final set is known. The repair is inside the current attention operation. |
| TR6 | [ForesightKV](https://arxiv.org/abs/2602.03203) | Abstract | Distills future attention into an eviction policy. Future supervision is unavailable at inference time. |
| TR7 | [Learning What Matters](https://arxiv.org/abs/2607.21692) | Abstract | Evaluates causal evidence sets with masking. Attention scores can disagree with the evidence an answer depends on. |
| TR8 | [Cross-Loop Query Handoff](https://arxiv.org/pdf/2610.34639#page=1) | Abstract | Later-loop queries can redirect two-hop retrieval. The authors report smaller effects on natural questions. Transplanting a query is a diagnostic intervention. |
| TR9 | [EchoKV](https://arxiv.org/pdf/2611.05903#page=2) | Body | The retained workspace affects future queries, which inform a later revision of the eviction decision. |
| TR10 | [Draft-Guided Eviction](https://arxiv.org/abs/2609.33334) | Abstract | Delays eviction until two draft tokens have been generated. Restoring attention mass need not restore task quality. |
| TR11 | [DeferKV](https://arxiv.org/abs/2610.06286) | Abstract | Defers eviction to an actual decoding step. Compare against the latest feasible decision. |

## Compensation, repair and risk

| ID | Source | Scope | What it covers |
|---|---|---|---|
| R1 | [CompKV](https://arxiv.org/pdf/2609.26300#page=17) | Body | Changing the compensation rule can change the best set of blocks at the same exact-read budget under a local attention KL objective. |
| R2 | [Where Should a KV-Cache Repair Budget Go?](https://arxiv.org/pdf/2611.06397#page=5) | Body | In non-prefix reuse, recomputing the target in the reused context beat inserting its full-prefill KV in seven settings, four after Holm correction. This scope matters. |
| R3 | [Sparse Attention with Entropy-Triggered KV Refresh](https://arxiv.org/pdf/2611.38285#page=2) | Body | Uses entropy to trigger a dense history refresh, a strong alternative to correcting only current attention. |
| R4 | [Exact Record Omission in Delta Attention](https://arxiv.org/pdf/2609.06872#page=4) | Body | Exact boundary transport depends on cancellation of accumulated subsequent forcing terms. The diagnostic uses information from both trajectories. |
| R5 | [Budgeted KV-Cache Repair for Evolving Contexts](https://arxiv.org/abs/2610.17338) | Abstract | After context deletion, residual influence may require repair under a limited recomputation budget. Hold text fixed in a separate timing experiment. |
| R6 | [PatchKV](https://arxiv.org/abs/2609.26219) | Abstract | Addresses local and nonlocal effects of interior edits. Identical suffix tokens can retain different histories. |
| R7 | [Tail-Replay](https://arxiv.org/pdf/2608.30310#page=1) | Body | Approximates hybrid recurrent state through a recent suffix. Short replay has engineering precedents. |
| R8 | [SuffixReplay](https://arxiv.org/abs/2609.33477) | Abstract | Reconstructs state near a page boundary using decay, a cheaper alternative to a full early checkpoint. |
| R9 | [HiState](https://arxiv.org/abs/2610.41508) | Abstract | Uses hierarchical management for hybrid checkpoints, including adaptive spacing and eviction. |
| R10 | [KVLearn](https://arxiv.org/pdf/2610.28637#page=6) | Body | Retention scoring already includes recomputation, transfer and storage. System utility and task success need separate evaluation. |
| R11 | [Behavior-Preserving KV Cache Compression](https://arxiv.org/abs/2610.06479) | Abstract | Estimates the effect of eviction on predictive output distributions. This is a strong local comparison. |
| R12 | [Risk-Controlled KV-Cache Eviction](https://arxiv.org/abs/2609.27981) | Abstract | Targets the population frequency of substantial degradation relative to full KV. A per-input early decision poses an additional question. |
| R13 | [Error Certificates for KV-Cache Eviction](https://arxiv.org/abs/2607.21475) | Abstract | Known inclusion probabilities support stepwise error estimation. A claim about final trajectories needs extra argument. |
| R14 | [Fast to Start, Slow to Finish](https://arxiv.org/abs/2611.41720) | Abstract | Replays reference trajectories to diagnose position-independent cache damage. Time to first token can miss completion costs. |
| R15 | [How to use and interpret activation patching](https://arxiv.org/abs/2404.15255) | Abstract | Guidance on activation patching, including corruption, restoration and metrics. A transplant effect alone gives no deployable policy. |
