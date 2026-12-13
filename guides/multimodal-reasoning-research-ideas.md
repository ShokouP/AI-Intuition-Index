# Multimodal reasoning and VLM evaluation research ideas

[All AI research ideas](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/) · [Area overview](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multimodal-reasoning-research-ideas.html) · [中文目录](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/zh.html#multimodal)

A visual intervention can change both the evidence and the input format. A matched control separates loss of information from sensitivity to an unfamiliar image or layout.

## What evidence did a vision-language model actually need?

Select examples that require two views. Remove each view in turn, then replace an irrelevant view in the same slot. Keep the complete item-level table so a shared failure can be checked against the control intervention.

**Data to retain**　Example ID, view order, mask or replacement, visible evidence, token count and answer under each condition.

Treat each gap as a hypothesis. Before claiming novelty, check whether follow-up studies already use the same data, controls and outcomes.

## Multi-image VQA evaluation with paired image ablations

[Do image ablations identify questions that require both views?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-image-ablation.html) Equal accuracy drops after masking two images can hide disjoint failures. Item-level overlap helps distinguish shared dependence from separate visual tasks.

Match predictions by item across the full input and both single-image masks. Hold slots fixed and record repairs too. Compare overlapping failures with matched irrelevant-image controls before inferring joint dependence.

Start with questions answered correctly using both views. Record the joint mask-failure table and compare it with an irrelevant-image control. A shared failure after both interventions can also result from an unexpected input format.

[MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search](<https://arxiv.org/abs/2612.17347>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multi-image-ablation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/76.md)

## Adaptive visual reasoning and multi-image selection

[Which image should a vision-language model inspect next?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vlm-active-view-selection.html) The best next view distinguishes the remaining candidate answers. A highly uncertain image can simply repeat evidence the model has already used.

Replay each prefix with stopping, a random next view and a selected view at equal visual cost. Count corrected and damaged answers by prefix. Check whether the policy sees future views during selection.

Hold the previous views fixed and compare one additional image with one extra reasoning step on the existing views. Account for the cost of encoding the new image when matching the budgets.

[JeVLM: System 1.5 Made Easy for VLMs](<https://arxiv.org/abs/2612.04177>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vlm-active-view-selection.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/77.md)

## Vision token pruning for document question answering

[Can a vision-language model keep every digit but lose the price?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/document-token-pruning.html) Document VQA can fail when visual token pruning removes a small punctuation mark. Exact numeric fields reveal errors that digit recall misses.

Match visual token counts across query-aware and fixed pruning. Ask for the name and the price on the same document. Compare punctuation retention and exact numeric accuracy.

Pair a numeric question and a text question about the same image. Keep the visual budget fixed and record whether the region containing the decimal point survived. This separates a lost visual cue from a formatting error in the answer.

[GridPrune: From "Where to Look" to "What to Select" in Visual Token Pruning for MLLMs](<https://arxiv.org/abs/2511.10081>) · [Beyond Accuracy: Evaluating Evidence Preservation under Visual Token Pruning in MLLMs](<https://arxiv.org/abs/2612.01178>) · [BLIP-2: Bootstrapping Language-Image Pre-training with Frozen Image Encoders and Large Language Models](<https://arxiv.org/abs/2301.12597>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/document-token-pruning.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/14.md)

## Cross-modal feature alignment and VLM reconstruction error

[Can a vision-language model reconstruct both modalities without aligning them?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multimodal-feature-alignment.html) A reconstruction loss can leave relative orientation unresolved. A compensated rotation preserves the reconstruction while changing cross-modal similarities.

Rotate only one representation and compensate its decoder. Compare reconstruction error, cross-modal retrieval and paired alignment before and after. A shared coordinate constraint narrows the ambiguity.

Test an orthogonal transformation that changes just one modality while its decoder applies the inverse. If the architecture ties both decoders or requires nonnegative sparse codes, first check whether the transformation remains admissible.

[Same Concept, Different Directions: Cross-Modal Feature Heterogeneity in Sparse Autoencoders](<https://arxiv.org/abs/2606.29888>) · [Natural Emergence of Cross-Modal Features in VLM Residual Streams](<https://arxiv.org/abs/2612.17128>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/multimodal-feature-alignment.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/75.md)

## CLIP retrieval and asymmetric image-text Recall@K

[Why do CLIP image-to-text and text-to-image retrieval scores differ?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/image-text-retrieval-asymmetry.html) A shared similarity matrix can have different row and column winners. Bidirectional retrieval also depends on how many captions count as positives.

Compute both directional recalls and reciprocal nearest-neighbor counts. Repeat with all valid captions marked. Compare the remaining asymmetry after removing false negatives.

Use the same score matrix for both directions and mark every valid match. Count mutually top-ranked pairs separately. A one-caption evaluation can misclassify a valid alternative caption as a retrieval error.

[Learning Transferable Visual Models From Natural Language Supervision](<https://arxiv.org/abs/2103.00020>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/image-text-retrieval-asymmetry.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/74.md)

## Visual token counts and ViT attention memory

[How much does doubling image resolution cost a vision Transformer?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vision-token-resolution.html) With fixed patch size, doubling both image dimensions quadruples the patch count. Dense attention pairs then grow roughly sixteenfold.

Log patch counts before and after merging. Compare fixed-patch and fixed-token settings on small-detail questions. Include text tokens separately when counting the full attention matrix.

Separate the number of attention scores from the memory actually materialized by the implementation. A tiled kernel can compute the same interactions without allocating the full score matrix.

[An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale](<https://arxiv.org/abs/2010.11929>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/vision-token-resolution.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/73.md)

## Video reasoning benchmarks and temporal consistency

[Can a video evaluator detect impossible motion between keyframes?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/video-reasoning-evaluator.html) A first-frame and last-frame metric is blind to paths that share endpoints. A constraint on intermediate motion can separate otherwise identical scores.

Construct pairs with identical endpoints and different middle trajectories. Sweep frame sampling times and compare trajectory constraints with endpoint scores. Include a pair that differs only between sampled times.

Keep the first and last frames identical while varying one intermediate position. Place the change once at a sampled time and once between samples to identify what the evaluation schedule can observe.

[Solve Vision with Code: Coding Agents Are Stronger Visual Reasoners Than Video Models](<https://arxiv.org/abs/2611.34813>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/video-reasoning-evaluator.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/78.md)

## Real-to-simulation transfer and held-out scene evaluation

[Can a generated simulator generalize beyond a recorded trajectory?](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/simulation-transfer-evaluation.html) Replaying a trajectory can fit a demonstration without recovering its dynamics. A held-out initial state tests whether the resulting behavior adapts.

Freeze the submitted artifact, perturb one scene parameter and rerun the original evaluator. Compare absolute and scene-relative trajectories. Verify that each changed scene still admits a solution.

Freeze the simulator before varying the initial scene. Compare it with a fixed replay and a reference trajectory under the same change. Measure deviation at intermediate times as well as at the endpoint.

[Real2SimLab: A Unified Platform for Real-to-Simulation Transfer](<https://arxiv.org/abs/2611.34849>) · [Example and comparison](https://shokoup.github.io/LLM-Papers-Math-and-Evaluation/simulation-transfer-evaluation.html#comparison) · [中文推演](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/blob/main/editions/2026-12-13/notes/79.md)
