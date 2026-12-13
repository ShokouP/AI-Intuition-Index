# LLM decoding, calibration and sampling research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-decoding-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#decoding)

A decoder can return legal strings, keep the greedy answer and still change the distribution sampled by users. Each property has its own comparison.

## Does a decoder preserve the probability law it promises?

Choose a vocabulary small enough to enumerate every valid continuation. Compare the probability assigned to each complete string, then inspect the earliest prefix where the conditional probabilities diverge. A fixed answer key alone misses this change.

**Data to retain**　Raw logits, eligible tokens, normalized probabilities, prefix mass and probability of each completed sequence.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## Grammar-constrained decoding and conditional sampling

[Does a legal token mask preserve the distribution of valid strings?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/grammar-constrained-decoding.html) A grammar mask checks whether a prefix can be completed. Exact conditioning also depends on the probability mass of its legal continuations.

Enumerate all completions of a tiny grammar. Compare locally normalized decoding with rejection sampling from the full sequence distribution. Include equal continuation masses as a control.

Enumerate the valid leaves of a short prefix tree and sum their original probabilities below each child. Compare those branch weights with local renormalization. Unequal continuation masses identify the first biased choice.

[Flexible and Efficient Grammar-Constrained Decoding](<https://arxiv.org/abs/2502.05111>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/grammar-constrained-decoding.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/42.md)

## Temperature scaling and LLM confidence calibration

[Can calibration change a greedy answer at fixed logits?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/temperature-calibration.html) A positive temperature preserves the top token at a fixed decoding step. An abstention threshold can turn the same confidence change into a different decision.

Compare argmax, threshold-based abstention and sampled decisions over the same logit rows. An argmax reversal calls for checking ties, low precision or another logit transformation.

For identical logits, report the top token, its calibrated probability and the accept-or-abstain action side by side. If the token changes, inspect tie handling, precision or another logit transformation.

[Is That Your Final Answer?](https://aclanthology.org/2025.acl-short.50/) · [Reference implementation](https://github.com/wjurayj/final_answer)  
Fix a target coverage on validation data. Compare the error rate of the accepted answers at that coverage and at a fixed numeric threshold.

[On Calibration of Modern Neural Networks](<https://proceedings.mlr.press/v70/guo17a/guo17a.pdf#page=6>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/temperature-calibration.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/37.md)

## Typical sampling versus top-p nucleus sampling

[Why can typical decoding drop the highest-probability token?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/typical-nucleus-sampling.html) Locally typical sampling ranks tokens by how close their information content is to entropy. The most probable token can be far from that target.

Build a skewed distribution with one large head and a diffuse tail. Match retained probability mass as closely as possible and compare the first excluded token and support overlap.

Construct a distribution with one dominant token and a long tail. At the same cumulative mass cutoff, compare the order in which each sampler admits tokens and the retained mass after rounding the cutoff.

[The Curious Case of Neural Text Degeneration](<https://arxiv.org/abs/1904.09751>) · [Locally Typical Sampling](<https://arxiv.org/abs/2202.00666>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/typical-nucleus-sampling.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/38.md)

## Effective sample size in off-policy LLM evaluation

[How many logged samples carry an importance-weighted estimate?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/importance-weight-ess.html) Importance weights can concentrate most of an off-policy estimate on one trajectory. Effective sample size summarizes that concentration but cannot reveal missing actions.

Compare untrimmed and clipped estimates across independent resamples. Report top weight share and sensitivity to dropping the largest weight. Check support before interpreting effective sample size.

Plot the largest normalized weight beside the effective sample size. Then remove an action from the logging policy entirely. The observed weights may look stable even though the target now uses an unobserved action.

[Effective Sample Size for Importance Sampling based on discrepancy measures](<https://arxiv.org/abs/1602.03572>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/importance-weight-ess.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/39.md)

## Contrastive decoding and the plausibility constraint

[Why can contrastive decoding prefer an implausible token?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/contrastive-decoding-filter.html) A large expert-to-amateur likelihood ratio can arise from two tiny probabilities. The plausibility threshold determines which tokens may compete.

List both probabilities, their log difference and the eligibility flag for each candidate. Sweep the plausibility cutoff and inspect the point where a rare candidate becomes admissible.

Sort candidates first by the expert probability and then by the log ratio. Inspect the greatest rank reversal. Recompute the ranking after filtering and record how sensitive it is to the eligibility threshold.

[Contrastive Decoding: Open-ended Text Generation as Optimization](<https://arxiv.org/html/2210.15097#S3.SS1>) · [Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers](<https://arxiv.org/abs/2612.15491>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/contrastive-decoding-filter.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/61.md)
