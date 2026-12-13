# LLM Papers, Math and Evaluation · Twinkle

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
