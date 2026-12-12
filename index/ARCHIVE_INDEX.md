# 历史题名索引 · Background catalogue

[回到大问题 · Main questions](../BIG_QUESTIONS/README.md) · [20 项子问题 · Engineering questions](../BIG_QUESTIONS/EXTENSIONS.md) · [文献索引 · Sources](SOURCES.md)

本页是历史研究的**题名目录**，用于辨认前期研究脉络。原表的 81 组专题及 1 份附录共对应 163 个文件名。末尾另列后续的 3 个文件名。保留历史编号和原稿分类，便于按题名查找。KEEP 表示当时的主稿采用过，ARCHIVE 表示当时已移出。两者均不代表 Twinkle 已验证这些结论。

The first 81 topics and one appendix account for 163 filenames, followed by three later filenames. KEEP marks material used in an earlier draft and ARCHIVE marks material set aside at that time. Both labels describe editorial history. The entries carry no verification claim from Twinkle. This catalogue lists titles and file identifiers only. The underlying working notes, code and run logs are outside this release. For runnable material see [Evaluation](../EVALUATION.md).

A chooses which layers to replay. B chooses which experts to activate. The four policies are fixed, A alone, B alone and A+B. The four model dimensions are depth, expert count, residual width and expert width. EOS marks the end of a sequence. P99 denotes the 99th percentile of latency.

| 来源节次 · Section | 专题或登记名 · Original title | English gloss | 历史标识 · File identifiers | 原分类 · Status |
|---|---|---|---|---|
| §22 | 仅 A 在同步批中的临界错误系数 | Critical error coefficient for A alone in synchronous batches | `a_critical_constant.md` · `check_a_critical_constant.py` | ARCHIVE |
| §21 | 仅 A 在零错临界率左侧如何分配前缀损失 | How A alone allocates prefix losses just below the zero-error rate threshold | `a_near_threshold.md` · `check_a_near_threshold.py` | ARCHIVE |
| §15 | 能重训整个前端时，迟到地址和实际读取轮数怎样限制固定模型 | How late addresses and actual read rounds constrain a fixed model with a fully retrainable front end | `access_rounds.md` · `check_access_rounds.py` | ARCHIVE |
| §15 | 在同一任务上改变四个尺寸，重训能否补回丢失的信息 | Can retraining recover lost information as four model dimensions vary on one task? | `access_sizes.md` · `check_access_sizes.py` | ARCHIVE |
| §18 | 仅 A 追平联合方所需的存档容量 | Storage capacity A alone needs to match the joint policy | `adaptive_archive_cut.md` · `check_adaptive_archive_cut.py` | ARCHIVE |
| §18 | 跨地址摘要的零错与近零错逆界 | Converse bounds for zero and near-zero error with summaries spanning addresses | `archive_converse.md` · `check_archive_converse.py` | ARCHIVE |
| §20 | 零错门槛以下，错误率能否沿着更长的前缀趋于零 | Can error vanish as prefixes grow below the zero-error threshold? | `archive_error_threshold.md` · `check_archive_error_threshold.py` | ARCHIVE |
| §18 | 允许按摘要预绑配额时的有限长度锐门槛 | Sharp finite-length threshold when the summary can determine quotas in advance | `archive_finite_rate.md` · `check_archive_finite_rate.py` | ARCHIVE |
| §17 | 四个尺寸与长前缀的同预算收益率 | Gains at equal cost across four model dimensions and long prefixes | `archive_rate.md` · `check_archive_rate.py` | ARCHIVE |
| §16 | 地址揭晓前，固定 router 能用已归档的位选择读取哪一行 | Which row can a fixed router select from stored bits before the address is revealed? | `archive_side_information.md` · `check_archive_side_information.py` | ARCHIVE |
| §23 | 异步到达、专家争用和内生 EOS 的稳态预算 | Steady-state budgets with asynchronous arrivals, expert contention and endogenous stopping | `async_dispatch.md` · `check_async_dispatch.py` | ARCHIVE |
| §21 | 仅 B 在每地址两位以下的整请求最优误差渐近式 | Asymptotic optimal whole-request error for B alone below two bits per address | `b_near_threshold.md` · `check_b_near_threshold.py` | ARCHIVE |
| §12 | K0 的已提交状态等价判据 | K0 criterion for equivalence of committed states | `cache_equivalence.md` · `check_cache_equivalence.py` | ARCHIVE |
| §13 | 一个查询混入多少个旧位置，固定模型重训后还能恢复多少任务信息 | How much task information can a retrained fixed model recover as a query mixes more past positions? | `cache_pairing.md` · `check_cache_pairing.py` | ARCHIVE |
| §19 | 原生注意力写入怎样改变同一 token 的重放 | How native attention writes change replay of the same token | `cache_replay_source.md` · `check_cache_replay_source.py` | ARCHIVE |
| §10、§11 | 独立重训后，至少要检查几个干预入口 | Minimum number of intervention points to check after independent retraining | `calibration.md` · `check_calibration.py` | ARCHIVE |
| §14 | 迟到地址下，原生旁路的条件购买前沿 | When to pay for a native bypass given a late address | `conditional_purchase.md` · `check_conditional_purchase.py` | ARCHIVE |
| §16 | 四层邻点的精确 Hamming 达到构造 | An exact Hamming construction for the neighboring four-layer case | `depth_four.md` · `check_depth_four.py` | ARCHIVE |
| §22 | 同批专家分布改变耗时后，能达到多少正确率 | Achievable accuracy when the expert mix within a batch affects runtime | `dispatch_frontier.md` · `check_dispatch_frontier.py` | ARCHIVE |
| §22 | 四个尺寸损失同一位信息时，两种路由和两种调度怎样验收 | Testing two routing rules and two schedules when each of four dimension changes loses the same bit | `dispatch_size_transfer.md` · `check_dispatch_size_transfer.py` | ARCHIVE |
| §19 | 零摘要时，同步双请求的四臂最优正确率 | Optimal accuracy for four policies on two synchronous requests with no summary | `empty_archive_service.md` · `check_empty_archive_service.py` | ARCHIVE |
| §11 | 开放生成中的采样、EOS 与动作收益迁移 | Transfer of action gains under sampling and end-of-sequence stopping in open-ended generation | `eos_certificate.md` · `check_eos_certificate.py` | ARCHIVE |
| §11 | 一条请求决定继续生成，会影响多少条请求的 P99 | How many requests see a change in P99 latency when one request keeps generating? | `eos_queue.md` · `check_eos_queue.py` | ARCHIVE |
| §19 | Top-2 原生记录能识别多少专家，以及分叉怎样计费 | How many experts do native Top-2 logs identify, and what does branching cost? | `expert_graph_calibration.md` · `check_expert_graph_calibration.py` | ARCHIVE |
| §20 | 从有限终值确认专家动作方向的训练预算 | Training budget for identifying the sign of expert action gains from finitely many terminal outcomes | `expert_graph_minimax.md` · `check_expert_graph_minimax.py` | ARCHIVE |
| §14 | 共享专家重训下的鲁棒四轴门槛 | Robust thresholds along four axes when shared experts are retrained | `expert_retraining.md` · `check_expert_retraining.py` | ARCHIVE |
| §18 | 两银行存档任务的固定与仅 B 零错容量 | Zero-error capacities for fixed and B-only policies in a two-bank storage task | `fixed_archive_cut.md` · `check_fixed_archive_cut.py` | ARCHIVE |
| §20 | 每地址两位时固定臂的整请求最优正确率 | Optimal whole-request accuracy for the fixed policy at two bits per address | `fixed_product_converse.md` · `check_fixed_product_converse.py` | ARCHIVE |
| §20 | 每地址两至三位时，固定重放的整请求最优曲线 | Optimal whole-request performance of fixed replay from two to three bits per address | `fixed_rate_product.md` · `check_fixed_rate_product.py` | ARCHIVE |
| §21 | 极低摘要率下固定臂的整请求最优时序 | Optimal timing for the fixed policy at very low summary rates | `fixed_small_rate.md` · `check_fixed_small_rate.py` | ARCHIVE |
| §17 | 原生终值配对的覆盖缺口与补采费用 | Coverage gaps and sampling costs for paired terminal outcomes under native execution | `fork_identification.md` · `check_fork_identification.py` | ARCHIVE |
| §12 | Qwen3.5 GDN 分块核与逐 token 核的矩阵等价 | Matrix equivalence of chunked and token-by-token Qwen3.5 GDN kernels | `gdn_chunks.md` · `check_gdn_chunks.py` | ARCHIVE |
| §12 | GDN 从矩阵状态到有符号任务间隔 | From GDN matrix state to a signed task margin | `gdn_readout.md` · `check_gdn_readout.py` | ARCHIVE |
| §15 | 原生 router 与 mixer 连续重训下的全序列证书 | A sequence-wide certificate under continuous retraining of the native router and mixer | `global_router.md` · `check_global_router.py` | ARCHIVE |
| §24 | GDN–MoE–GQA 混合执行中，怎样辨认漏提交的 KV | Detecting missing key–value commits in hybrid GDN–MoE–GQA execution | `hybrid_cache_observation.md` · `check_hybrid_cache_observation.py` | KEEP |
| §11 | 从门控 MLP 构造事前 Indexer | Building an Indexer from a gated MLP to guide decisions in advance | `indexer_cost.md` · `check_indexer_cost.py` | KEEP |
| §17 | 从原生混合和有限分叉识别重训后的动作方向 | Identifying the sign of action gains after retraining from native mixtures and limited branching | `intervention_transfer.md` · `check_intervention_transfer.py` | ARCHIVE |
| §17 | 共享线索下，重放区间与激活配额何时必须合用 | When a shared cue requires joint choice of replay interval and activation quota | `joint_access.md` · `check_joint_access.py` | ARCHIVE |
| §17 | 两条线索共同可见时，联合收益能否保留到整批服务 | Does the joint gain survive batched serving when both cues are visible? | `joint_access_service.md` · `check_joint_access_service.py` | ARCHIVE |
| §17 | 四个尺度在同一个任务里何时保留、何时消除 A+B 的协同 | When changes to four dimensions preserve or erase A+B synergy on the same task | `joint_archive.md` · `check_joint_archive.py` | ARCHIVE |
| §15 | 可重训前端下固定字的终值判定 | Evaluating the terminal outcome of a fixed operation sequence with a retrainable front end | `learned_front.md` · `check_learned_front.py` | ARCHIVE |
| 配套专题 | A 与闭环学习：有限构造、代数命题和精确核验 | A and closed-loop learning through finite constructions, algebraic propositions and exact checks | `loops_learning.md` · `check_loops_learning.py` | ARCHIVE |
| §20 | 两银行有损摘要的付费有限前端 | A finite front end with explicit costs for lossy two-bank summaries | `lossy_frontend.md` · `check_lossy_frontend.py` | ARCHIVE |
| §12 | 从共同零矩阵写出偏好相反的 A 入口 | Constructing entry states with opposite A preferences from the same zero matrix | `matrix_entry.md` · `check_matrix_entry.py` | ARCHIVE |
| §12 | 完整矩阵 GDN 的有限步扰动与 MoE 重路由 | Finite-step perturbations in full-matrix GDN and MoE rerouting | `matrix_gdn.md` · `check_matrix_gdn.py` | ARCHIVE |
| §16 | 五条连续 SwiGLU 通道的六位归档障碍 | The six-bit storage barrier for five continuous SwiGLU channels | `middle_code.md` · `check_middle_code.py` | ARCHIVE |
| §22 | 多个专家动作共用一次终值校准的预算 | Budget for sharing one terminal calibration across multiple expert actions | `multi_action_calibration.md` · `check_multi_action_calibration.py` | ARCHIVE |
| §13 | 固定循环的原生门控可以消除四角奇偶性差距 | How native gating in a fixed loop can close the four-corner parity gap | `native_bypass.md` · `check_native_bypass.py` | ARCHIVE |
| §14 | 用固定原生字复现有限轨迹的完整提交状态 | Reproducing all committed state along a finite trajectory with a fixed sequence of native operations | `native_compilation.md` · `check_native_compilation.py` | ARCHIVE |
| §14 | 原生弱观测在完整重训后还能补回多少信息 | How much information can a weak native observation recover after full retraining? | `native_observation.md` · `check_native_observation.py` | ARCHIVE |
| §19 | 两银行付费重放的有损摘要 | Lossy summaries for two-bank replay with explicit replay costs | `paid_distortion.md` · `check_paid_distortion.py` | ARCHIVE |
| §20 | 两条分支用同一随机数生成到底时，多少次对照能确认值得扩集 | How many paired runs to completion with common randomness establish a gain from expanding the expert set? | `paired_terminal_cost.md` · `check_paired_terminal_cost.py` | ARCHIVE |
| §13 | 共享权重的 prefill–decode 四臂终值学习 | Learning from terminal outcomes in four prefill–decode policies with shared weights | `phase_erm.md` · `check_phase_erm.py` | ARCHIVE |
| §13 | 两阶段独立选参后，把每条预测执行到 EOS | Running each prediction to end of sequence after separate parameter selection for each phase | `phase_erm_service.md` · `check_phase_erm_service.py` | ARCHIVE |
| §12 | Prefill 与 decode 的阶段归因 | Attributing effects to prefill and decoding | `phase_identification.md` · `check_phase_identification.py` | ARCHIVE |
| §12 | Prefill 与 decode 的工作量迁移何时保持请求时延 | When shifting work between prefill and decoding preserves request latency | `phase_service.md` · `check_phase_service.py` | ARCHIVE |
| §12 | 先写入哪个词块，后来才知道要读哪个位置 | Which token block to store before the read position is known | `prefill_memory.md` · `check_prefill_memory.py` | ARCHIVE |
| §16 | 首批完成历史提高同均值、共同 P99 上限下的参照前沿 | How first-batch completion history improves the baseline frontier under matched mean latency and a common P99 cap | `queue_feedback.md` · `check_queue_feedback.py` | ARCHIVE |
| §24 | Qwen3.5-MoE 的 B-R／B-A 专家分发接口 | Qwen3.5-MoE dispatch for expert replacement (B-R) and expansion (B-A) | `qwen35_expert_dispatch.md` · `check_qwen35_expert_dispatch.py` | KEEP |
| §24 | Qwen3.5-MoE 的词块续接与重放事务 | Token-block continuation and replay transactions in Qwen3.5-MoE | `qwen35_replay_transactions.md` · `check_qwen35_replay_transactions.py` | KEEP |
| §13 | 自由校准以后，有限精度能否重新产生四个尺寸的失效阈值 | Can finite precision recreate failure thresholds across four dimensions after unrestricted calibration? | `readout_precision.md` · `check_readout_precision.py` | ARCHIVE |
| §18 | 同一份按地址存储的 KV 怎样区分完整层重放和仅 MoE 重放 | How the same address-indexed key–value store distinguishes full-layer replay from MoE-only replay | `replay_attention.md` · `check_replay_attention.py` | ARCHIVE |
| §10 | 同预算独立重训的四臂有限 MoE | Four independently retrained finite MoE policies at equal cost | `retrained_arms.md` · `check_retrained_arms.py` | ARCHIVE |
| §23 | GDN 入口的可折叠信号有多少个稳健码字 | How many robust codewords can a foldable signal at the GDN input support? | `retrained_entry_observation.md` · `check_retrained_entry_observation.py` | KEEP |
| §22 | 已提交的矩阵怎样翻转 A 的区间偏好 | How a committed matrix reverses A’s preferred replay interval | `robust_loop_entry.md` · `check_robust_loop_entry.py` | ARCHIVE |
| §21 | 同一 Top-2 偶环的跨架构校准阈值 | Calibration thresholds across architectures for the same even cycle of Top-2 pairs | `router_cycle_transfer.md` · `check_router_cycle_transfer.py` | ARCHIVE |
| §14 | 原生路由和专家分别读取一条线索时，固定模型能学到什么 | What can a fixed model learn when the native router and the expert each see a different cue? | `router_expert_interaction.md` · `check_router_expert_interaction.py` | ARCHIVE |
| §14 | 两种原生路由对同一线索的共同 logit 平移有不同反应 | How two native routing rules respond differently to a common logit shift from the same cue | `router_shift_transfer.md` · `check_router_shift_transfer.py` | ARCHIVE |
| 配套专题 | B 的动作价值与 A+B 的纯协同 | Action value for B and pure synergy in A+B | `routing_joint.md` · `check_routing_joint.py` | KEEP |
| 配套专题 | 从四轴联合干预到整批服务的有限例子 | A finite example linking a joint intervention across four axes to batched serving | `served_joint.md` · `check_served_joint.py` | ARCHIVE |
| 配套专题 | 将四尺寸稀疏模型接到动态批服务 | Serving a sparse model with four variable dimensions under dynamic batching | `served_size.md` · `check_served_size.py` | ARCHIVE |
| §15 | 两种动态合批调度下，固定参照的同均值与 P99 最优正确率 | Optimal fixed-policy accuracy at matched mean and P99 latency under two dynamic batching schedules | `service_optimum.md` · `check_service_optimum.py` | ARCHIVE |
| §10 | 16–18 · 动态批服务、全到达请求时延与固定对照 | Dynamic batching, latency across all arrivals and fixed baselines for items 16–18 | `service_queue.md` · `check_service_queue.py` | ARCHIVE |
| §11 | 四个尺寸怎样单独改变同预算动作收益 | How each of four model dimensions changes action gains at equal cost | `size_transfer.md` · `check_size_transfer.py` | ARCHIVE |
| §10 | 从原生源码到 Paper 2 的动作接口 | Mapping native source code to the action interfaces in Paper 2 | `source_interfaces.md` · `check_source_interfaces.py` | ARCHIVE |
| §21 | 连续到达时，两种调度的全请求 P99 怎样随架构和 EOS 改变 | How architecture and stopping behavior affect P99 across all arrivals under two schedules in continuous service | `stationary_batch_transfer.md` · `check_stationary_batch_transfer.py` | ARCHIVE |
| §13 | 只有终值时，双阶段路由能学到哪些动作 | Which actions can a two-phase router learn from terminal outcomes alone? | `terminal_training.md` · `check_terminal_training.py` | ARCHIVE |
| §11 | 独立重训后的四臂，在自行生成 EOS 时能否严格匹配预算 | Can four independently retrained policies match budgets exactly when each generates its own end-of-sequence token? | `trained_service.md` · `check_trained_service.py` | ARCHIVE |
| §13 | 四个尺寸在共享权重两阶段重训中的质量阈值 | Quality thresholds across four dimensions in two-phase retraining with shared weights | `trained_size_pair.md` · `check_trained_size_pair.py` | ARCHIVE |
| §13 | 四个尺寸变化时，怎样同时匹配真实执行字、EOS 和队列 | Matching actual operation sequences, stopping and queues as four dimensions vary | `trained_size_service.md` · `check_trained_size_service.py` | ARCHIVE |
| §10 | 重训后如何按实际权重认证 A 和 B 的局部动作收益 | Certifying local action gains for A and B from the actual retrained weights | `weight_certificate.md` · `check_weight_certificate.py` | ARCHIVE |
| 原 §10–23 附件 | Paper 2 预注册判死与降级协议 | Preregistered criteria for rejecting or narrowing claims in Paper 2 | `PAPER2_PREREG.md` | ARCHIVE |

### 后续索引项 · Later entries

| 对象 · Original title | English gloss | 历史标识 · File identifiers |
|---|---|---|
| 混合缓存回退检查 | Rollback checks for a hybrid cache | `check_k0_hybrid_rollback.py` |
| 同预算四臂与状态归因 | Four policies at equal cost and attribution of gains to state | `q4_state_synergy.md` · `check_q4_state_synergy.py` |
