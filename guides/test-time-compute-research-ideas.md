# Adaptive test-time compute and LLM reasoning research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#reasoning)

A hard question may stay wrong after extra computation. Estimate the incremental value of more reasoning from the repairs and regressions it causes on the same inputs.

## Which inputs benefit from another reasoning step?

Take a fixed set of short and extended runs. Allocate extra work by early confidence and then permute assignments within equal-cost strata. A comparison with the same number of long runs isolates what the confidence signal knows about improvement.

**Data to retain**　Prompt ID, pre-decision confidence, short and long answers, correctness, prompt tokens and reasoning tokens.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## Adaptive test-time compute allocation for LLM reasoning

[Does first-answer confidence help allocate an LLM inference budget?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html) An adaptive reasoning policy can beat a weak fixed budget by changing the mix of short and long answers. Shuffle that mix to isolate prompt selection.

Select fixed budgets on validation data. On held-out traces compare the best feasible fixed policy, shuffled assignments and the router. Charge for routing and keep the total compute cap unchanged.

For a small language model, compare a first-answer confidence threshold with the best validation-tuned fixed budget and a shuffled allocation. Within matched cost groups keep the number of extensions unchanged. Record tokens spent estimating confidence, then compare net repairs on held-out questions.

[Is That Your Final Answer?](https://aclanthology.org/2025.acl-short.50/) · [Reference implementation](https://github.com/wjurayj/final_answer)  
Changing an abstention threshold changes which answers are scored. For a compute allocation study, hold coverage fixed and compare which prompts receive extra work.

[Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters](<https://arxiv.org/abs/2408.03314>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/44.md)

## LLM self-correction and adaptive second-pass routing

[Can first-answer confidence predict which prompts need revision?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/second-pass-revision.html) Low confidence may identify an incorrect answer that another pass cannot repair. Selective revision depends on the difference between fixes and regressions.

Log the four first-pass and second-pass correctness cells. Compare an observable gate with random selection at equal cost. Keep reference answers out of the gate inputs.

Group first answers by a signal computed before revision. Within each group retain both directions of change. Compare the ordering by initial error rate with the ordering by net repairs per unit of added compute.

[Is That Your Final Answer?](https://aclanthology.org/2025.acl-short.50/) · [Reference implementation](https://github.com/wjurayj/final_answer)  
Confidence can predict whether to abstain. A second pass poses a different question. Among low-confidence answers, which ones are actually repaired?

[Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](<https://arxiv.org/abs/2511.08577>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/second-pass-revision.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/21.md)

## Adaptive depth in looped Transformers

[When does a deeper Transformer loop break more answers than it repairs?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-depth-repairs.html) An early exit policy needs both correction and regression rates. Compare the two transitions at each recurrent depth before extrapolating an accuracy curve.

Pair first and second outputs at a fixed answer length. Estimate both transition rates by difficulty. If they vary with depth, discard the single stationary threshold.

Estimate the transition matrix on the inputs that actually reach each loop. A gate that already removed easy examples changes the mix of remaining inputs, so a threshold fitted on the full set may move.

[Universal Transformers](<https://arxiv.org/abs/1807.03819>) · [Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts](<https://arxiv.org/abs/2607.20519>) · [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](<https://arxiv.org/abs/2507.10524>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-depth-repairs.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/02.md)

## Selective block looping in recurrent Transformers

[Does block order matter at a fixed Transformer depth budget?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-transformer-block-order.html) Equal numbers of layer calls can implement different functions. Repeating a whole stack interleaves updates that local block repetition keeps together.

Compare two legal execution orders with equal block counts and an explicit cache policy. Include commuting transforms as a negative control and log the first state divergence.

Write out the order of block applications for each legal schedule. Compare a commuting example with a noncommuting pair. Holding the call count fixed isolates order only when every schedule uses the same blocks equally often.

[Training-Free Looped Transformers](<https://arxiv.org/abs/2605.23872>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-transformer-block-order.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/19.md)

## Residual error bounds for deep equilibrium models

[Can a recurrent model stop with a small residual and a large error?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/fixed-point-stopping.html) A small fixed-point residual can be misleading near a weak contraction. The contraction factor determines how much error the stopping tolerance permits.

Sweep q on a scalar recurrence at a fixed residual tolerance. Compare residual stopping with a known solution. With no contraction certificate, measure output stability independently.

For a scalar affine recurrence, solve the fixed point and plot the residual and true error at every step. The gap widens near a contraction factor of one. A numerical residual alone cannot certify the contraction assumption.

[Deep Equilibrium Models](<https://arxiv.org/abs/1909.01377>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/fixed-point-stopping.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/20.md)

## Self-consistency voting with correlated reasoning errors

[Why does chain-of-thought self-consistency stop improving?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/self-consistency-correlated-errors.html) Reasoning paths can repeat a shared mistake on the same questions. A fixed marginal error rate allows very different returns from extra samples.

Group paths by item and estimate joint failure across seeds and prompt families. Compare a shuffled independent baseline with intact groups at equal vote counts.

Keep each question’s full vote vector. Contrast random subsets of its own paths with votes pooled across questions at the same marginal accuracy. The pooled version removes the item-specific dependence of interest.

[Difficulty-Adaptive Self-Consistency](https://aclanthology.org/2025.findings-naacl.383/) · [Sampling code and examples](https://github.com/WangXinglin/DSC)  
Within each difficulty band, estimate how often independent samples land on the same wrong answer. Check whether increasing the sample budget changes that fraction.

[Self-Consistency Improves Chain of Thought Reasoning in Language Models](<https://arxiv.org/abs/2203.11171>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/self-consistency-correlated-errors.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/43.md)

## Early stopping and confidence in self-consistency decoding

[When does an early voting exit preserve the wrong LLM answer?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/early-stopping-self-consistency.html) Agreement with the final vote and correctness against the answer key are separate outcomes. Measure both before attributing a gain to confidence-based stopping.

Replay identical vote streams under a lead rule and a confidence rule. Log votes saved, flips against the full vote and errors against ground truth. Stratify by shared failure patterns.

Cross-tabulate early and full decisions against the gold label. The cell where both agree on an error can grow even as the stopping rule looks more faithful. Track that cell across confidence thresholds.

[Difficulty-Adaptive Self-Consistency](https://aclanthology.org/2025.findings-naacl.383/) · [Sampling code and examples](https://github.com/WangXinglin/DSC)  
With the same total number of paths, compare stopping on agreement with allocating by predicted difficulty. Count unanimous errors in each group.

[CGES: Confidence-Guided Early Stopping for Efficient and Accurate Self-Consistency](<https://arxiv.org/abs/2511.02603>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/early-stopping-self-consistency.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/45.md)

## Exact early stopping for self-consistency voting

[How early can self-consistency stop without changing the vote?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/irrevocable-majority.html) The leader in a fixed-budget majority vote is safe once its margin exceeds all remaining votes. The tie-breaking rule decides the equality case.

Replay vote prefixes against a fixed full budget. Compare strict and non-strict stopping under the actual tie rule. Check every stopped decision against its full prefix completion.

Retain the runner-up count at each prefix. Replay the boundary prefix with every remaining vote assigned to that runner-up and apply the production tie rule. This checks the guarantee without assuming independent samples.

[CGES: Confidence-Guided Early Stopping for Efficient and Accurate Self-Consistency](<https://arxiv.org/abs/2511.02603>) · [PICARD: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models](<https://arxiv.org/abs/2109.05093>) · [Beam Search, Self-Consistency, and the Limits of Inference-Time Scaling for Grammar-Constrained Text-to-SQL in Small Language Models](<https://arxiv.org/abs/2608.25761>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/irrevocable-majority.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/10.md)

## Proof search and verification cost in formal reasoning

[How much work remains after a proof search expands a node?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/proof-search-verification.html) Proof assistants can require every subgoal of one tactic to close. A search tree with many alternative tactics has a different completion cost.

Compare proof trees with matched node counts and different branching patterns. Record open obligations, verified leaves and cumulative checker time. Credit a parent only after its required children close.

Tag each branch as a choice among tactics or a set of required subgoals. Record verifier calls, failed branches and outstanding obligations. Equal node counts can then be compared at the same completion criterion.

[DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search](<https://arxiv.org/html/2408.08152#S3.SS1>) · [FM-Pochi-32B: Beyond Open Weights With A Fully Open IMO-Medalist LLM to Study Emergent Math Reasoning](<https://arxiv.org/abs/2612.17241>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/proof-search-verification.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/63.md)
