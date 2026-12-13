# Efficient LLM inference and KV cache research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-inference-kv-cache-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#systems)

A smaller KV cache frees capacity. Latency also depends on page lookup, reconstruction, verification and the order in which those operations complete.

## When do memory savings translate into faster inference?

Start with a shared prompt and vary its length across one page boundary. Keep the requests identical across policies. Split prefill from decode and track peak bytes separately from bytes transferred so a memory saving cannot be mistaken for a throughput estimate.

**Data to retain**　Request length, batch size, cache pages, bytes transferred, first-token latency and accepted tokens per verification.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## KV cache sharing in looped Transformers

[What does keeping only the final loop’s KV cache save?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-kv-reuse.html) Recurrent depth shares weights across loops. Dropping intermediate key-value states saves persistent memory but can add reconstruction work at decode time.

Draw a dependency trace for prefill and the first two decode steps. Count resident entries, repeated projections and reads. Mark any use of a different loop’s keys as an approximation.

For each loop, record bytes retained after prefill, maximum temporary bytes and the number of key-value projections repeated during decoding. Different prompt and output lengths can reverse a comparison based on one of those columns.

[Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](<https://arxiv.org/abs/2605.07721>) · [Mixture-of-Loops Transformer](<https://arxiv.org/abs/2611.34923>) · [LoopExit: Prefill Early Exit with Cache Sharing for Looped Transformers](<https://arxiv.org/abs/2612.17080>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/looped-kv-reuse.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/22.md)

## Speculative decoding for looped Transformers

[When should a looped model draft one more block before verification?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-draft-length.html) In multi-block speculative decoding a later draft matters only if earlier tokens survive. Conditional acceptance and verification cost determine its value.

Group draft traces by current accepted length and shallow verdict. Compare stopping and extension at the same depth. Include the cost of discarded blocks when estimating useful tokens per unit time.

For each block position count how many attempts reach it and how many tokens it contributes on those attempts. Multiply those two rates before comparing with the added verification time, including work spent on discarded blocks.

[LoopMax: Aggressive Speculative Decoding for Looped Transformers](<https://arxiv.org/abs/2612.11533>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-draft-length.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/23.md)

## Speculative decoding rejection and residual sampling

[Why resample from the positive residual after a draft rejection?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-sampling-residual.html) The accepted part of a draft already covers some target probability. The residual distribution supplies the missing mass required for exact speculative sampling.

Enumerate a two-token proposal and target. Compare the exact final marginals under positive-residual and full-target fallback. Keep the acceptance rule identical and handle a zero rejection probability separately.

Use a two-token vocabulary and a nonzero rejection probability. Add the accepted mass and the rejection-weighted fallback mass for each token. Compare this sum with the target before testing longer drafts.

[Accelerating Large Language Model Decoding with Speculative Sampling](<https://arxiv.org/abs/2302.01318>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/speculative-sampling-residual.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/40.md)

## Tree attention masks for speculative decoding

[Can parallel draft verification leak information between branches?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tree-speculative-mask.html) An ancestor mask keeps each candidate on its serial decoding path. A flattened causal mask may expose a sibling that the candidate should never see.

Compare path-by-path scores with a tree mask and a flattened mask. Perturb one sibling only. An unaffected branch should keep its positions, allowed ancestors and resulting scores.

Change one sibling token while holding the query branch and its position IDs fixed. A change in that branch’s score reveals an unintended dependency. Repeat with the serial prefix as the reference.

[SpecInfer: Accelerating Generative Large Language Model Serving with Tree-based Speculative Inference and Verification](<https://arxiv.org/html/2305.09781#S4.S2>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tree-speculative-mask.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/41.md)

## KV cache reservation under uncertain output length

[Which output-length quantile should an LLM server reserve?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-cache-reserve-quantile.html) The relative costs of evicting a request and reserving an idle KV page select the optimal demand quantile under linear costs.

Replay request lengths under multiple overflow prices. Compare the empirical cost of mean and quantile reservations. Recheck the optimum when eviction costs jump by a page.

Estimate demand in allocatable pages and preserve the last partial page. Plot wasted capacity and overflow events separately. A jump in the cost of overflow at a batch boundary can invalidate a rule derived from constant marginal costs.

[LAPS: A Length-Aware-Prefill LLM Serving System](<https://arxiv.org/abs/2601.11589>) · [Deadline-Aware Adaptive Prefill Chunking for Efficient Large Language Model Serving](<https://arxiv.org/abs/2609.07883>) · [Tokens in the Bank: Cumulative Deadlines and Slack Reserves for Chunked-Prefill LLM Serving](<https://arxiv.org/abs/2612.10091>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-cache-reserve-quantile.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/17.md)

## PagedAttention prefix caching and shared KV pages

[How many KV pages can two requests actually share?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/prefix-cache-page-sharing.html) A long matching prompt can still end halfway through a cache block. Page size and the copy-on-write policy determine reusable capacity.

Sweep the fork point across a page boundary. Count physical pages before and after each append. Compare full-page sharing with explicit copy-on-write for partial pages.

Sweep the shared prefix one token at a time across a block boundary. Count physical allocations before and after divergence. A token-level hit rate cannot reveal the extra page allocated to a private tail.

[Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>) · [Fixed Memory, Long Context: Semantic Gravity Fields for Unmodified Language Models](<https://arxiv.org/abs/2612.17084>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/prefix-cache-page-sharing.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/35.md)

## Sparse attention and KV cache page lookup latency

[When does a key-value page index slow down sparse attention?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-page-directory.html) A KV cache lookup can save memory traffic while delaying the first data request. Compare the cost of page selection with the transfer time it can hide.

Replay identical requests with eager fetch and directory-first fetch. Sweep lookup latency and concurrency, logging bytes and completion times separately. Find the first regime where the faster policy changes.

Draw a timeline from index lookup to the last page read. Mark which requests could start before selection completed. Only the time removed from a path that controls completion can reduce end-to-end latency.

[Efficient Memory Management for Large Language Model Serving with PagedAttention](<https://arxiv.org/abs/2309.06180>) · [DeepSeek-V3.2: Pushing the Frontier of Open Large Language Models](<https://arxiv.org/abs/2512.02556>) · [Verify Before You Fetch: Reliable KV Cache Compression for LLM Inference](<https://arxiv.org/abs/2611.11319>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-page-directory.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/04.md)

## Tensor buffer reuse in asynchronous inference

[When is it safe to overwrite a shared inference buffer?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tensor-buffer-lifetime.html) A tensor stays live until its last reader finishes. Asynchronous execution can make the order of completed reads differ from the submitted graph.

Construct a dependency trace with one delayed reader. Compare a reuse rule based on launch order with a completion barrier. Count stale reads and the extra wait at each reuse.

Add a second consumer on another stream and vary only its completion time. Mark the first write that overlaps an unfinished read. A valid lifetime analysis must account for that branch even if it rarely determines latency.

[Futureproof Static Memory Planning](<https://arxiv.org/abs/2504.04874>) · [LATTICE: Constraint-Directed Scheduling, Memory Planning, and Pipeline Refinement for NPUs](<https://arxiv.org/abs/2607.17422>) · [MCUNet: Tiny Deep Learning on IoT Devices](<https://arxiv.org/abs/2007.10319>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/tensor-buffer-lifetime.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/16.md)

## RoPE translation invariance and sliding-window attention

[Does shifting every position change rotary attention scores?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-shift-invariance.html) Rotary embeddings preserve relative phase under a common shift. A sliding window can change the attended keys even when the surviving pairwise scores agree.

First translate positions with a frozen candidate set. Then move a window boundary across one high-scoring key. Compare logits for shared keys, normalization and final readout separately.

Shift query and key positions while keeping absolute mask membership fixed. Compare logits for each surviving pair before comparing normalized attention. A changed denominator can explain an output difference with identical logits.

[RoFormer: Enhanced Transformer with Rotary Position Embedding](<https://arxiv.org/abs/2104.09864>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-shift-invariance.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/28.md)

## RoPE position interpolation and YaRN context extension

[What happens to short-range position resolution after context extension?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-context-interpolation.html) RoPE scaling can reduce long-distance phase extrapolation while making adjacent positions harder to separate in some frequency bands.

For each band measure phase separation at short offsets and phase drift at long offsets. Compare uniform and selective scaling at the same target length. Keep the content vectors fixed.

Measure phase separation for nearby tokens and phase range for distant pairs in the same band. Compare uniform position interpolation with a frequency-dependent schedule at matched target context length.

[YaRN: Efficient Context Window Extension of Large Language Models](<https://arxiv.org/html/2309.00071#S3.SS2>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rope-context-interpolation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/29.md)

## Grouped-query attention and KV cache memory

[Does GQA reduce peak inference memory in proportion to KV heads?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gqa-kv-cache.html) Grouped-query attention reduces cached keys and values per token. Other live tensors and page rounding can dilute the saving in peak memory.

Hold query count, width, precision and sequence length fixed. Compare calculated KV bytes with allocated pages and peak total bytes. Check whether an implementation expands grouped keys before use.

At a fixed batch size, separate the slope of cache bytes against token count from the memory that remains at zero cached tokens. Repeat across a page boundary to expose allocator rounding.

[GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](<https://arxiv.org/html/2305.13245#S2.SS2>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/gqa-kv-cache.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/30.md)

## Multi-head latent attention and RoPE projection absorption

[When can an MLA decoder absorb a key projection into the query?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/latent-attention-rope.html) A shared linear key expansion can move across a dot product. A position-dependent rotation between the factors can obstruct the same transformation.

Compare expanded and absorbed scores on two positions. Insert rotation before and after projection and measure the discrepancy. Separate the positional subspace when the operations fail to commute.

Write the score for two key positions using one query. Check whether a single transformed query gives both scores for arbitrary latent vectors. Keep the decoupled positional component separate in the comparison.

[DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](<https://arxiv.org/html/2405.04434#S2.SS1.SSS2>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/latent-attention-rope.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/31.md)

## Sliding-window attention and receptive field depth

[How many local attention layers connect distant tokens?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sliding-window-reach.html) The attention mask bounds how far a signal can travel per layer. Global tokens or dilation change the shortest path through the network.

Trace connectivity across layers before measuring actual weights. Add one global edge while holding local width fixed. Compare the first reachable layer with the first detectable effect of an edit.

Build a reachability table from the actual mask, including self and padding conventions. Once a path exists, measure sensitivity separately. A path with negligible weight can carry almost no useful information.

[Longformer: The Long-Document Transformer](<https://arxiv.org/html/2004.05150#S3.SS1>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/sliding-window-reach.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/32.md)

## FlashAttention and online softmax rounding error

[Why can exact tiled attention depend on reduction order?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/online-softmax-precision.html) Online softmax rescales earlier contributions when a new maximum arrives. Finite precision can erase those contributions in one tile order first.

Compare a high-precision reference with two tile orders on the same logits. Vary accumulator precision separately from input precision. Record the first lost contribution and final output error.

Choose logits with one late maximum and compare both tile orders against a high-precision reference. Track the running maximum, normalizer and weighted numerator to locate the first discrepancy.

[FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](<https://arxiv.org/abs/2205.14135>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/online-softmax-precision.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/33.md)

## KV cache quantization and outlier grouping in KIVI

[Should a KV cache quantize per token or per channel?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-quantization-outliers.html) An outlier expands the scale for its entire quantization group. The axis of grouping determines which neighboring key or value entries lose resolution.

Place one outlier in a fixed matrix, then transpose its pattern. Compare per-token and per-channel scales at equal bit and metadata budgets. Report untouched entries as well as the maximum error.

Move one outlier across a small matrix while holding its magnitude and the bit width fixed. Compare errors on the other entries and inspect their contribution to the resulting attention scores.

[KIVI: A Tuning-Free Asymmetric 2bit Quantization for KV Cache](<https://arxiv.org/html/2402.02750#S3.SS2>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/kv-quantization-outliers.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/34.md)
