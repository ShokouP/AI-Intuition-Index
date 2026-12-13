# LLM Papers · AI Research Ideas, Thesis Topics and Research Gaps

[LLM Papers](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers.html) · [Benchmarks & code](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/methods-and-benchmarks.html) · [2026](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2026.html) · [2025](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-2025.html) · [1974–2024](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-papers-earlier.html)

[中文首页](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/README.md) · [Research questions in Markdown](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/RESEARCH_GAPS.md) · [Interactive topic browser](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en#directions)

Explore 81 LLM research ideas for a thesis or replication study. The guides pair original papers with worked examples and controls for RAG evaluation, agent reliability, adaptive test-time compute, multimodal reasoning, inference efficiency and alignment.

[Nine English research guides](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/README.md) · [Machine-readable topic index](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-index.json) · [Subscribe via Atom](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/feed.xml)

If these notes helped you choose a topic, star the [GitHub repository](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation) or like the [Hugging Face Space](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle) to find them again later.

## Where to start

- **Exploring AI research directions.** Pick a failure you can measure in the table below. [Browse all 81 questions by area](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/).
- **Choosing an undergraduate thesis.** Start with [a paired evaluation using published counts](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mcnemar-aggregate-scores.html) or [a counterexample in constrained decoding](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/grammar-constrained-decoding.html). Both can start on a CPU.
- **Preparing a graduate proposal.** Compare [test-time compute allocation](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html) against an equal-cost shuffle. Look for the same intervention in [prior work](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en#prior-work) before proposing a new method.

## Paper reading notes and worked examples

Search 1,334 bibliography entries by title or arXiv ID. Start with one of 18 paper readings and check the example using the Python standard library.

| Paper | What can change the conclusion? |
|---|---|
| [Learning How Hard to Think](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-learning-how-hard.html) | Which input gains more from another sample? |
| [RAG query robustness](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-rag-query-robustness.html) | Can a typo damage retrieval while Recall@5 stays perfect? |
| [VersionRAG](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-versionrag.html) | When is retrieving the newest document the wrong decision? |
| [τ-bench / tau-bench](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-tau-bench.html) | Does a higher average agent success rate imply repeatable success? |
| [KIVI](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-kivi.html) | Why can the grouping axis matter more than the bit count? |
| [MathBench](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-mathbench.html) | Can an English sampling policy transfer to Chinese mathematics questions? |

[All 18 paper notes](papers/README.md) · [Recompute with Python](examples/worked_examples.py) · [Paper index JSON](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/paper-index.json)

## Nine research areas in large language models

| Area | Question to investigate | What to check |
|---|---|---|
| [RAG and long context](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/rag-evaluation-research-ideas.md) | [Does higher passage recall complete more multi-hop RAG evidence chains?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html) | Separate passage recall from complete evidence. |
| [AI agents and tool use](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-agent-evaluation-research-ideas.md) | [Did an agent harness edit fix the failure or get a luckier retry?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html) | Distinguish a real repair from an easier retry. |
| [LLM evaluation and benchmark validity](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-benchmark-reliability-research-ideas.md) | [Can aggregate accuracy identify a significant paired difference?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mcnemar-aggregate-scores.html) | Ask what a leaderboard leaves out. |
| [Reasoning and test-time compute](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/test-time-compute-research-ideas.md) | [Does first-answer confidence help allocate an LLM inference budget?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html) | Distinguish useful allocation from extra spending. |
| [Multimodal and visual reasoning](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/multimodal-reasoning-research-ideas.md) | [Do image ablations identify questions that require both views?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-image-ablation.html) | Test whether two images matter on the same items. |
| [MoE and adaptive routing](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/mixture-of-experts-research-ideas.md) | [Can a zero-output expert flip a mixture-of-experts prediction?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-zero-expert.html) | Trace which experts enter the routing denominator. |
| [Efficient inference and KV caching](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-inference-kv-cache-research-ideas.md) | [How many KV pages can two requests actually share?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/prefix-cache-page-sharing.html) | Locate where a prefix actually saves a cache page. |
| [Sampling and constrained decoding](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-decoding-research-ideas.md) | [Does a legal token mask preserve the distribution of valid strings?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/grammar-constrained-decoding.html) | Compare local token validity with global probabilities. |
| [Training, fine-tuning and alignment](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/guides/llm-training-alignment-research-ideas.md) | [When can two LoRA updates merge at the original rank?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/lora-merge-rank.html) | Check how much information survives adapter merging. |

## How to check a research gap

For example, [FRAMES](https://arxiv.org/html/2409.12941#S2) studies retrieval and reasoning on multi-document questions. If a retriever finds more supporting passages, does it complete more evidence chains? Fix the passage budget and count complete chains per question. Track answers before and after each change. This separates retrieving a missing fact from retrieving another copy of the same fact.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

[English topic guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [中文选题总览](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html) · [Search 243 research records](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en#prior-work)

## Papers, worked examples and reproduction

The collection includes [81 Chinese reading notes](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/README.md), [400 calculations and comparisons](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/book/calculations.csv), [1,334 references](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/book/bibliography.csv) and [23 verification scripts](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle/resolve/main/editions/2026-12-13/book/recheck.zip). The questions above point to research hypotheses. The worked examples show which assumptions matter.

[Read the book in Chinese](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle/resolve/main/editions/2026-12-13/book/reader.pdf) · [Six research questions](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/BIG_QUESTIONS/README.en.md) · [Prior work](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/index/SOURCES.en.md) · [Mathematical foundations](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/FOUNDATIONS.md) · [Evaluation](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/EVALUATION.md) · [Full resource index](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/INDEX.en.md)

[Independent study by Shokou on paired LLM evaluation](https://github.com/ShokouP/LLM-Evaluation-Paired-Results/blob/main/README.en.md) · [PDF, tables and code](https://github.com/ShokouP/LLM-Evaluation-Paired-Results/releases/tag/v1.0.0)

## [Six questions about the value of information](BIG_QUESTIONS/README.en.md)

| | Research question | An inadequate shortcut |
|---|---|---|
| [T0](BIG_QUESTIONS/T0.md#english) | What merits attention before a question exists? | Selecting with the question visible |
| [T1](BIG_QUESTIONS/T1.md#english) | Can the system choose a useful action before it can answer? | Predicting difficulty alone |
| [T2](BIG_QUESTIONS/T2.md#english) | When does a useful signal first appear? | Selecting a layer after looking at test scores |
| [T3](BIG_QUESTIONS/T3.md#english) | When does waiting destroy an opportunity? | Denying resources to the late policy |
| [T4](BIG_QUESTIONS/T4.md#english) | Does retrieving missed evidence also repair the reasoning? | Measuring a change in hidden states alone |
| [T5](BIG_QUESTIONS/T5.md#english) | Can a mark lead to a valuable question the system would otherwise miss? | Rewarding eloquence or the number of questions |

Each page separates prior work, an open test, and evidence that would change our minds. The [engineering index](BIG_QUESTIONS/EXTENSIONS.md) collects 20 narrower problems.

**Interdisciplinary reading · [Neurosis: Definitions and Models](index/NEUROSIS.en.md)**　Can two reviewers agree on an answer yet spot different flaws? Explore the distinction between matching words, different grounds and the value of a second perspective through psychoanalysis, linguistics, philosophy and computational modelling. Includes [61 bilingual entries](index/neurosis-sources.csv) and a proposed dialogue experiment.

## A five-minute check

Two boxes each hold an independent fair coin. Tomorrow someone will ask for the outcome in one box. Today you can inspect and store the outcome of just one. A cue predicts the box with probability 3/4, yet tells you nothing about heads or tails.

| Strategy | Accuracy |
|---|---:|
| Guess the answer using only the cue | 1/2 |
| Always inspect the same box | 3/4 |
| Inspect the box named by the cue | 7/8 |
| Wait until tomorrow if inspection remains free and possible | 1 |

A simple rule given the same cue also scores 7/8. The example isolates the value of a supplied cue. How to discover a useful cue is open.

```bash
python -I -B examples/twinkle.py
```

Python 3.10+ and the standard library suffice. See the [derivations](FOUNDATIONS.md) and [paired outcome calculator](EVALUATION.md).

## What would count as evidence?

Freeze a mark before the question is written. Replay the same investigator with the mark intact, swapped or erased. Match the budget against cheap salience rules and spending everything on direct investigation. Ask independent verifiers, blind to the condition, to check the resulting predictions, proofs or counterexamples.

Success on a withheld question supports anticipation. Open discovery needs a separate experiment where the investigator must also formulate the question. The [protocol](EVALUATION.md) keeps these two claims separate.

Prior work includes [reward-free exploration](https://arxiv.org/abs/2002.02794), [self-proposed verifiable tasks](https://arxiv.org/abs/2505.03335), [discovery via Bayesian surprise](https://arxiv.org/abs/2507.00310) and [mathematical interestingness](https://arxiv.org/abs/2511.14778). This repository contains elementary results, exact examples, a proposed protocol and a reading index. It makes no priority claim or empirical claim of machine discovery.

[Open an issue](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/issues) with a question ID, prior work, a stronger control, a replication or a counterexample. The project initiator posed the question. AI assisted with literature review, derivations, writing and code.
