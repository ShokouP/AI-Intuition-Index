# LLM research ideas and replication guides

Start with the claim you want to test. Each guide links candidate thesis questions to papers, a controlled comparison and the observations needed to interpret the result.

[All 81 topics](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [中文选题总览](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html) · [Topic data](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-index.json) · [Atom feed](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/feed.xml)

## [RAG evaluation and long-context research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/rag-evaluation-research-ideas.md)

Can a better search result still leave the question unanswerable? For each query, establish whether the source collection contains a sufficient answer, whether retrieval returned that evidence and whether the reader used it. The three checks separate corpus gaps from ranking and generation errors.

[6 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rag-evaluation-research-ideas.html)

## [LLM agent evaluation and tool-use research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-agent-evaluation-research-ideas.md)

Which part of an agent workflow caused a successful retry? A retry can change the external state, the tool output and the agent’s decision at once. Freeze the state at the last common step to test one change at a time.

[8 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-agent-evaluation-research-ideas.html)

## [LLM benchmark reliability and evaluation research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-benchmark-reliability-research-ideas.md)

What could reverse a leaderboard comparison? A leaderboard aggregates differences across examples. The same lead can change significance when disagreement counts change and can reverse sign when the population changes.

[7 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-benchmark-reliability-research-ideas.html)

## [Adaptive test-time compute and LLM reasoning research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/test-time-compute-research-ideas.md)

Which inputs benefit from another reasoning step? A hard question may stay wrong after extra computation. Estimate the incremental value of more reasoning from the repairs and regressions it causes on the same inputs.

[9 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-research-ideas.html)

## [Multimodal reasoning and VLM evaluation research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/multimodal-reasoning-research-ideas.md)

What evidence did a vision-language model actually need? A visual intervention can change both the evidence and the input format. A matched control separates loss of information from sensitivity to an unfamiliar image or layout.

[8 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multimodal-reasoning-research-ideas.html)

## [Mixture-of-experts routing and model sparsity research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/mixture-of-experts-research-ideas.md)

Which change in an MoE routing decision affected the prediction? Changing top-k can replace an expert, move the normalization denominator and consume scarce capacity. One downstream score combines all three changes.

[5 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mixture-of-experts-research-ideas.html)

## [Efficient LLM inference and KV cache research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-inference-kv-cache-research-ideas.md)

When do memory savings translate into faster inference? A smaller KV cache frees capacity. Latency also depends on page lookup, reconstruction, verification and the order in which those operations complete.

[15 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-inference-kv-cache-research-ideas.html)

## [LLM decoding, calibration and sampling research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-decoding-research-ideas.md)

Does a decoder preserve the probability law it promises? A decoder can return legal strings, keep the greedy answer and still change the distribution sampled by users. Each property has its own comparison.

[5 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-decoding-research-ideas.html)

## [LLM fine-tuning, optimization and alignment research ideas](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-training-alignment-research-ideas.md)

Which examples actually determine a parameter update? Loss reductions, reward normalization and adapter composition can change a training objective even when the data and nominal hyperparameters stay fixed.

[18 questions and study designs](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-training-alignment-research-ideas.html)
