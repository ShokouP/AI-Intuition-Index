# AI Research Ideas, Thesis Topics and Research Gaps

[LLM Papers](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers.html) · [Benchmarks & code](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/methods-and-benchmarks.html) · [2026](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2026.html) · [2025](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2025.html) · [1974–2024](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-earlier.html)

An English guide to 81 LLM research ideas and open problems. Each area starts with a paper, a limitation worth investigating and a concrete comparison.

[English topic guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [中文选题总览](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html) · [Search 243 research records](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en#prior-work)

[Nine English research guides](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/README.md) · [Machine-readable topic index](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-index.json) · [Subscribe via Atom](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/feed.xml)

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## RAG and long context

[RAG evaluation and long-context research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/rag-evaluation-research-ideas.md)

**Closest work**　FRAMES evaluates retrieval, reasoning and factuality on multi-document questions. [Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation](<https://arxiv.org/html/2409.12941#S2>)

**Comparison to run**　Keep the passage count fixed. Check which answers improve when an entire evidence chain becomes available.

### Does higher passage recall complete more multi-hop RAG evidence chains?

A retriever can cover three of four required facts on every query and complete no chain. With two required hops and marginal hits of 0.80 and 0.75, joint coverage can range from 0.55 to 0.75.

At a fixed passage budget, pair retrieved facts by question and enumerate acceptable evidence chains. Compare chain completion with answer correctness. Inspect correct answers that lack a complete annotated chain for alternative evidence.

[Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation](<https://arxiv.org/html/2409.12941#S2>) · [NeocorRAG: Less Irrelevant Information, More Explicit Evidence, and More Effective Recall via Evidence Chains](<https://arxiv.org/abs/2604.27852>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/65.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html)

How often does reranking turn a partial evidence chain into a complete one without adding passages? Keep one row per query and record which sufficient sets become complete. If better answers mostly occur with unchanged coverage, investigate the reader and the ordering of evidence.

### Can single-fact recall predict whether an LLM retrieves both facts?

Two facts retrieved on 80% and 75% of queries can occur together on 55% to 75%. Multiplying the rates selects just one dependence pattern.

Keep marginal hits fixed and permute which queries fail together. Compare any-hit, all-hit and answer accuracy. For alternative valid chains, label success against each sufficient set.

[RULER: What's the Real Context Size of Your Long-Context Language Models?](<https://arxiv.org/abs/2404.06654>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/36.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/joint-evidence-recall.html)

### Does reciprocal rank fusion reward duplicate evidence?

Reciprocal rank fusion rewards documents that rank well across lists. Two nearly identical retrievers can reinforce the same source while an essential second source stays below the cutoff.

Fix the passage budget. Compare sparse, dense and fused lists, then duplicate one ranking as a control. Record distinct supporting facts, full chains and source diversity alongside rank metrics.

[Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods](<https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf>) · [The Probabilistic Relevance Framework: BM25 and Beyond](<https://doi.org/10.1561/1500000019>) · [Dense Passage Retrieval for Open-Domain Question Answering](<https://aclanthology.org/2020.emnlp-main.550.pdf#page=5>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/64.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/hybrid-search-rank-fusion.html)

### When should an LLM agent spend its last steps on memory lookup?

The lookup can improve the next decision while consuming the only step left to execute it. Its value depends on what can still be completed after retrieval.

Replay equal-horizon episodes with and without a memory query. Vary the steps remaining at the fork. Count unfinished plans and successful repairs separately.

[ViReSkill: Vision-Grounded Replanning with Skill Memory for LLM-Based Planning in Lifelong Robot Learning](<https://arxiv.org/abs/2509.24219>) · [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](<https://arxiv.org/abs/2503.09516>) · [ReAct: Synergizing Reasoning and Acting in Language Models](<https://arxiv.org/abs/2210.03629>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/12.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-memory-query-cost.html)

### When does a fading memory change a long-context answer?

A decaying contribution changes the winner only if it crosses the gap between competing readouts. Two decisions with identical decay and different margins can fail at different times.

Hold the write sequence fixed and vary the readout margin. Plot the first decision flip against the state half-life. Report cases with no flip before the horizon.

[Using Fast Weights to Attend to the Recent Past](<https://arxiv.org/abs/1610.06258>) · [GRPO-λ: Credit Assignment improves LLM Reasoning](<https://arxiv.org/abs/2510.00194>) · [Selective Successor Eligibility Traces for RLVR](<https://arxiv.org/abs/2605.05965>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/06.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/memory-decay-decision-margin.html)

### Which cached Gated DeltaNet states survive a prompt edit?

An unchanged suffix can inherit a different recurrent state. A reset that discards the complete edited state cuts the dependency even if the suffix stays long.

Trace an edit through the state updates. Compare suffix reuse with full recomputation under hard resets and soft decay. Report the first mismatching read and its distance from the edit.

[Gated Delta Networks: Improving Mamba2 with Delta Rule](<https://arxiv.org/abs/2412.06464>) · [Erase-then-Delta Attention: Decoupling Erase and Write Addresses in Delta-Rule Linear Attention](<https://arxiv.org/abs/2606.26560>) · [TreeWY: Speculative Verification for Gated DeltaNet Hybrids](<https://arxiv.org/abs/2608.20961>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/05.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-state-invalidation.html)

## AI agents and tool use

[LLM agent evaluation and tool-use research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-agent-evaluation-research-ideas.md)

**Closest work**　ASSAY compares edited and unedited continuations from a shared state. [ASSAY: Testing Harness Edits Where the Agent Fails](<https://arxiv.org/abs/2612.17171>)

**Comparison to run**　Compare repairs and regressions under frozen and fresh tool responses. Does the apparent gain depend on the replay?

### Did an agent harness edit fix the failure or get a luckier retry?

A successful rerun can result from a changed tool response, starting state or random draw. A matched fork puts the intervention at the same decision point.

Freeze the state before the failure and pair edited and unedited continuations. Count both repairs and regressions on new states. Repeat with a no-op edit to measure disagreement caused by replay noise.

[ASSAY: Testing Harness Edits Where the Agent Fails](<https://arxiv.org/abs/2612.17171>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/68.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html)

Does the same patch still help when tool responses vary across retries? Cross edited and unedited continuations with frozen and fresh tool responses. If the measured gain vanishes on fresh responses, report the dependence on the replay environment.

### When should a retrieval agent search again, answer or abstain?

An observation can reduce uncertainty yet leave the preferred action unchanged for every outcome. Under a fixed decision loss, that observation has zero immediate decision value.

Replay a state with two remaining hypotheses. Compare answering now and buying one more observation under the same error costs. Vary the observation price and the remaining horizon.

[Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe](<https://arxiv.org/abs/2611.32884>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/67.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-evidence-stopping.html)

### Does a better search agent also design better agent harnesses?

An executor can keep gains inherited from earlier versions even after the ability to propose useful changes stalls. The final executor score combines both effects.

Give each generation the same set of fresh starting executors and equal editing budgets. Compare gains from a common start with the cumulative trajectory. Keep evaluation tasks out of the editing loop.

[Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?](<https://arxiv.org/abs/2612.14010>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/69.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recursive-agent-improvement.html)

### Which tool calls can an agent run in parallel to reduce latency?

Only calls on a binding dependency path can shorten the ideal schedule when accelerated. Two independent calls can still compete for one limited resource.

Compare serial and parallel schedules on the same dependency graph. Add one shared resource limit. Track queue time, critical-path duration and final completion time separately.

[CATP-LLM: Empowering Large Language Models for Cost-Aware Tool Planning](<https://arxiv.org/html/2411.16313#S3.S1>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/66.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-tool-critical-path.html)

### Can one research agent build on another agent’s intermediate result?

Scoring each stage with a clean reference input hides errors inherited from the previous stage. A reproducible artifact can be useful even when its creator cannot finish the full workflow.

Cross reference and generated artifacts with the same downstream evaluator. Compare success after a clean restart, missing dependencies and recovery time. Separate interface errors from scientific errors.

[Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?](<https://arxiv.org/abs/2612.17333>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/70.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-agent-handoffs.html)

### How can an agent check an inference optimization independently?

A change to a compute path can also change the reference used to evaluate the next change. Aggregate throughput may rise even when isolated inputs silently diverge.

Keep a frozen independent reference and replay boundary inputs before accepting a revision. Compare elementwise deviations, task outputs and throughput. Test whether reverting one change restores agreement.

[Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](<https://arxiv.org/abs/2612.11567>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/71.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-independent-validation.html)

### Can another researcher reproduce a result from an agent’s files?

A plausible report may depend on undeclared files or a mutable preprocessing step. Rerunning the artifact in a clean environment tests a different property from scoring the written answer.

Pin data versions, split definitions and numerical tolerances. Compare original and independent reruns on the same inputs. Record the first divergent intermediate and any undeclared dependency.

[AI4Sci-Bench: End-To-End Science Tasks for AI Agents](<https://arxiv.org/abs/2612.13502>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/72.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/scientific-agent-reproducibility.html)

### When is it worth waiting for a sensor before an agent acts?

Waiting can prevent an action on an unstable state. A signal that arrives after the action deadline loses its value even if it classifies the state perfectly.

Replay a fixed set of settling times. Compare a timer with a delayed signal as the deadline varies. Price failed actions and waiting in the same units before locating the crossover.

[Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World](<https://arxiv.org/abs/1703.06907>) · [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](<https://arxiv.org/abs/2303.04137>) · [Mastering Diverse Domains through World Models](<https://arxiv.org/abs/2301.04104>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/15.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/settling-signal-value.html)

## LLM evaluation and benchmark validity

[LLM benchmark reliability and evaluation research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-benchmark-reliability-research-ideas.md)

**Closest work**　DISC reports repairs and regressions against a common starting answer. [Denoising Iterative Self-Correction: Structured Verification Loops for Reliable LLM Reasoning](<https://arxiv.org/abs/2606.21724>)

**Comparison to run**　Enumerate the feasible disagreement counts and check which extra statistic would determine the paired test.

### Can aggregate accuracy identify a significant paired difference?

Ten wins and two losses give the same net lead as eleven wins and three losses. The exact two-sided McNemar p-values are 0.03857 and 0.05737. The missing quantity is the number of disagreements.

Enumerate the joint tables consistent with the published repair and regression counts. If the feasible p-values straddle the decision threshold, request an overlap count or per-item predictions.

[Denoising Iterative Self-Correction: Structured Verification Loops for Reliable LLM Reasoning](<https://arxiv.org/abs/2606.21724>) · [Training Verifiers to Solve Math Word Problems](<https://arxiv.org/abs/2110.14168>) · [LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking](<https://arxiv.org/abs/2604.15149>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/11.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mcnemar-aggregate-scores.html)

Which single extra count would make a published comparison statistically decidable? For a shared binary benchmark, request the total discordant count. Together with the net difference it determines the win and loss counts. Recheck whether item independence is justified before using the exact test.

### How often would resampling reverse an LLM benchmark ranking?

The same mean lead can come from a few large differences or many small ones. The distribution of paired differences governs how often resampling reverses the ranking.

Resample shared item IDs for both systems and record ties and reversals. Repeat with clusters when prompts share a source. Compare the two estimates before reporting leaderboard stability.

[Statistical Significance Tests for Machine Translation Evaluation](<https://aclanthology.org/W04-3250.pdf#page=6>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/80.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-ranking-uncertainty.html)

### How much task mixture shift would reverse a model ranking?

Suppose one system leads by 10 percentage points on short inputs and trails by 20 on long ones. With long-input share p, its accuracy lead is (1−3p)/10. The ranking flips at p=1/3 while both group scores stay fixed.

Estimate paired differences by group, then sweep the mixture weights. Compare the reweighted prediction with a later sample. A change within groups requires more than a mixture correction.

[Covariate Shift Adaptation by Importance Weighted Cross Validation](<https://www.jmlr.org/papers/volume8/sugiyama07a/sugiyama07a.pdf#page=4>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/81.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-benchmark-distribution-shift.html)

How far can a benchmark’s task mixture move before the winner changes? Compare the later observed lead with the lead predicted by reweighting older group scores. A mismatch points to within-group changes or sampling error. Keep uncertainty intervals for both quantities.

### Can a permutation test distinguish memorization from benchmark structure?

An unusually high rank for the original order is informative only against plausible permutations. Shuffling linked passages can destroy coherence independently of memorization.

Compare unrestricted and block-preserving permutations. Freeze the scoring rule and account for ties. If the rank changes sharply, isolate sequence structure before attributing it to exposure.

[Proving Test Set Contamination in Black Box Language Models](<https://arxiv.org/abs/2310.17623>) · [WildIng: A Wildlife Image Invariant Representation Model for Geographical Domain Shift](<https://arxiv.org/abs/2601.00993>) · [OpenWildlife: Open-Vocabulary Multi-Species Wildlife Detector for Geographically-Diverse Aerial Imagery](<https://arxiv.org/abs/2506.19204>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/18.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-contamination-order.html)

### How much evidence does a counterexample search with no failures provide?

For n independent draws with a fixed failure probability p, zero failures occur with probability (1−p)ⁿ. Adaptive search can spend many attempts on the same region.

Separate discovery from a fresh audit sampled from a declared distribution. Report independent trials and the one-sided bound 1−0.05^(1/n). Repeated variants of one seed require a dependence analysis.

[Mathematical Discoveries from Program Search with Large Language Models](<https://github.com/google-deepmind/funsearch>) · [A 50-Vertex Cubic Counterexample to the Domination-versus-Edge-Domination Conjecture](<https://arxiv.org/abs/2609.10783>) · [The signature and cusp geometry of hyperbolic knots](<https://arxiv.org/abs/2111.15323>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/13.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/counterexample-search-coverage.html)

### How can an audit estimate false rejections in LLM data filtering?

Reviewing the riskiest rejected examples may recover many useful records. Their error rate describes that selected subset, leaving the rest of the rejected pool unidentified.

Allocate part of the review budget to random samples in each rejection stratum. Compare rescued counts and probability-weighted error estimates. A stratum with zero inclusion probability prevents a full-population estimate.

[DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](<https://arxiv.org/abs/2305.10429>) · [Self-Instruct: Aligning Language Models with Self-Generated Instructions](<https://arxiv.org/abs/2212.10560>) · [Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility](<https://arxiv.org/abs/2609.29988>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/07.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/data-filter-audit.html)

### How much can a router gain from two LLMs with equal accuracy?

Two systems each solve 80 of 100 items. Their errors can coincide or be disjoint. An oracle choosing per item could therefore solve anywhere from 80 to 100.

Join outcomes by item ID. On held-out items compare the best fixed choice, a pre-answer signal and the oracle. Charge for acquiring the signal. A large oracle gap can coexist with zero usable gain.

[Simulating Study Data to Support Expected Value of Sample Information Calculations: A Tutorial](<https://pmc.ncbi.nlm.nih.gov/articles/PMC8793320/>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/01.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paired-accuracy-overlap.html)

## Reasoning and test-time compute

[Adaptive test-time compute and LLM reasoning research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/test-time-compute-research-ideas.md)

**Closest work**　Scaling LLM Test-Time Compute Optimally studies how difficulty affects the allocation of inference effort. [Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](<https://arxiv.org/abs/2408.03314>)

**Comparison to run**　Shuffle allocations within equal-cost groups. Compare the original policy with the shuffle and the best feasible fixed policy.

### Does first-answer confidence help allocate an LLM inference budget?

A weak fixed allocation can make any routing rule look useful. If decision signals carry no information about the better action, a matched random mixture can reproduce the allocation in expectation.

Select fixed budgets on validation data. On held-out traces compare the best feasible fixed policy, shuffled assignments and the router. Charge for routing and keep the total compute cap unchanged.

[Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](<https://arxiv.org/abs/2408.03314>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/44.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html)

How much of a routing gain survives a shuffled allocation with exactly the same budget? Permute effort within equal-cost groups and keep the observed mix of actions. If performance stays flat, investigate whether the signal predicts incremental benefit beyond average difficulty.

### Can first-answer confidence predict which prompts need revision?

The change in overall accuracy subtracts regressions from repairs. Two revision policies can tie even if one changes many more answers and is much harder to route safely.

Log the four first-pass and second-pass correctness cells. Compare an observable gate with random selection at equal cost. Keep reference answers out of the gate inputs.

[Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](<https://arxiv.org/abs/2511.08577>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/21.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/second-pass-revision.html)

### When does a deeper Transformer loop break more answers than it repairs?

If an extra step repairs 30% of failures and breaks 10% of successes, its net gain at accuracy a is 0.3(1−a)−0.1a. The sign changes at 3/4.

Pair first and second outputs at a fixed answer length. Estimate both transition rates by difficulty. If they vary with depth, discard the single stationary threshold.

[Universal Transformers](<https://arxiv.org/abs/1807.03819>) · [Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts](<https://arxiv.org/abs/2607.20519>) · [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](<https://arxiv.org/abs/2507.10524>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/02.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-depth-repairs.html)

### Does block order matter at a fixed Transformer depth budget?

For A(x)=x+1 and B(x)=2x, applying A, B, A, B to zero returns 6. Applying A, A, B, B returns 8. A threshold of 7 separates the decisions at the same four calls.

Compare two legal execution orders with equal block counts and an explicit cache policy. Include commuting transforms as a negative control and log the first state divergence.

[Training-Free Looped Transformers](<https://arxiv.org/abs/2605.23872>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/19.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-transformer-block-order.html)

### Can a recurrent model stop with a small residual and a large error?

A contraction with factor q gives a residual-to-error bound proportional to 1/(1−q). As q approaches one, a small update can coexist with a large distance to the fixed point.

Sweep q on a scalar recurrence at a fixed residual tolerance. Compare residual stopping with a known solution. With no contraction certificate, measure output stability independently.

[Deep Equilibrium Models](<https://arxiv.org/abs/1909.01377>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/20.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/fixed-point-stopping.html)

### Why does chain-of-thought self-consistency stop improving?

If all paths fail together on one subset, more votes cannot rescue that subset. The same single-path error rate can arise from independent or shared mistakes.

Group paths by item and estimate joint failure across seeds and prompt families. Compare a shuffled independent baseline with intact groups at equal vote counts.

[Self-Consistency Improves Chain of Thought Reasoning in Language Models](<https://arxiv.org/abs/2203.11171>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/43.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/self-consistency-correlated-errors.html)

### When does an early voting exit preserve the wrong LLM answer?

Matching the winner of a full vote and matching the correct answer are different events. A stopping rule can preserve a confidently wrong majority.

Replay identical vote streams under a lead rule and a confidence rule. Log votes saved, flips against the full vote and errors against ground truth. Stratify by shared failure patterns.

[CGES: Confidence-Guided Early Stopping for Efficient and Accurate Self-Consistency](<https://arxiv.org/abs/2511.02603>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/45.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/early-stopping-self-consistency.html)

### How early can self-consistency stop without changing the vote?

A strict lead larger than the number of remaining votes survives every completion. At equality an adversarial completion can still force a tie.

Replay vote prefixes against a fixed full budget. Compare strict and non-strict stopping under the actual tie rule. Check every stopped decision against its full prefix completion.

[CGES: Confidence-Guided Early Stopping for Efficient and Accurate Self-Consistency](<https://arxiv.org/abs/2511.02603>) · [PICARD: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models](<https://arxiv.org/abs/2109.05093>) · [Beam Search, Self-Consistency, and the Limits of Inference-Time Scaling for Grammar-Constrained Text-to-SQL in Small Language Models](<https://arxiv.org/abs/2608.25761>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/10.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/irrevocable-majority.html)

### How much work remains after a proof search expands a node?

Trying an alternative tactic and discharging every subgoal have different completion rules. Expanding the same number of nodes can leave very different amounts of unfinished work.

Compare proof trees with matched node counts and different branching patterns. Record open obligations, verified leaves and cumulative checker time. Credit a parent only after its required children close.

[DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](<https://arxiv.org/html/2408.08152#S3.SS1>) · [FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning](<https://arxiv.org/abs/2612.17241>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/63.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/proof-search-verification.html)

## Multimodal and visual reasoning

[Multimodal reasoning and VLM evaluation research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/multimodal-reasoning-research-ideas.md)

**Closest work**　MI-MMSearch evaluates individual image omissions in multi-image tasks. [MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search](<https://arxiv.org/abs/2612.17347>)

**Comparison to run**　Join both omission runs by item and add an irrelevant-image replacement to isolate placeholder effects.

### Do image ablations identify questions that require both views?

Removing either image may cost three correct answers. If the same three items fail both times, the overlap is three. If the losses are disjoint, it is zero.

Match predictions by item across the full input and both single-image masks. Hold slots fixed and record repairs too. Compare overlapping failures with matched irrelevant-image controls before inferring joint dependence.

[MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search](<https://arxiv.org/abs/2612.17347>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/76.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-image-ablation.html)

Do leave-one-image-out failures coincide on the same multi-image questions? Record the full-input result, both masked results and a control mask in separate columns. If a visually irrelevant replacement creates the same failures, test sensitivity to the mask itself.

### Which image should a vision-language model inspect next?

The most uncertain view may repeat evidence already available. A less ambiguous view can be more valuable if it separates the two answers still in contention.

Replay each prefix with stopping, a random next view and a selected view at equal visual cost. Count corrected and damaged answers by prefix. Check whether the policy sees future views during selection.

[JeVLM: System 1.5 Made Easy for VLMs](<https://arxiv.org/abs/2612.04177>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/77.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vlm-active-view-selection.html)

### Can a vision-language model keep every digit but lose the price?

Removing a tiny decimal point changes 12.8 into 128 while leaving all three digits intact. Pixel area alone misses the cost of pruning that small region.

Match visual token counts across query-aware and fixed pruning. Ask for the name and the price on the same document. Compare punctuation retention and exact numeric accuracy.

[GridPrune: From "Where to Look" to "What to Select" in Visual Token Pruning for MLLMs](<https://arxiv.org/abs/2511.10081>) · [Beyond Accuracy: Evaluating Evidence Preservation under Visual Token Pruning in MLLMs](<https://arxiv.org/abs/2612.01178>) · [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](<https://arxiv.org/abs/2301.12597>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/14.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/document-token-pruning.html)

### Can a vision-language model reconstruct both modalities without aligning them?

A latent rotation paired with its inverse decoder can preserve reconstruction while changing image-to-text similarities. Independent reconstructions leave relative orientation unconstrained.

Rotate only one representation and compensate its decoder. Compare reconstruction error, cross-modal retrieval and paired alignment before and after. A shared coordinate constraint narrows the ambiguity.

[Same Concept, Different Directions: Cross-Modal Feature Heterogeneity in Sparse Autoencoders](<https://arxiv.org/abs/2606.29888>) · [Natural Emergence of Cross-Modal Features in VLM Residual Streams](<https://arxiv.org/abs/2612.17128>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/75.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multimodal-feature-alignment.html)

### Why do CLIP image-to-text and text-to-image retrieval scores differ?

The best caption in a row of a similarity matrix can have a stronger image in its column. A shared similarity score gives two different rankings.

Compute both directional recalls and reciprocal nearest-neighbor counts. Repeat with all valid captions marked. Compare the remaining asymmetry after removing false negatives.

[Learning Transferable Visual Models From Natural Language Supervision](<https://arxiv.org/abs/2103.00020>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/74.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/image-text-retrieval-asymmetry.html)

### How much does doubling image resolution cost a vision Transformer?

With a 16-pixel patch width, increasing a square image from 224 to 448 pixels takes the patch count from 196 to 784. Including one class token gives 38,809 versus 616,225 attention scores per head.

Log patch counts before and after merging. Compare fixed-patch and fixed-token settings on small-detail questions. Include text tokens separately when counting the full attention matrix.

[An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](<https://arxiv.org/abs/2010.11929>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/73.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vision-token-resolution.html)

### Can a video evaluator detect impossible motion between keyframes?

A straight path and a detour can share first and last frames. An evaluator that uses only those frames assigns them identical evidence about the intervening motion.

Construct pairs with identical endpoints and different middle trajectories. Sweep frame sampling times and compare trajectory constraints with endpoint scores. Include a pair that differs only between sampled times.

[Solve Vision with Code: Coding Agents Are Stronger Visual Reasoners Than Video Models](<https://arxiv.org/abs/2611.34813>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/78.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/video-reasoning-evaluator.html)

### Can a generated simulator generalize beyond a recorded trajectory?

A program can reproduce one demonstration by replaying fixed coordinates. The same replay fails when the initial scene changes in a way that requires a different trajectory.

Freeze the submitted artifact, perturb one scene parameter and rerun the original evaluator. Compare absolute and scene-relative trajectories. Verify that each changed scene still admits a solution.

[Real2SimLab: A Unified Platform for Real-to-Simulation Transfer](<https://arxiv.org/abs/2611.34849>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/79.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/simulation-transfer-evaluation.html)

## MoE and adaptive routing

[Mixture-of-experts routing and model sparsity research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/mixture-of-experts-research-ideas.md)

**Closest work**　Mixtral and DeepSeekMoE illustrate routing choices. LongCat-Flash includes zero-computation experts. [Mixtral of Experts](<https://arxiv.org/abs/2401.04088>) · [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](<https://arxiv.org/abs/2401.06066>) · [LongCat-Flash Technical Report](<https://arxiv.org/abs/2509.01322>)

**Comparison to run**　Freeze all active outputs and vary only the normalization set. Locate the residual range where the prediction changes.

### Can a zero-output expert flip a mixture-of-experts prediction?

Under renormalization, adding a zero-output expert of weight 2 to a mean of 1 with weight 7 rescales it to 7/9. A fixed residual of −8/9 turns a positive readout into a negative one.

Inspect the denominator after routing. Compare inclusion and exclusion of the zero expert while retaining all other weights and outputs. If a live expert was displaced, isolate that change separately.

[Mixtral of Experts](<https://arxiv.org/abs/2401.04088>) · [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](<https://arxiv.org/abs/2401.06066>) · [LongCat-Flash Technical Report](<https://arxiv.org/abs/2509.01322>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/03.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-zero-expert.html)

### Can a shared expert reverse which routing action wins?

A common additive term cancels in a linear output difference. It can move both candidates across a decision boundary or change which one is closer to a target.

Keep routed outputs fixed and sweep the shared contribution. Compare raw differences with task loss and decision flips. Check whether the reported gain survives a linear readout.

[DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](<https://arxiv.org/abs/2401.06066>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/25.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-shared-expert.html)

### Why can fully occupied MoE experts still skip tokens?

Two experts can spend their capacity on the same tokens. Counting filled slots measures assignments, whereas coverage counts distinct tokens served.

Keep the same expert quotas and vary the overlap of selected tokens. Report uncovered tokens, repeated assignments and fallback work together. A coverage constraint changes the feasible routing set.

[Mixture-of-Experts with Expert Choice Routing](<https://arxiv.org/abs/2202.09368>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/24.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-capacity-coverage.html)

### Should a router spend its last expert call on the current token?

A positive immediate gain can be smaller than the expected value of reserving the slot. An expiring budget and a transferable budget imply different decisions.

Compare greedy and two-step allocation on matched request pairs. Sweep the distribution of the second request. Include a budget that resets each step as a control.

[Uncertainty Is Not Enough: Value-of-Information Routing for Mixtures of LoRA Experts](<https://arxiv.org/abs/2608.02528>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/26.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-budget-over-time.html)

### Do extra Transformer depth and extra experts have additive value?

If deeper computation changes which expert is useful, the joint gain contains an interaction. Separate ablations leave that term unidentified.

Evaluate a two-by-two grid of depth and routing choices on each item. Subtract both single changes from the joint improvement. Compare feasible choices again under the same total cost.

[MoRE: Mixture of Reused Experts](<https://arxiv.org/abs/2609.18176>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/27.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/depth-routing-interaction.html)

## Efficient inference and KV caching

[Efficient LLM inference and KV cache research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-inference-kv-cache-research-ideas.md)

**Closest work**　PagedAttention manages cached keys and values in shareable blocks. [Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>)

**Comparison to run**　Move the fork across a block boundary. Compare allocated pages and copy-on-write events with the ideal byte count.

### What does keeping only the final loop’s KV cache save?

A smaller persistent cache leaves a separate question about the work needed to reconstruct missing states. Peak storage and total attention work can move in opposite directions.

Draw a dependency trace for prefill and the first two decode steps. Count resident entries, repeated projections and reads. Mark any use of a different loop’s keys as an approximation.

[Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](<https://arxiv.org/abs/2605.07721>) · [Mixture-of-Loops Transformer](<https://arxiv.org/abs/2611.34923>) · [LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers](<https://arxiv.org/abs/2612.17080>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/22.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-kv-reuse.html)

### When should a looped model draft one more block before verification?

The next block pays off only when the accepted prefix reaches it. An unconditional acceptance average obscures both survival to that point and the cost of verification.

Group draft traces by current accepted length and shallow verdict. Compare stopping and extension at the same depth. Include the cost of discarded blocks when estimating useful tokens per unit time.

[LoopMax: Aggressive Speculative Decoding for Looped Transformers](<https://arxiv.org/abs/2612.11533>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/23.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-draft-length.html)

### Why resample from the positive residual after a draft rejection?

Accepted proposals already supply the pointwise overlap of draft and target mass. Sampling the full target again after rejection counts some of that mass twice.

Enumerate a two-token proposal and target. Compare the exact final marginals under positive-residual and full-target fallback. Keep the acceptance rule identical and handle a zero rejection probability separately.

[Accelerating Large Language Model Decoding with Speculative Sampling](<https://arxiv.org/abs/2302.01318>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/40.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-sampling-residual.html)

### Can parallel draft verification leak information between branches?

A token on one branch shares ancestors with another branch, yet their sibling tokens never coexist on its serial path. A flat causal mask can allow an extra dependency.

Compare path-by-path scores with a tree mask and a flattened mask. Perturb one sibling only. An unaffected branch should keep its positions, allowed ancestors and resulting scores.

[SpecInfer: Accelerating Generative Large Language Model Serving with Tree-based Speculative Inference and Verification](<https://arxiv.org/html/2305.09781#S4.S2>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/41.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tree-speculative-mask.html)

### Which output-length quantile should an LLM server reserve?

When unused space and overflow have different linear costs, their ratio selects a demand quantile. The mean can be a poor reservation even for a stable workload.

Replay request lengths under multiple overflow prices. Compare the empirical cost of mean and quantile reservations. Recheck the optimum when eviction costs jump by a page.

[LAPS: A Length-Aware-Prefill LLM Serving System](<https://arxiv.org/abs/2601.11589>) · [Deadline-Aware Adaptive Prefill Chunking for Efficient Large Language Model Serving](<https://arxiv.org/abs/2609.07883>) · [Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving](<https://arxiv.org/abs/2612.10091>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/17.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-cache-reserve-quantile.html)

### How many KV pages can two requests actually share?

A common prefix can end inside the next page. With full-page sharing, only complete prefix pages are reusable and a diverging tail can trigger a private copy.

Sweep the fork point across a page boundary. Count physical pages before and after each append. Compare full-page sharing with explicit copy-on-write for partial pages.

[Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>) · [Fixed Memory, Long Context: Semantic Gravity Fields for Unmodified Language Models](<https://arxiv.org/abs/2612.17084>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/35.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/prefix-cache-page-sharing.html)

### When does a key-value page index slow down sparse attention?

A directory can prevent unnecessary page reads, yet waiting for it adds a serial dependency. Saving bytes need not shorten the critical path.

Replay identical requests with eager fetch and directory-first fetch. Sweep lookup latency and concurrency, logging bytes and completion times separately. Find the first regime where the faster policy changes.

[Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>) · [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](<https://arxiv.org/abs/2512.02556>) · [Verify Before You Fetch: Reliable KV Cache Compression for LLM Inference](<https://arxiv.org/abs/2611.11319>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/04.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-page-directory.html)

### When is it safe to overwrite a shared inference buffer?

The last submitted read may complete after the next write. One outstanding branch is enough to invalidate a schedule that looks safe in submission order.

Construct a dependency trace with one delayed reader. Compare a reuse rule based on launch order with a completion barrier. Count stale reads and the extra wait at each reuse.

[Futureproof Static Memory Planning](<https://arxiv.org/abs/2504.04874>) · [LATTICE: Constraint-Directed Scheduling, Memory Planning, and Pipeline Refinement for NPUs](<https://arxiv.org/abs/2607.17422>) · [MCUNet: Tiny Deep Learning on IoT Devices](<https://arxiv.org/abs/2007.10319>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/16.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tensor-buffer-lifetime.html)

### Does shifting every position change rotary attention scores?

Moving a query and its keys by the same offset preserves their relative phases. Changing the window at the same time can remove a competing key and change the normalized output.

First translate positions with a frozen candidate set. Then move a window boundary across one high-scoring key. Compare logits for shared keys, normalization and final readout separately.

[RoFormer: Enhanced Transformer with Rotary Position Embedding](<https://arxiv.org/abs/2104.09864>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/28.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-shift-invariance.html)

### What happens to short-range position resolution after context extension?

Scaling distances down can keep long-range phases in range while compressing the separation of neighboring positions. Different frequency bands experience different phase errors.

For each band measure phase separation at short offsets and phase drift at long offsets. Compare uniform and selective scaling at the same target length. Keep the content vectors fixed.

[YaRN: Efficient Context Window Extension of Large Language Models](<https://arxiv.org/html/2309.00071#S3.SS2>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/29.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-context-interpolation.html)

### Does GQA reduce peak inference memory in proportion to KV heads?

Under grouped-query attention, cached elements scale with the number of KV heads. Query heads, temporary activations and allocation padding follow different rules.

Hold query count, width, precision and sequence length fixed. Compare calculated KV bytes with allocated pages and peak total bytes. Check whether an implementation expands grouped keys before use.

[GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](<https://arxiv.org/html/2305.13245#S2.SS2>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/30.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gqa-kv-cache.html)

### When can an MLA decoder absorb a key projection into the query?

A fixed projection can be absorbed into a query before the dot product. A different rotation at each key position can prevent one shared projected query from serving every position.

Compare expanded and absorbed scores on two positions. Insert rotation before and after projection and measure the discrepancy. Separate the positional subspace when the operations fail to commute.

[DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](<https://arxiv.org/html/2405.04434#S2.SS1.SSS2>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/31.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/latent-attention-rope.html)

### How many local attention layers connect distant tokens?

With a causal window of w positions including self, one layer reaches at most w−1 steps back. A path through the mask only establishes that influence is possible.

Trace connectivity across layers before measuring actual weights. Add one global edge while holding local width fixed. Compare the first reachable layer with the first detectable effect of an edit.

[Longformer: The Long-Document Transformer](<https://arxiv.org/html/2004.05150#S3.SS1>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/32.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sliding-window-reach.html)

### Why can exact tiled attention depend on reduction order?

When a later tile raises the running maximum, the old numerator and denominator must both be rescaled. Rounding can erase small contributions in one tile order first.

Compare a high-precision reference with two tile orders on the same logits. Vary accumulator precision separately from input precision. Record the first lost contribution and final output error.

[FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](<https://arxiv.org/abs/2205.14135>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/33.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/online-softmax-precision.html)

### Should a KV cache quantize per token or per channel?

An extreme value stretches the quantization scale for every entry in its group. A channel outlier and a token outlier therefore contaminate different neighbors.

Place one outlier in a fixed matrix, then transpose its pattern. Compare per-token and per-channel scales at equal bit and metadata budgets. Report untouched entries as well as the maximum error.

[KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](<https://arxiv.org/html/2402.02750#S3.SS2>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/34.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-quantization-outliers.html)

## Sampling and constrained decoding

[LLM decoding, calibration and sampling research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-decoding-research-ideas.md)

**Closest work**　Grammar-constrained decoding can eliminate prefixes without valid continuations. [Flexible and Efficient Grammar-Constrained Decoding](<https://arxiv.org/abs/2502.05111>)

**Comparison to run**　Enumerate a small grammar and compare masking with global conditioning. Equalize continuation masses as a control.

### Does a legal token mask preserve the distribution of valid strings?

If aa and bb are the only legal strings and have original masses 3/10 and 1/25, conditioning gives aa probability 15/17. A local mask keeps the original first-token probability of 3/5 for a, then forces the second token.

Enumerate all completions of a tiny grammar. Compare locally normalized decoding with rejection sampling from the full sequence distribution. Include equal continuation masses as a control.

[Flexible and Efficient Grammar-Constrained Decoding](<https://arxiv.org/abs/2502.05111>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/42.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/grammar-constrained-decoding.html)

### Can calibration change a greedy answer at fixed logits?

A single positive temperature preserves strict ordering. Confidence thresholds and sampling probabilities still change as the distribution spreads.

Compare argmax, threshold-based abstention and sampled decisions over the same logit rows. An argmax reversal calls for checking ties, low precision or another logit transformation.

[On Calibration of Modern Neural Networks](<https://proceedings.mlr.press/v70/guo17a/guo17a.pdf#page=6>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/37.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/temperature-calibration.html)

### Why can typical decoding drop the highest-probability token?

Nucleus sampling ranks by probability. Typical sampling ranks by distance from expected surprisal, so a very probable token can be unusually uninformative.

Build a skewed distribution with one large head and a diffuse tail. Match retained probability mass as closely as possible and compare the first excluded token and support overlap.

[The Curious Case of Neural Text Degeneration](<https://arxiv.org/abs/1904.09751>) · [Locally Typical Sampling](<https://arxiv.org/abs/2202.00666>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/38.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/typical-nucleus-sampling.html)

### How many logged samples carry an importance-weighted estimate?

For nonnegative weights the concentration diagnostic (Σw)²/Σw² approaches one when a single observation dominates. Equal sample counts can conceal very different weight concentration.

Compare untrimmed and clipped estimates across independent resamples. Report top weight share and sensitivity to dropping the largest weight. Check support before interpreting effective sample size.

[Effective Sample Size for Importance Sampling based on discrepancy measures](<https://arxiv.org/abs/1602.03572>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/39.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/importance-weight-ess.html)

### Why can contrastive decoding prefer an implausible token?

A very small probability can have the largest probability ratio if the other model assigns even less. Filtering by plausibility before taking the contrast changes the winner.

List both probabilities, their log difference and the eligibility flag for each candidate. Sweep the plausibility cutoff and inspect the point where a rare candidate becomes admissible.

[Contrastive Decoding: Open-ended Text Generation as Optimization](<https://arxiv.org/html/2210.15097#S3.SS1>) · [Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers](<https://arxiv.org/abs/2612.15491>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/61.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/contrastive-decoding-filter.html)

## Training, fine-tuning and alignment

[LLM fine-tuning, optimization and alignment research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-training-alignment-research-ideas.md)

**Closest work**　LoRA represents a weight update as a product of low-rank factors. [LoRA: Low-Rank Adaptation of Large Language Models](<https://arxiv.org/abs/2106.09685>)

**Comparison to run**　Move from aligned to orthogonal directions and compare the exact sum, factor addition and a rank-limited merge.

### Can a positive chosen-answer margin give a negative DPO logit?

DPO compares the policy’s log-odds gap with the reference gap. A positive policy gap can still fall below the reference preference.

Hold the policy scores fixed and vary only the reference log probabilities. Compare raw preference ordering with the sign of the reference-adjusted margin. Verify identical answer masks.

[Direct Preference Optimization: Your Language Model is Secretly a Reward Model](<https://arxiv.org/html/2305.18290#S4>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/57.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/dpo-reference-margin.html)

### What does GRPO lose when it centers rewards within each prompt?

Adding a constant to every reward in one group leaves centered advantages unchanged. Groups with identical relative ordering can hide different absolute quality.

Shift one group’s rewards and recompute the advantages. Add a zero-variance group to expose epsilon and filtering conventions. Track the fraction of prompts that produce no relative signal.

[DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](<https://arxiv.org/html/2402.03300#S4.SS1.SSS2>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/58.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/group-relative-advantage.html)

### Does a higher mean reward survive a generation length limit?

When difficult items generate longer responses, dropping incomplete sequences changes the mix of retained prompts. A higher average among survivors can accompany worse overall coverage.

Compare complete-case means, completion rates and outcomes over all attempts. Sweep the cap on the same logged trajectories and separate missing outcomes from assigned penalties.

[DAPO: An Open-Source LLM Reinforcement Learning System at Scale](<https://arxiv.org/html/2503.14476#S3.SS3>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/59.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reasoning-length-truncation.html)

### When does policy drift outweigh a reward improvement in RLHF?

For two candidates scored by reward minus β times KL, a reward advantage ΔR is offset by βΔKL. A positive KL difference puts the switching point at ΔR/ΔKL.

Use matched trajectories and a fixed reference. Compare rewards and divergences in consistent units. When the KL difference changes sign, rederive the inequality before applying a threshold.

[Direct Preference Optimization: Your Language Model is Secretly a Reward Model](<https://arxiv.org/html/2305.18290#S4>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/56.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reward-kl-tradeoff.html)

### Can temperature scaling make both distillation losses equivalent?

Multiplying by the squared temperature can compensate for a leading gradient scale. At finite temperature the two directed divergences still weight differences differently.

Evaluate both KL directions on an asymmetric three-token pair across temperatures. Separate gradient norm from direction. Repeat after removing the rare token to locate its contribution.

[Distilling the Knowledge in a Neural Network](<https://arxiv.org/abs/1503.02531>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/60.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/distillation-kl-direction.html)

### Where does probability go when a language model suppresses an error?

A decrease in wrong-answer probability only fixes how much mass leaves that answer. With three or more choices the distribution among the alternatives remains undetermined.

Construct two updates with the same loss of wrong-answer mass and different correct-answer gains. Compare them with the actual update rule. A binary choice removes this ambiguity.

[Neural Text Generation with Unlikelihood Training](<https://arxiv.org/html/1908.04319#S5.SS1>) · [Can Language Models Learn from Failures Alone at Test Time?](<https://arxiv.org/abs/2612.15433>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/62.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/negative-answer-supervision.html)

### When can two LoRA updates merge at the original rank?

Two rank-one updates can sum to rank two when their row and column directions differ. Adding the factors separately also introduces cross terms.

Compare the dense update sum with factor addition and a rank-limited approximation. Measure the discarded singular values and test aligned and orthogonal updates separately.

[LoRA: Low-Rank Adaptation of Large Language Models](<https://arxiv.org/abs/2106.09685>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/52.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/lora-merge-rank.html)

### How much does a long answer count in instruction tuning?

A token average gives longer responses more terms. An average of per-answer means gives each response equal total weight before other weighting is applied.

Pair a short answer and a long one with different per-token losses. Hold masks fixed and calculate each contribution under both reductions. Repeat after truncation.

[Tulu 3: Pushing Frontiers in Open Language Model Post-Training](<https://arxiv.org/html/2411.15124#S4.SS3.SSS2>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/55.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sft-answer-length-weighting.html)

### Does gradient accumulation reproduce a token-averaged loss?

Averaging two microbatch means gives each batch half the weight even if one contains nine times as many valid tokens. A global token mean weights them 1 to 9.

Keep the same examples and vary only their partition. Compare accumulated sums divided by total valid tokens with the mean of batch means. Count padding and ignored labels explicitly.

[Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour](<https://arxiv.org/abs/1706.02677>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/54.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-accumulation-tokens.html)

### How does moment initialization change Adam’s first update?

Zero-initialized first and second moments accumulate at different rates. Correcting only one moment changes the ratio used to set the first step.

Calculate a constant-gradient trace with both, one or neither correction. Repeat for small gradients where epsilon matters. Check the step counter and restored moments together after resume.

[Adam: A Method for Stochastic Optimization](<https://arxiv.org/abs/1412.6980>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/50.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adam-bias-correction.html)

### Why does L2 regularization shrink equal weights unequally in Adam?

An adaptive preconditioner scales a penalty gradient by coordinate. A decoupled decay step can shrink two equal weights equally even when their gradient histories differ.

Freeze the preconditioner and use two equal weights with unequal second moments. Compare coordinate shrinkage in both rules. Restore an isotropic preconditioner as a control.

[Decoupled Weight Decay Regularization](<https://arxiv.org/abs/1711.05101>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/51.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adamw-weight-decay.html)

### When does a sequence of small gradient updates vanish?

With integer storage, four updates of 1/4 from zero leave zero under nearest rounding after each step. Adding first and rounding once gives one. Independent unbiased rounding preserves the mean before clipping.

Compare nearest rounding, independent stochastic draws and a reused draw across four steps. Record endpoint means and variances, then repeat with a cap of one to reveal clipping bias.

[Deep Learning with Limited Numerical Precision](<https://arxiv.org/abs/1502.02551>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/53.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/stochastic-rounding-accumulation.html)

### Can gradient projection increase a task loss after a finite step?

Removing an opposing projection can leave one gradient exactly orthogonal to the update. A zero directional derivative leaves the finite-step change to curvature.

Use paired quadratic losses with the same gradients and different Hessians. Compare projected and unprojected updates over step sizes. Record both loss changes even when their sum falls.

[Gradient Surgery for Multi-Task Learning](<https://arxiv.org/abs/2001.06782>) · [Overcoming catastrophic forgetting in neural networks](<https://arxiv.org/abs/1612.00796>) · [Adafactor: Adaptive Learning Rates with Sublinear Memory Cost](<https://arxiv.org/abs/1804.04235>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/08.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-projection-conflict.html)

### How often should distributed training save a checkpoint?

Short intervals spend time saving state. Long intervals leave more work exposed to failure. In a rare-failure approximation those costs scale as 1/t and t.

Replay a failure trace with fixed save time, then model asynchronous writes. Locate the best interval under each policy. Correlated failures or overlapping saves can move the optimum.

[A First Order Approximation to the Optimum Checkpoint Interval](<https://doi.org/10.1145/361147.361115>) · [SPARe: Stacked Parallelism with Adaptive Reordering for Fault-Tolerant LLM Pretraining Systems with 100k+ GPUs](<https://arxiv.org/abs/2603.00357>) · [TierCheck: Tiered Checkpointing for Fault Tolerance in Large Language Model Training](<https://arxiv.org/abs/2605.17821>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/09.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/checkpoint-interval.html)

### Why does an absent token receive a gradient in a tied embedding?

A shared row accumulates gradients from lookup and prediction. Even when a token is absent from the input, full-vocabulary normalization can update its output row.

Decompose a single update by gradient path and token frequency. Compare their sum with a tied update before clipping. Repeat with separate clipping to test where the equivalence fails.

[Using the Output Embedding to Improve Language Models](<https://arxiv.org/abs/1608.05859>) · [From Contrastive Embeddings to Generative Manifolds: Vocabulary-Free Output Heads for Small Language Models](<https://arxiv.org/abs/2612.17062>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/46.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tied-token-embeddings.html)

### Can a tokenizer change reverse a perplexity ranking?

Token perplexity divides total negative log likelihood by token count. A change of segmentation changes that denominator even on identical bytes.

Match source strings byte for byte. Report total log loss, tokens, bytes and bits per byte under consistent boundary rules. Check whether the ordering survives the common denominator.

[Byte Latent Transformer: Patches Scale Better Than Tokens](<https://arxiv.org/abs/2412.09871>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/47.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/perplexity-tokenization.html)

### How should an LLM split extra compute between parameters and data?

Under a product budget, spending more on parameters leaves fewer training tokens at the same cost. The best split depends on the fitted rates of improvement along both axes.

Compare feasible parameter and token pairs on a constant-compute curve. Vary the fitted exponents within their uncertainty and identify allocations whose ranking reverses.

[Training Compute-Optimal Large Language Models](<https://arxiv.org/abs/2203.15556>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/48.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/compute-optimal-scaling.html)

### How many fresh tokens is an extra training epoch worth?

Repeated tokens count fully toward compute even if each repeat adds less information. Converting repeats to fresh-token equivalents depends on the learning curve and evaluation target.

Match total training tokens across fresh and replayed data conditions in existing logs. Separate held-out domains and duplication levels. Check whether one discount fits every repeat.

[Scaling Data-Constrained Language Models](<https://arxiv.org/abs/2305.16264>) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/49.md) · [Reading guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/repeated-training-data.html)
