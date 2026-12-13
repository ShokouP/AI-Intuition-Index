# Mixture-of-experts routing and model sparsity research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mixture-of-experts-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#routing)

Changing top-k can replace an expert, move the normalization denominator and consume scarce capacity. One downstream score combines all three changes.

## Which change in an MoE routing decision affected the prediction?

Work through a scalar mixture with a common residual. First vary only the set of weights used in the denominator. Then permit actual expert replacement. Compare intermediate readouts at each step before interpreting changes in the final decision.

**Data to retain**　Candidate scores, active set, normalized weights, expert outputs, residual and remaining expert capacity.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## Zero experts and top-k MoE gate normalization

[Can a zero-output expert flip a mixture-of-experts prediction?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-zero-expert.html) A zero expert with positive routing weight can shrink a normalized MoE output enough to reverse the sign after a residual connection.

Inspect the denominator after routing. Compare inclusion and exclusion of the zero expert while retaining all other weights and outputs. If a live expert was displaced, isolate that change separately.

Hold the selected nonzero experts fixed. Log the weight sum before and after the zero expert enters. If top-k admission also displaces an active expert, run the displacement case separately to identify how much of the change comes from the denominator.

[Mixtral of Experts](<https://arxiv.org/abs/2401.04088>) · [DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](<https://arxiv.org/abs/2401.06066>) · [LongCat-Flash Technical Report](<https://arxiv.org/abs/2509.01322>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-zero-expert.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/03.md)

## Shared experts and decision margins in DeepSeekMoE

[Can a shared expert reverse which routing action wins?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-shared-expert.html) An identical shared expert contribution cancels in a linear difference. A threshold or loss applied afterward can still change the preferred action.

Keep routed outputs fixed and sweep the shared contribution. Compare raw differences with task loss and decision flips. Check whether the reported gain survives a linear readout.

Measure the routed difference before adding the shared branch, then measure the final loss difference after addition. A stable first quantity and a changing second one identify sensitivity to the downstream decision rule.

[DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](<https://arxiv.org/abs/2401.06066>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-shared-expert.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/25.md)

## Expert Choice routing and MoE token coverage

[Why can fully occupied MoE experts still skip tokens?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-capacity-coverage.html) Expert Choice constrains how many tokens each expert accepts. The union of the selected sets determines how many distinct tokens receive computation.

Keep the same expert quotas and vary the overlap of selected tokens. Report uncovered tokens, repeated assignments and fallback work together. A coverage constraint changes the feasible routing set.

Plot the histogram of expert assignments per token, including the zero bin. Hold each expert’s load fixed and vary the overlap of their selected tokens. Load balance alone cannot recover the zero bin.

[Mixture-of-Experts with Expert Choice Routing](<https://arxiv.org/abs/2202.09368>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-capacity-coverage.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/24.md)

## Dynamic top-k MoE routing with a limited expert budget

[Should a router spend its last expert call on the current token?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-budget-over-time.html) A router may gain on this token while sacrificing a better use of the same call later. The tradeoff depends on whether unused expert capacity carries forward.

Compare greedy and two-step allocation on matched request pairs. Sweep the distribution of the second request. Include a budget that resets each step as a control.

Compare two token orders with the same gains and one transferable extra activation. Repeat with a separate quota at each token. If saving a call is impossible, the opportunity cost from the later token disappears.

[Uncertainty Is Not Enough: Value-of-Information Routing for Mixtures of LoRA Experts](<https://arxiv.org/abs/2608.02528>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-budget-over-time.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/26.md)

## Joint adaptive depth and mixture-of-experts routing

[Do extra Transformer depth and extra experts have additive value?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/depth-routing-interaction.html) A second pass can change which specialist is useful. A factorial ablation reveals the interaction that separate depth and routing comparisons leave unresolved.

Evaluate a two-by-two grid of depth and routing choices on each item. Subtract both single changes from the joint improvement. Compare feasible choices again under the same total cost.

Collect one outcome for every combination of the two depth choices and two expert choices. Subtract the expert gain at shallow depth from that at greater depth, then repeat with compute charges included.

[MoRE: Mixture of Reused Experts](<https://arxiv.org/abs/2609.18176>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/depth-routing-interaction.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/27.md)
