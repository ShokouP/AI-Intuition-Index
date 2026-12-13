# LLM fine-tuning, optimization and alignment research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-training-alignment-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#training)

Loss reductions, reward normalization and adapter composition can change a training objective even when the data and nominal hyperparameters stay fixed.

## Which examples actually determine a parameter update?

Trace one variable-length batch through masking and reduction. Compare each example’s coefficient with the coefficient under a global token mean. Then isolate the optimizer step or the adapter merge, holding the incoming gradient fixed.

**Data to retain**　Valid target count, reduction rule, sequence loss, reward group, reference log probability and update norm.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## Direct preference optimization and the DPO reference margin

[Can a positive chosen-answer margin give a negative DPO logit?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/dpo-reference-margin.html) Direct preference optimization measures the change in preference relative to a reference policy. The raw policy ordering leaves that change unknown.

Hold the policy scores fixed and vary only the reference log probabilities. Compare raw preference ordering with the sign of the reference-adjusted margin. Verify identical answer masks.

Store the chosen and rejected sequence log probabilities for both policies. Subtract the reference gap from the policy gap before checking its sign. A change in length normalization or answer masking changes the quantity being compared.

[Direct Preference Optimization: Your Language Model is Secretly a Reward Model](<https://arxiv.org/html/2305.18290#S4>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/dpo-reference-margin.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/57.md)

## GRPO group reward normalization and advantage collapse

[What does GRPO lose when it centers rewards within each prompt?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/group-relative-advantage.html) Group-relative advantages remove a shared reward offset. A group of uniformly strong answers and a group of uniformly weak ones can both have zero spread.

Shift one group’s rewards and recompute the advantages. Add a zero-variance group to expose epsilon and filtering conventions. Track the fraction of prompts that produce no relative signal.

Track the raw mean and fraction of zero-variance groups alongside the normalized advantage. With no within-group differences, check how the implementation handles the denominator and whether any other loss still contributes a gradient.

[DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](<https://arxiv.org/html/2402.03300#S4.SS1.SSS2>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/group-relative-advantage.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/58.md)

## Response truncation bias in LLM reinforcement learning

[Does a higher mean reward survive a generation length limit?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reasoning-length-truncation.html) A token cap can remove the hardest prompts from the scored sample. Reward among completed sequences then changes with the completion rate.

Compare complete-case means, completion rates and outcomes over all attempts. Sweep the cap on the same logged trajectories and separate missing outcomes from assigned penalties.

Report completion and conditional reward by prompt difficulty. For unscored attempts, use the lower and upper possible reward to bound the full-prompt average. A ranking inside that interval depends on how the missing responses are scored.

[DAPO: An Open-Source LLM Reinforcement Learning System at Scale](<https://arxiv.org/html/2503.14476#S3.SS3>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reasoning-length-truncation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/59.md)

## KL penalties in reinforcement learning from human feedback

[When does policy drift outweigh a reward improvement in RLHF?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reward-kl-tradeoff.html) A larger reward may lose under a KL-regularized objective. The reward gap and divergence gap determine where two policies switch order.

Use matched trajectories and a fixed reference. Compare rewards and divergences in consistent units. When the KL difference changes sign, rederive the inequality before applying a threshold.

Keep the reference policy and prompt distribution fixed. Plot both objectives against the penalty coefficient. When the policies have equal divergence, their curves are parallel and the usual ratio has no finite switching point.

[Direct Preference Optimization: Your Language Model is Secretly a Reward Model](<https://arxiv.org/html/2305.18290#S4>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/reward-kl-tradeoff.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/56.md)

## Forward and reverse KL in knowledge distillation

[Can temperature scaling make both distillation losses equivalent?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/distillation-kl-direction.html) High temperature can align leading gradient scales while forward and reverse KL still penalize rare outcomes differently at finite temperature.

Evaluate both KL directions on an asymmetric three-token pair across temperatures. Separate gradient norm from direction. Repeat after removing the rare token to locate its contribution.

Use a three-token example with a rare teacher mode. Move the student probability of that mode toward zero and compare the two directed losses under the same temperature schedule and multiplier.

[Distilling the Knowledge in a Neural Network](<https://arxiv.org/abs/1503.02531>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/distillation-kl-direction.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/60.md)

## Unlikelihood training and negative answer supervision

[Where does probability go when a language model suppresses an error?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/negative-answer-supervision.html) Unlikelihood training can reduce a wrong answer’s probability while leaving several alternatives. The correct answer receives only part of the freed mass.

Construct two updates with the same loss of wrong-answer mass and different correct-answer gains. Compare them with the actual update rule. A binary choice removes this ambiguity.

Compare updates on the same candidate set and track the change for every alternative. Give one distractor most of the released probability. This counterexample tests what the negative label alone can establish.

[Neural Text Generation with Unlikelihood Training](<https://arxiv.org/html/1908.04319#S5.SS1>) · [Can Language Models Learn from Failures Alone at Test Time?](<https://arxiv.org/abs/2612.15433>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/negative-answer-supervision.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/62.md)

## LoRA adapter merging and low-rank approximation

[When can two LoRA updates merge at the original rank?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/lora-merge-rank.html) The sum of low-rank weight updates can need a larger rank than either adapter. The singular values of the sum reveal the cost of compression.

Compare the dense update sum with factor addition and a rank-limited approximation. Measure the discarded singular values and test aligned and orthogonal updates separately.

Form the dense sum of the scaled updates before truncation. Compare its tail singular values with the error from adding factors directly. One error comes from rank limits and the other from cross terms.

[LoRA: Low-Rank Adaptation of Large Language Models](<https://arxiv.org/abs/2106.09685>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/lora-merge-rank.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/52.md)

## Response length bias in supervised fine-tuning

[How much does a long answer count in instruction tuning?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sft-answer-length-weighting.html) Token-level and example-level means assign different influence to long responses. Prompt masking and the reduction order determine the effective weights.

Pair a short answer and a long one with different per-token losses. Hold masks fixed and calculate each contribution under both reductions. Repeat after truncation.

Duplicate only the supervised tokens of one response while holding their average loss fixed. Recompute that answer’s weight under each reduction. Exclude padding and masked prompt tokens from the count.

[Tulu 3: Pushing Frontiers in Open Language Model Post-Training](<https://arxiv.org/html/2411.15124#S4.SS3.SSS2>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sft-answer-length-weighting.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/55.md)

## Gradient accumulation with variable-length sequences

[Does gradient accumulation reproduce a token-averaged loss?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-accumulation-tokens.html) Microbatch averaging can overweight short sequences. Reproducing the full-batch gradient requires a denominator based on all valid target tokens.

Keep the same examples and vary only their partition. Compare accumulated sums divided by total valid tokens with the mean of batch means. Count padding and ignored labels explicitly.

Log each microbatch’s sum of losses and count of unmasked targets. Compare their global ratio with the mean of the local ratios, including the final partial accumulation window.

[Accurate, Large Minibatch SGD: Training ImageNet in 1 Hour](<https://arxiv.org/abs/1706.02677>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-accumulation-tokens.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/54.md)

## Adam bias correction and the first optimizer step

[How does moment initialization change Adam’s first update?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adam-bias-correction.html) Adam’s first and second moments warm up at different rates. Correcting only one changes the scale of the initial parameter step.

Calculate a constant-gradient trace with both, one or neither correction. Repeat for small gradients where epsilon matters. Check the step counter and restored moments together after resume.

Feed a constant scalar gradient into the update equations. Compare each moment before and after correction with the same epsilon placement. A mismatch remaining after warm-up suggests a difference beyond initialization.

[Adam: A Method for Stochastic Optimization](<https://arxiv.org/abs/1412.6980>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adam-bias-correction.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/50.md)

## AdamW versus L2 regularization in adaptive optimizers

[Why does L2 regularization shrink equal weights unequally in Adam?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adamw-weight-decay.html) An L2 penalty enters the adaptive gradient calculation. Decoupled weight decay applies shrinkage separately from the coordinate-specific preconditioner.

Freeze the preconditioner and use two equal weights with unequal second moments. Compare coordinate shrinkage in both rules. Restore an isotropic preconditioner as a control.

Give two equal parameters different second-moment histories and hold the current task gradients at zero. Inspect the change attributable to regularization after accounting for old momentum in both runs.

[Decoupled Weight Decay Regularization](<https://arxiv.org/abs/1711.05101>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/adamw-weight-decay.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/51.md)

## Stochastic rounding in low-precision training

[When does a sequence of small gradient updates vanish?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/stochastic-rounding-accumulation.html) Rounding after each step can erase a signal that survives accumulation in higher precision. Clipping changes the mean even for unbiased stochastic rounding.

Compare nearest rounding, independent stochastic draws and a reused draw across four steps. Record endpoint means and variances, then repeat with a cap of one to reveal clipping bias.

Enumerate the possible endpoints under independent draws and under one shared random draw. Compare both the spread and the average. Saturation near a storage limit can turn a variance difference into a mean difference.

[Deep Learning with Limited Numerical Precision](<https://arxiv.org/abs/1502.02551>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/stochastic-rounding-accumulation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/53.md)

## PCGrad and gradient conflict in multi-task learning

[Can gradient projection increase a task loss after a finite step?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-projection-conflict.html) PCGrad removes a conflicting gradient component. Curvature governs what happens when the resulting direction has zero first-order effect on a task.

Use paired quadratic losses with the same gradients and different Hessians. Compare projected and unprojected updates over step sizes. Record both loss changes even when their sum falls.

Evaluate the loss along the projected direction at two step sizes. A change that scales quadratically as the step shrinks is evidence to examine the curvature term before blaming an error in the projection.

[Gradient Surgery for Multi-Task Learning](<https://arxiv.org/abs/2001.06782>) · [Overcoming catastrophic forgetting in neural networks](<https://arxiv.org/abs/1612.00796>) · [Adafactor: Adaptive Learning Rates with Sublinear Memory Cost](<https://arxiv.org/abs/1804.04235>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gradient-projection-conflict.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/08.md)

## Checkpoint intervals for fault-tolerant LLM training

[How often should distributed training save a checkpoint?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/checkpoint-interval.html) Checkpoint frequency balances time spent writing state against the work replayed after failures. An asynchronous save changes which time counts.

Replay a failure trace with fixed save time, then model asynchronous writes. Locate the best interval under each policy. Correlated failures or overlapping saves can move the optimum.

Record when the new checkpoint becomes recoverable. A failure after the write begins but before it completes can require replay from an older version. A timestamp taken at submission will hide this exposure.

[A First Order Approximation to the Optimum Checkpoint Interval](<https://doi.org/10.1145/361147.361115>) · [SPARe: Stacked Parallelism with Adaptive Reordering for Fault-Tolerant LLM Pretraining Systems with 100k+ GPUs](<https://arxiv.org/abs/2603.00357>) · [TierCheck: Tiered Checkpointing for Fault Tolerance in Large Language Model Training](<https://arxiv.org/abs/2605.17821>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/checkpoint-interval.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/09.md)

## Weight tying and embedding gradients in language models

[Why does an absent token receive a gradient in a tied embedding?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tied-token-embeddings.html) A shared input and output embedding row receives updates through two paths. Full-vocabulary prediction can change a row that the prompt never looks up.

Decompose a single update by gradient path and token frequency. Compare their sum with a tied update before clipping. Repeat with separate clipping to test where the equivalence fails.

Write the two gradient contributions separately for an absent token. Then compare full softmax with a restricted output set that excludes the token. This isolates the path responsible for the update.

[Using the Output Embedding to Improve Language Models](<https://arxiv.org/abs/1608.05859>) · [From Contrastive Embeddings to Generative Manifolds: Vocabulary-Free Output Heads for Small Language Models](<https://arxiv.org/abs/2612.17062>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tied-token-embeddings.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/46.md)

## Comparing LLM perplexity across tokenizers

[Can a tokenizer change reverse a perplexity ranking?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/perplexity-tokenization.html) Per-token perplexity depends on how the same text is segmented. A shared byte denominator makes the likelihood accounting easier to compare.

Match source strings byte for byte. Report total log loss, tokens, bytes and bits per byte under consistent boundary rules. Check whether the ordering survives the common denominator.

Start from identical UTF-8 bytes. Record token count, scored bytes and total log loss for each segmentation. Before reporting bits per byte, align text normalization and the treatment of prompts and boundary symbols.

[Byte Latent Transformer: Patches Scale Better Than Tokens](<https://arxiv.org/abs/2412.09871>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/perplexity-tokenization.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/47.md)

## Chinchilla scaling laws and compute-optimal pretraining

[How should an LLM split extra compute between parameters and data?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/compute-optimal-scaling.html) A training FLOP budget allows multiple model sizes and token counts. The fitted loss exponents determine which direction buys the larger improvement.

Compare feasible parameter and token pairs on a constant-compute curve. Vary the fitted exponents within their uncertainty and identify allocations whose ranking reverses.

Follow a constant-compute contour and compare the marginal loss reduction per unit of compute on either axis. If data availability caps the token count, recompute the best feasible point on the boundary.

[Training Compute-Optimal Large Language Models](<https://arxiv.org/abs/2203.15556>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/compute-optimal-scaling.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/48.md)

## Repeated data and token efficiency in LLM pretraining

[How many fresh tokens is an extra training epoch worth?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/repeated-training-data.html) Data-constrained scaling depends on the loss improvement from each repeated exposure. Counting every training token equally can overstate the information gained.

Match total training tokens across fresh and replayed data conditions in existing logs. Separate held-out domains and duplication levels. Check whether one discount fits every repeat.

Choose one evaluation distribution. Find the fresh-data run that reaches the same loss as a repeated-data run, then compare their token counts. Repeat at a different loss level to test whether the conversion factor is stable.

[Scaling Data-Constrained Language Models](<https://arxiv.org/abs/2305.16264>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/repeated-training-data.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/49.md)
