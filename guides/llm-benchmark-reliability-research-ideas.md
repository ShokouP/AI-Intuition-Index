# LLM benchmark reliability and evaluation research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-benchmark-reliability-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#evaluation)

A leaderboard aggregates differences across examples. The same lead can change significance when disagreement counts change and can reverse sign when the population changes.

## What could reverse a leaderboard comparison?

With binary predictions, first reconstruct the paired win and loss counts. Keep the pairs together when resampling. Then reweight the same pairs by task group to separate sample uncertainty from changes in the intended deployment mix.

**Data to retain**　Item and group IDs, pairing key, both system outcomes, sample weight and dataset version.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## McNemar’s test for aggregate LLM benchmark scores

[Can aggregate accuracy identify a significant paired difference?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mcnemar-aggregate-scores.html) The exact McNemar test uses discordant pairs. Equal accuracy gains can fall on opposite sides of a significance threshold when the overlaps differ.

Enumerate the joint tables consistent with the published repair and regression counts. If the feasible p-values straddle the decision threshold, request an overlap count or per-item predictions.

For a common binary test set, the net accuracy gain in counts gives wins minus losses. Ask for wins plus losses as well. Both counts can then be recovered even if the authors cannot release individual predictions.

[Denoising Iterative Self-Correction: Structured Verification Loops for Reliable LLM Reasoning](<https://arxiv.org/abs/2606.21724>) · [Training Verifiers to Solve Math Word Problems](<https://arxiv.org/abs/2110.14168>) · [LLMs Gaming Verifiers: RLVR can Lead to Reward Hacking](<https://arxiv.org/abs/2604.15149>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mcnemar-aggregate-scores.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/11.md)

## Paired bootstrap confidence intervals for LLM leaderboards

[How often would resampling reverse an LLM benchmark ranking?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-ranking-uncertainty.html) The stability of a leaderboard gap depends on the distribution of paired score differences. Large gains on a few examples can dominate the mean.

Resample shared item IDs for both systems and record ties and reversals. Repeat with clusters when prompts share a source. Compare the two estimates before reporting leaderboard stability.

Sample item IDs once for each bootstrap replicate and use the same draw for both systems. When questions share a passage, repeat the analysis with passage-level resampling to measure sensitivity to dependence.

[Statistical Significance Tests for Machine Translation Evaluation](<https://aclanthology.org/W04-3250.pdf#page=6>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-ranking-uncertainty.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/80.md)

## LLM benchmark drift and ranking reversals under covariate shift

[How much task mixture shift would reverse a model ranking?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-benchmark-distribution-shift.html) An LLM leaderboard can change when the task mixture changes even if every within-group score is stable. Reweighting estimates the crossover.

Estimate paired differences by group, then sweep the mixture weights. Compare the reweighted prediction with a later sample. A change within groups requires more than a mixture correction.

Estimate the lead under the new input mixture using the old within-group scores. Compare it with the observed lead and its sampling uncertainty. A remaining discrepancy motivates checking for a change within groups.

[Covariate Shift Adaptation by Importance Weighted Cross Validation](<https://www.jmlr.org/papers/volume8/sugiyama07a/sugiyama07a.pdf#page=4>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-benchmark-distribution-shift.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/81.md)

## Benchmark contamination and test order permutation

[Can a permutation test distinguish memorization from benchmark structure?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-contamination-order.html) A black-box contamination test can favor the original test order because adjacent examples share context. Block permutations preserve local dependencies.

Compare unrestricted and block-preserving permutations. Freeze the scoring rule and account for ties. If the rank changes sharply, isolate sequence structure before attributing it to exposure.

Shuffle whole passages with their questions attached, then compare with a shuffle of individual questions. An effect that appears only when passage structure is destroyed warrants a check for coherence effects.

[Proving Test Set Contamination in Black Box Language Models](<https://arxiv.org/abs/2310.17623>) · [WildIng: A Wildlife Image Invariant Representation Model for Geographical Domain Shift](<https://arxiv.org/abs/2601.00993>) · [OpenWildlife: Open-Vocabulary Multi-Species Wildlife Detector for Geographically-Diverse Aerial Imagery](<https://arxiv.org/abs/2506.19204>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/benchmark-contamination-order.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/18.md)

## Zero failures and confidence bounds for LLM evaluation

[How much evidence does a counterexample search with no failures provide?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/counterexample-search-coverage.html) A zero-failure confidence bound depends on the number of independent trials under a stated distribution. Adaptive prompt revisions change that denominator.

Separate discovery from a fresh audit sampled from a declared distribution. Report independent trials and the one-sided bound 1−0.05^(1/n). Repeated variants of one seed require a dependence analysis.

Keep seed prompts in separate groups. Use the exploratory search to identify possible failures, then take a fresh independent sample for the probability estimate. Counting related variations as new trials can make the interval artificially narrow.

[Mathematical Discoveries from Program Search with Large Language Models](<https://github.com/google-deepmind/funsearch>) · [A 50-Vertex Cubic Counterexample to the Domination-versus-Edge-Domination Conjecture](<https://arxiv.org/abs/2609.10783>) · [The signature and cusp geometry of hyperbolic knots](<https://arxiv.org/abs/2111.15323>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/counterexample-search-coverage.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/13.md)

## Training data selection and rejection sampling bias

[How can an audit estimate false rejections in LLM data filtering?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/data-filter-audit.html) A review queue optimized to rescue useful training examples overrepresents likely mistakes. Estimating the rejection rate requires known sampling probabilities.

Allocate part of the review budget to random samples in each rejection stratum. Compare rescued counts and probability-weighted error estimates. A stratum with zero inclusion probability prevents a full-population estimate.

Keep the selection probability with each reviewed record. A high recovery rate in a priority queue can coexist with a low false-rejection rate overall. Compare a weighted estimate with the same sample scored as if it were uniform.

[DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](<https://arxiv.org/abs/2305.10429>) · [Self-Instruct: Aligning Language Models with Self-Generated Instructions](<https://arxiv.org/abs/2212.10560>) · [Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility](<https://arxiv.org/abs/2609.29988>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/data-filter-audit.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/07.md)

## LLM routing accuracy and the oracle gap

[How much can a router gain from two LLMs with equal accuracy?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paired-accuracy-overlap.html) Paired errors determine the ceiling for model selection. A cheap routing signal can recover only the part of that ceiling it can predict before inference.

Join outcomes by item ID. On held-out items compare the best fixed choice, a pre-answer signal and the oracle. Charge for acquiring the signal. A large oracle gap can coexist with zero usable gain.

Make a two-by-two table of correct and incorrect answers. A router earns its advantage on the two off-diagonal cells alone. Score its decisions there, then multiply by the frequency of disagreements on the full test set.

[RouteLLM](https://arxiv.org/abs/2406.18665)  
Compare the router with a random assignment at the same call rate. Use the oracle only to bound the remaining opportunity.

[Simulating Study Data to Support Expected Value of Sample Information Calculations: A Tutorial](<https://pmc.ncbi.nlm.nih.gov/articles/PMC8793320/>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paired-accuracy-overlap.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/01.md)
