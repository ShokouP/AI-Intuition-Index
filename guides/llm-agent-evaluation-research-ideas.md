# LLM agent evaluation and tool-use research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/llm-agent-evaluation-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#agents)

A retry can change the external state, the tool output and the agent’s decision at once. Freeze the state at the last common step to test one change at a time.

## Which part of an agent workflow caused a successful retry?

Begin with a no-op edit under replay. If the same policy disagrees with itself, compare that disagreement with the repair rate of an actual change. For a search task, also price the extra tool call and count answers that arrive too late.

**Data to retain**　Initial state, edit, tool responses, retry number, step cost, completion time and outcome.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## LLM agent evaluation with paired retries and tool replay

[Did an agent harness edit fix the failure or get a luckier retry?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html) A successful agent retry can reflect a different tool response. Paired replay from the last common state isolates the contribution of a harness edit.

Freeze the state before the failure and pair edited and unedited continuations. Count both repairs and regressions on new states. Repeat with a no-op edit to measure disagreement caused by replay noise.

Keep the question, state and available budget identical at the fork. A no-op edit estimates variation between two runs of the same policy. Compare this variation with the repair rate attributed to the edit on held-out states.

[ASSAY: Testing Harness Edits Where the Agent Fails](<https://arxiv.org/abs/2612.17171>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-failure-attribution.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/68.md)

## RAG abstention and optimal stopping for search agents

[When should a retrieval agent search again, answer or abstain?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-evidence-stopping.html) Evidence can reduce uncertainty without changing the answer an agent should give. Compare the expected reduction in decision loss with another retrieval step.

Replay a state with two remaining hypotheses. Compare answering now and buying one more observation under the same error costs. Vary the observation price and the remaining horizon.

Construct paired queries with the same first retrieval. In one corpus the missing fact exists beyond the cutoff, while in the other it is absent. Score further retrieval, answering and abstaining separately under one declared cost of error.

[UAEval4RAG](https://aclanthology.org/2025.acl-long.415/) · [Question construction and evaluation code](https://github.com/SalesforceAIResearch/Unanswerability_RAGE)  
For each query, distinguish refusal with missing evidence from refusal despite a sufficient passage. Count the tool calls made before each decision.

[Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe](<https://arxiv.org/abs/2611.32884>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-evidence-stopping.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/67.md)

## Recursive self-improvement in web search agents

[Does a better search agent also design better agent harnesses?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recursive-agent-improvement.html) An executor can retain previous gains after the ability to propose useful edits stalls. Compare each generation of the optimizer from a common starting state.

Give each generation the same set of fresh starting executors and equal editing budgets. Compare gains from a common start with the cumulative trajectory. Keep evaluation tasks out of the editing loop.

Give every generation the same unmodified executor and equal edit budget. Evaluate its proposed revision on fresh tasks. Plot these gains alongside those of the inherited executor to distinguish transfer from accumulation.

[Improving the Improver: Does Recursive Harness Improvement Emerge in Web Search Agents?](<https://arxiv.org/abs/2612.14010>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/recursive-agent-improvement.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/69.md)

## Parallel tool calling and LLM agent latency

[Which tool calls can an agent run in parallel to reduce latency?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-tool-critical-path.html) The critical path of a tool dependency graph sets a lower bound on completion time. Shared resources can create extra waits between independent calls.

Compare serial and parallel schedules on the same dependency graph. Add one shared resource limit. Track queue time, critical-path duration and final completion time separately.

Record request-ready, start and finish times. A call waiting for an input has a dependency delay. A ready call waiting for an available worker has a scheduling delay. Compare these delays before increasing concurrency.

[CATP-LLM: Empowering Large Language Models for Cost-Aware Tool Planning](<https://arxiv.org/html/2411.16313#S3.S1>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-tool-critical-path.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/66.md)

## AI research agent benchmarks and artifact handoffs

[Can one research agent build on another agent’s intermediate result?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-agent-handoffs.html) An end-to-end AI research benchmark depends on the quality of intermediate artifacts. A clean reference input can conceal failures inherited from an earlier stage.

Cross reference and generated artifacts with the same downstream evaluator. Compare success after a clean restart, missing dependencies and recovery time. Separate interface errors from scientific errors.

Keep the downstream task fixed and exchange only the artifact passed to it. Compare the performance loss after a handoff with the loss after a restart using the same artifact to separate compatibility and state dependence.

[Mini-Frontier-Lab: Can Agents Automate AI Research and Train Language Models from Scratch?](<https://arxiv.org/abs/2612.17333>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/research-agent-handoffs.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/70.md)

## Numerical verification for self-optimizing AI systems

[How can an agent check an inference optimization independently?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-independent-validation.html) When the evaluator shares the optimized computation, a numerical discrepancy can enter both sides of a comparison. Keep an independent reference for each operation.

Keep a frozen independent reference and replay boundary inputs before accepting a revision. Compare elementwise deviations, task outputs and throughput. Test whether reverting one change restores agreement.

Choose small inputs with known outputs and compare every intermediate result against the frozen reference. A throughput gain and an aggregate score can coexist with errors on individual cases.

[Armil: Verifiable Recursive Self-Improvement of AI Infrastructure](<https://arxiv.org/abs/2612.11567>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/agent-independent-validation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/71.md)

## Reproducibility in scientific AI agent benchmarks

[Can another researcher reproduce a result from an agent’s files?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/scientific-agent-reproducibility.html) A research agent can deliver a convincing report while omitting the intermediate data needed to reproduce it. Clean execution makes those dependencies observable.

Pin data versions, split definitions and numerical tolerances. Compare original and independent reruns on the same inputs. Record the first divergent intermediate and any undeclared dependency.

On a public numeric example, save input hashes, declared versions and the exact scoring rule. Compare the first output that differs during replay. The failure may occur before the final analysis is even reached.

[AI4Sci-Bench: End-To-End Science Tasks for AI Agents](<https://arxiv.org/abs/2612.13502>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/scientific-agent-reproducibility.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/72.md)

## Observation latency in embodied agent control

[When is it worth waiting for a sensor before an agent acts?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/settling-signal-value.html) A reliable observation can arrive too late to improve a decision. Compare a delayed sensor with a fixed timer at the same action deadline.

Replay a fixed set of settling times. Compare a timer with a delayed signal as the deadline varies. Price failed actions and waiting in the same units before locating the crossover.

Timestamp the physical event, the sensor report and the last feasible action separately. The decision can use only reports delivered before that cutoff. Evaluate earlier and later deadlines on the same event trace.

[Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World](<https://arxiv.org/abs/1703.06907>) · [Diffusion Policy: Visuomotor Policy Learning via Action Diffusion](<https://arxiv.org/abs/2303.04137>) · [Mastering Diverse Domains through World Models](<https://arxiv.org/abs/2301.04104>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/settling-signal-value.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/15.md)
