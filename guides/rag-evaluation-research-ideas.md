# RAG evaluation and long-context research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/rag-evaluation-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#retrieval)

For each query, establish whether the source collection contains a sufficient answer, whether retrieval returned that evidence and whether the reader used it. The three checks separate corpus gaps from ranking and generation errors.

## Can a better search result still leave the question unanswerable?

Split versioned questions by the date they ask about. A passage about an older rule can look relevant while giving the wrong answer for the requested date. Try the same question with two dates, then hold the retrieved passages fixed to isolate the reader’s use of time.

**Data to retain**　Corpus snapshot, valid date, required facts, retrieved passage IDs, final answer and abstention.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## Multi-hop RAG evaluation and evidence chain recall

[Does higher passage recall complete more multi-hop RAG evidence chains?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html) A retrieval gain can be spread across incomplete answers. To evaluate multi-hop RAG, count queries with a complete supporting set under the same top-k budget.

At a fixed passage budget, pair retrieved facts by question and enumerate acceptable evidence chains. Compare chain completion with answer correctness. Inspect correct answers that lack a complete annotated chain for alternative evidence.

Label each required fact and any alternative sufficient sets. Log whether the corpus contains an answer before scoring retrieval. A query can lack a source altogether, lose an available passage at retrieval or fail in the reader despite complete evidence.

[UAEval4RAG](https://aclanthology.org/2025.acl-long.415/) · [Question construction and evaluation code](https://github.com/SalesforceAIResearch/Unanswerability_RAGE)  
Separate corpus-level unanswerability from an answerable query whose supporting chain is absent from the top results. A larger retrieval budget can only fix the latter.

[Fact, Fetch, and Reason: A Unified Evaluation of Retrieval-Augmented Generation](<https://arxiv.org/html/2409.12941#S2>) · [NeocorRAG: Less Irrelevant Information, More Explicit Evidence, and More Effective Recall via Evidence Chains](<https://arxiv.org/abs/2604.27852>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-hop-rag-evidence.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/65.md)

## RULER long-context retrieval and multi-hop accuracy

[Can single-fact recall predict whether an LLM retrieves both facts?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/joint-evidence-recall.html) Long-context retrieval scores for individual facts leave their joint hit rate unknown. A multi-hop answer may require both facts on the same query.

Keep marginal hits fixed and permute which queries fail together. Compare any-hit, all-hit and answer accuracy. For alternative valid chains, label success against each sufficient set.

Keep the prompt and document length fixed while varying the locations of two facts. Pair the two hit indicators by query and compare the observed intersection with the product of marginal recalls.

[RULER: What's the Real Context Size of Your Long-Context Language Models?](<https://arxiv.org/abs/2404.06654>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/joint-evidence-recall.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/36.md)

## Hybrid retrieval and reciprocal rank fusion in RAG

[Does reciprocal rank fusion reward duplicate evidence?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/hybrid-search-rank-fusion.html) A dense retriever and BM25 can repeatedly return the same evidence. Rank fusion may lift a repeated fact above a second fact a question needs.

Fix the passage budget. Compare sparse, dense and fused lists, then duplicate one ranking as a control. Record distinct supporting facts, full chains and source diversity alongside rank metrics.

For versioned documents, assign a fact ID and a version ID to each passage. Compare fusion before and after deduplication at a fixed cutoff. Keep two editions distinct whenever the question asks what changed between them.

[VersionRAG](https://arxiv.org/abs/2510.08109) · [Versioned retrieval code and data links](https://github.com/jofulab/versionrag)  
Use version-sensitive questions to check whether rank fusion promotes an obsolete passage. Compare the version selected with the one valid at the query date.

[Reciprocal Rank Fusion Outperforms Condorcet and Individual Rank Learning Methods](<https://cormack.uwaterloo.ca/cormack/cormacksigir09-rrf.pdf>) · [The Probabilistic Relevance Framework: BM25 and Beyond](<https://doi.org/10.1561/1500000019>) · [Dense Passage Retrieval for Open-Domain Question Answering](<https://aclanthology.org/2020.emnlp-main.550.pdf#page=5>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/hybrid-search-rank-fusion.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/64.md)

## Agent memory retrieval under a fixed step budget

[When should an LLM agent spend its last steps on memory lookup?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-memory-query-cost.html) A memory query is useful only if the agent can still act on the result. Count the retrieval step against the same finite horizon as execution.

Replay equal-horizon episodes with and without a memory query. Vary the steps remaining at the fork. Count unfinished plans and successful repairs separately.

At the same state, log which actions remain feasible before and after the lookup. A correct memory hit followed by a timeout reveals an execution constraint that a standalone retrieval score cannot capture.

[Adaptive-RAG](https://arxiv.org/abs/2403.14403)  
Label the examples whose answers change after retrieval. Among the hardest examples, how many can the extra call still help?

[ViReSkill: Vision-Grounded Replanning with Skill Memory for LLM-Based Planning in Lifelong Robot Learning](<https://arxiv.org/abs/2509.24219>) · [Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](<https://arxiv.org/abs/2503.09516>) · [ReAct: Synergizing Reasoning and Acting in Language Models](<https://arxiv.org/abs/2210.03629>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-memory-query-cost.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/12.md)

## Memory decay and long-context retrieval accuracy

[When does a fading memory change a long-context answer?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/memory-decay-decision-margin.html) The half-life of a memory trace and the time until its answer changes measure different events. The competing answer sets the decision margin.

Hold the write sequence fixed and vary the readout margin. Plot the first decision flip against the state half-life. Report cases with no flip before the horizon.

Compare traces with the same decay factor and different initial distractor strengths. A trace that never crosses the competing score during the observation window contributes a lower bound on the time to failure.

[Using Fast Weights to Attend to the Recent Past](<https://arxiv.org/abs/1610.06258>) · [GRPO-λ: Credit Assignment improves LLM Reasoning](<https://arxiv.org/abs/2510.00194>) · [Selective Successor Eligibility Traces for RLVR](<https://arxiv.org/abs/2605.05965>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/memory-decay-decision-margin.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/06.md)

## Prefix edits and recurrent state cache invalidation

[Which cached Gated DeltaNet states survive a prompt edit?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-state-invalidation.html) A prompt edit changes the state entering an unchanged suffix. Exact reuse depends on where the recurrent update erases that difference.

Trace an edit through the state updates. Compare suffix reuse with full recomputation under hard resets and soft decay. Report the first mismatching read and its distance from the edit.

Follow two states through the same suffix and check their difference immediately after a candidate reset. Matching the current output alone is insufficient when a later readout can observe a component that the current one ignores.

[Gated Delta Networks: Improving Mamba2 with Delta Rule](<https://arxiv.org/abs/2412.06464>) · [Erase-then-Delta Attention: Decoupling Erase and Write Addresses in Delta-Rule Linear Attention](<https://arxiv.org/abs/2606.26560>) · [TreeWY: Speculative Verification for Gated DeltaNet Hybrids](<https://arxiv.org/abs/2608.20961>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recurrent-state-invalidation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/05.md)
