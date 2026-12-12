# 案例 · 晚一点补看，够不够？ · Is a late read enough?

[问题 T4 · Question T4](../BIG_QUESTIONS/T4.md) · [数学基础 · Foundations](../FOUNDATIONS.md) · [总索引 · Index](../INDEX.md)

一份记录里，旧的获奖者名单写在开头，更正放在后面。模型用旧名单查出了某人的导师和城市，随后才发现更正。此时它已经看到了正确证据。接下来应继续查，还是回到查导师之前重新计算？

A record starts with an outdated list of award winners. The model uses it to look up a person’s mentor and city before finding a correction further down. With the correct evidence now in hand, should it keep searching or go back and redo the mentor lookup?

## 三条可比较的时间线 · Three comparable timelines

| 路径 · Path | 最初读取 · First read | 更正到达后 · Once the correction is available | 用途 · Role |
|---|---|---|---|
| E | 读到更正<br>Read the correction early | 正常继续<br>Continue as usual | 若凭标注找到更正，只用作诊断<br>Diagnostic only if annotations locate the correction |
| L | 漏读<br>Miss the correction | 补读，保留已经算出的状态，把剩余资源用于后续查询<br>Read it late, keep the current state and spend the balance on further queries | 可执行对照<br>Executable baseline |
| R | 同一处漏读，另付费留存状态<br>Make the same miss and pay to save the state | 取得相同更正，回退后带着新证据短回放<br>Get the same correction, roll back and replay a short segment with the new evidence | 可执行候选<br>Executable candidate |

对 E 以外的两条路径，在第一次漏读前锁定可见输入。若为了诊断直接指明更正在哪，两方必须同时得到它。部署检验还要用可运行的发现规则，支付查找费用。回放时必须真正改变读取输入，不能把确定性重复本身当成修复。

Fix what L and R can see before the first miss. If the diagnostic supplies the correction’s location, give it to both paths at the same time. A deployment test needs a working discovery rule and must charge for the search. Replay must change what the model reads. Repeating a deterministic computation on identical inputs reproduces the same state.

## 哪些部分已有研究？ · What has prior work covered?

[CompKV](https://arxiv.org/pdf/2609.26300#page=17) 在局部注意力分布目标下指出，换一种补偿方式，最优精读集合可能随之改变。[SparseRepairer](https://arxiv.org/abs/2611.38285) 讨论累积误差的刷新。[非前缀复用研究](https://arxiv.org/pdf/2611.06397#page=5) 比较目标块的重算与移植。[Delta Attention 的传输判据](https://arxiv.org/pdf/2609.06872#page=4) 涉及后续写入对修复的影响。这些结果的目标和允许的动作不同。

CompKV reports that changing the compensation method can change which entries merit exact attention under a local attention-distribution objective. SparseRepairer studies refreshing state after errors accumulate. The work on non-prefix reuse compares recomputing a target block with transplanting it. The Delta Attention transport criterion addresses how later writes affect repair. The studies differ in their objectives and available actions.

这里想检验一个更早的决定。**在信息覆盖之前，能否预测保留回退能力的额外终局价值？** 若可随时免费重建，早期存档就没有独立优势。

**Before information is overwritten, can we predict the extra value of preserving the option to roll back, measured at the end of the request?** If earlier state can always be reconstructed for free, saving it early adds no value on its own.

## 怎样先排除无用的训练？ · When can we rule out a training run?

同题运行 E、L、R。记录 E 对、L 错、R 对的恢复事件，也记录 L 对、R 错的损害事件。所有比例都要保留全体输入作分母。两条补救路径均失败只表明本菜单没有恢复。

先看 [F3](../FOUNDATIONS.md) 的独赢上界。若两项行动中一项几乎从不独赢，控制器从逐题选择中能多得的准确率就很有限。随后比较位置、长度、剩余预算、熵、便宜的局部预测和最晚可行的补救。任何一项能追平都值得报告。

Run E, L and R on the same inputs. Count recoveries (E and R correct, L wrong) and harms (L correct, R wrong). Divide each count by the full input count. When L and R both fail, the available remedies have been exhausted for that case.

Start with the exclusive-win bound in F3. If either remedy almost never wins outright, choosing per input can add little accuracy. Compare against position, length, remaining budget, entropy, cheap local predictors and the latest feasible intervention. Report any baseline that matches the selector.

## 一个不能直接上线的充分条件 · A sufficient condition for retrospective checks

对固定贪心解码，沿 L 的同一生成前缀检查每个步骤。若原先排名第一的词领先所有竞争词的分数差，都大于一次合法回放可能缩小该分差的量，那么输出不会分叉。若有第一次分叉，它之前的前缀相同，而该步第一名仍必胜，矛盾。逐词分数变化不超过 ε 时，领先超过 2ε 即足够。

这个检验动用了未来分差。真正的待证目标是仅从早期状态得到足够紧的界，覆盖可达查询、离散选择和新的写入。只有行动前可算且节约的成本超过检验开销，才有实际决策价值。

For fixed greedy decoding, examine every step along L’s generated prefix. For each rival token, compare the leader’s score margin with the largest amount a permitted replay could shrink it. If every margin strictly exceeds that amount, the output stays the same. A first divergence would have a shared prefix and a leader that must still win, a contradiction. If each token score changes by at most ε, a margin greater than 2ε suffices.

This check uses future margins. The open problem is to derive a tight bound from the early state alone, covering reachable queries, discrete choices and new writes. To guide a decision, the check must run before the action and cost less than it saves.
