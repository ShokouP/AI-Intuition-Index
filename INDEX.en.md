# AI Research Ideas, Thesis Topics and Research Gaps · Twinkle

[English topic guide](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [中文选题总览](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html) · [Search 243 research records](https://shokou1-llm-papers-twinkle.static.hf.space/?lang=en#prior-work)

## Nine research areas in large language models

| Area | Question to investigate | What to check |
|---|---|---|
| [RAG and long context](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#retrieval) | [Does higher RAG recall mean more questions have complete evidence?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html) | Separate passage recall from complete evidence. |
| [AI agents and tool use](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#agents) | [Did an agent patch fix a failure or just get an easier retry?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html) | Distinguish a real repair from an easier retry. |
| [LLM evaluation and benchmark validity](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#evaluation) | [Can published LLM scores determine a paired significance test?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/mcnemar-aggregate-scores.html) | Ask what a leaderboard leaves out. |
| [Reasoning and test-time compute](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#reasoning) | [Does adaptive test-time compute beat the best fixed budget?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/test-time-compute-allocation.html) | Distinguish useful allocation from extra spending. |
| [Multimodal and visual reasoning](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#multimodal) | [Can image ablations show that a model used both images?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-image-ablation.html) | Test whether two images matter on the same items. |
| [MoE and adaptive routing](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#routing) | [Can a zero-output MoE expert change a prediction?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/moe-zero-expert.html) | Trace which experts enter the routing denominator. |
| [Efficient inference and KV caching](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#systems) | [How much of a common prompt really shares KV pages?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/prefix-cache-page-sharing.html) | Locate where a prefix actually saves a cache page. |
| [Sampling and constrained decoding](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#decoding) | [Does a valid next token imply the right constrained distribution?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/grammar-constrained-decoding.html) | Compare local token validity with global probabilities. |
| [Training, fine-tuning and alignment](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/#training) | [Can two LoRA adapters fit into one adapter of the same rank?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/lora-merge-rank.html) | Check how much information survives adapter merging. |

## Research library

[中文](INDEX.md) · [Home](README.en.md) · [Interactive example](https://huggingface.co/spaces/Shokou1/LLM-Papers-Twinkle)

| Resource | How to use it |
|---|---|
| [Bilingual search](https://shokou1-llm-papers-twinkle.static.hf.space/#prior-work) · [Full catalogue](index/OVERLAP.en.md) · [CSV](index/overlap.csv) | Compare direct precedents, partial overlap and background, with evidence labels and what remains open. |
| [Big Questions](BIG_QUESTIONS/README.en.md) | Six research directions. Each links to an individual brief with an objection or failure condition. |
| [Engineering checklist](BIG_QUESTIONS/EXTENSIONS.md) | 20 operational subproblems covering action semantics, learning, transfer, service budgets and interactions. |
| [Prior work](index/SOURCES.en.md) · [Bilingual CSV](index/sources.csv) | 63 linked sources. 30 checked at a specific passage and 33 screened at abstract level. |
| [Neurosis: Definitions and Models](index/NEUROSIS.en.md) · [Bilingual CSV](index/neurosis-sources.csv) | 61 entries in a separate collection on speech, mental structures, mathematical models and testable hypotheses. |
| [Search log](index/SEARCH_LOG.md) | 44 queries for repeating or updating this targeted search. |
| [Repair case study](index/REVIEW_CN.md) | What late evidence can repair and why future margins cannot be used as an early predictor. |
| [Background catalogue](index/ARCHIVE_INDEX.md) | Historical titles only. These files are outside the runnable release. |
| [Foundations](FOUNDATIONS.md) · [Python](examples/twinkle.py) · [Tests](tests/test_twinkle.py) | Elementary results and exact finite checks. |
| [Replication protocol](EVALUATION.md) · [Decisions](examples/decisions.csv) · [Outcomes](examples/outcomes.csv) | Synthetic paired example and proposed studies for future experiments. |

## Questions and sources

| Question | Reading IDs | First challenge |
|---|---|---|
| [T0 · Marking](BIG_QUESTIONS/T0.md#english) | N1–3, N14–17, C3–4 | Replace the mark with a similar location in the same document. |
| [T1 · Action](BIG_QUESTIONS/T1.md#english) | I1–4, D2, N12–13 | Give a simple rule the same cue. |
| [T2 · Timing](BIG_QUESTIONS/T2.md#english) | TR1–5, TR8, C7 | Charge for decoding and moving the information. |
| [T3 · Urgency](BIG_QUESTIONS/T3.md#english) | D1, D4, TR10–11, R8–10 | Defer until the last feasible moment. |
| [T4 · Repair](BIG_QUESTIONS/T4.md#english) | R1–7, R11–15, D5–6 | Give both arms access to the correction, then charge for replay. |
| [T5 · Discovery](BIG_QUESTIONS/T5.md#english) | N3–11, N17 | Erase the mark and return the saved resources to exploration. |

Read the [source list](index/SOURCES.en.md) by ID. Only the finite examples and paired calculator are executable results in this release. The open discovery protocol is a proposal.
