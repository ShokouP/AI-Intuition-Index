# LLM Papers, Math and Evaluation

Explore LLM inference, MoE routing, KV caching, test-time compute and paired evaluation through 81 Chinese reading notes, 400 worked examples and comparisons, 1,334 references and 23 verification scripts. The interactive research index is bilingual.

[LLM research ideas and open problems](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Full Markdown guide](RESEARCH_GAPS.md)

Looking for a research gap? Try separating [RAG recall from complete evidence](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html), [agent repairs from lucky retries](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html) or [test-time compute gains from budget effects](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html). Each question comes with prior work, a measurable comparison and a link to its derivation. Novelty still needs a literature check.

[中文](README.md) · Twinkle · AI Intuition Index · Mathematical Foundations of Machine Intuition

[Mathematical Mechanisms and Adaptive Computation in Large Language Models](editions/2026-12-13/README.md) · [Read the PDF](editions/2026-12-13/book/reader.pdf) · [Reading notes](editions/2026-12-13/notes/README.md) · [Verification scripts](editions/2026-12-13/book/recheck.zip)

[Research note by Shokou · What Can Aggregate LLM Scores Tell Us About Paired Tests?](https://github.com/ShokouP/LLM-Evaluation-Paired-Results/blob/main/README.en.md) · [PDF and code](https://github.com/ShokouP/LLM-Evaluation-Paired-Results/releases/tag/v1.0.0)

[Big Questions](BIG_QUESTIONS/README.en.md) · [Prior work](index/SOURCES.en.md) · [Proofs](FOUNDATIONS.md) · [Reproduce](EVALUATION.md) · [Index](INDEX.en.md) · [Interactive example](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle)

> **Twinkle** · Can a model anticipate which information and computations will determine success or failure before it solves a problem?

[Search prior work](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work) · [Findings and open tests](index/OVERLAP.en.md) · [Download bilingual CSV](index/overlap.csv)

If you remove a document the model has read, will it search for something different next? Will its final answer change? Start with [the document removal experiment in FC-07](https://shokou1-llm-papers-twinkle.static.hf.space/?q=FC-07&lang=en#prior-work) or browse [17 studies on forecasting the value of evidence and computation](https://shokou1-llm-papers-twinkle.static.hf.space/?group=FC&lang=en#prior-work).

[Share this index](SHARE.md#english) · [English graphic](site/twinkle-card-en.png) · [中文图解](site/twinkle-card-zh.png)

Can a machine sense the value of a thought before it knows what that thought means?

Imagine sending a colleague a single sentence from a page you both just read. Every word was already there. What you added was a **choice**. Something about this sentence deserves a second look.

Could a machine send such a signal to its future self? Twinkle studies a narrow behavior. Before a particular question or answer is available, a system marks a location that can steer later computation. We judge the mark by what changes when we remove or swap it under a common budget.

## [Six questions](BIG_QUESTIONS/README.en.md)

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
