# Big Questions · AI直觉索引 · AI Intuition Index

[中文](README.md) · [Home](../README.en.md) · [Index](../INDEX.en.md) · [Prior work](../index/SOURCES.en.md) · [Protocol](../EVALUATION.md)

**Central question**　Can a system mark something worth investigating before a specific question is articulated, and can that mark improve independently verified discoveries under a fixed budget?

These six questions are research directions. The middle column records known approaches. The last column identifies the narrower test. No claim of first priority is intended.

| Question | Existing work | Proposed test |
|---|---|---|
| [T0 · What should be marked before a question exists?](T0.md#english) | Reward-free exploration, query-agnostic compression and autonomous question formation. | Does a mark help an independent investigator beyond a matched location cue? |
| [T1 · Can an action be useful before the answer is predictable?](T1.md#english) | Information value, constrained probing and input-dependent compute allocation. | Can action value increase when answer accuracy remains equivalent under matched readout budgets? |
| [T2 · When does the signal first become usable?](T2.md#english) | Cross-layer prefetch, proxy queries and redirection in later loops. | Can a cue be read and used before the action deadline, and before a matched answer probe succeeds? |
| [T3 · When does waiting destroy an opportunity?](T3.md#english) | Conditional plans, deadline-aware sensing and deferred cache decisions. | Which specific resource loss rules out a later decision with the same budget? |
| [T4 · Can the reasoning be repaired after evidence returns?](T4.md#english) | Compensation-aware selection, dense refresh, context-compatible repair and recurrent error transport. | Can the relative value of paid replay over rereading be predicted before the first read? |
| [T5 · Can a mark help a system formulate a fruitful question?](T5.md#english) | Curiosity-driven questioning, verifiable self-play, Bayesian surprise and mathematical interestingness. | Can a low-bandwidth mark improve verified discovery across investigators? |

Start with T0 and T5 for the central idea, T1 and T3 for simple mathematical limits, or T2 and T4 for model experiments. See the [20 engineering questions](EXTENSIONS.md) for the conditions that need checking before drawing a systems conclusion.
