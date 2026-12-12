# 从线索到执行 · 20 项模型与系统子问题

[大问题专区](README.md) · [历史题名索引](../index/ARCHIVE_INDEX.md) · [总索引](../INDEX.md)

这张表保留早期规划的 01–20 顺序，供研究者选择具体的工程检验。各项是建模或验证义务，其中包括普通对照、域迁移和成本核算。没有把它们列作二十个新猜想。01–06 讨论执行，07–09 讨论学习，10–15 讨论迁移，16–18 讨论服务，19–20 讨论协同。

These are implementation and comparison questions for adaptive computation, including looped layers and expert routing. The IDs preserve an earlier checklist. No model-level performance is claimed.

| ID | 相关主问题 | 对象 | 要检查什么 |
|---|---|---|---|
| M01 | [T4](T4.md) | 从同一前缀到两种重放 · Reachability and rollback | 能分别到达完整层与仅专家子层的入口吗？回退后检查全部可读状态和相同后缀。 |
| M02 | [T2](T2.md) | 提前选层 · Early layer selection | 冻结可见信号，用留出任务检验重放位置和次数带来的条件收益。 |
| M03 | [T3](T3.md) | 固定重放上限 · Fixed and randomized schedules | 同计前缀写入、查询和执行费用。固定方可在预算内事前随机化。 |
| M04 | [T4](T4.md) | 替换与扩集 · Expert substitution and expansion | 分别跟踪等数量替换、增加专家后的权重归一化、共享分支和最终读出。 |
| M05 | [T1](T1.md) | 漏候选和错排 · Candidate regret | 报告漏掉好动作造成的终局损失，另报召回率。 |
| M06 | [T3](T3.md) | 何时付费查询 · Paying for information | 与固定扩大激活数和无需索引的旁路按同价比较。 |
| M07 | [T1](T1.md) | 从局部到整请求 · Local versus terminal value | 固定后续策略的单步干预效应，何时能预测完整请求收益？ |
| M08 | [T4](T4.md) | 未访问的分支 · Missing counterfactuals | 估计原始轨迹未覆盖的概率。不能观察的动作先报最坏区间。 |
| M09 | [T5](T5.md) | 补采价值 · Data collection cost | 从同一前态采多少分支才够用？计入抵达该状态和训练选择器的成本。 |
| M10 | [T2](T2.md) | 层数 L · Depth | 保持可比的读出与预算，只改变深度，检验信号出现时刻及失效阈值。 |
| M11 | [T1](T1.md) | 专家数 E · Expert count | 把专家拆分造成的支持集变化追踪至行动价值。 |
| M12 | [T1](T1.md) | 隐藏宽度 d · Residual width | 先测函数保持的增宽，再排查改变信号可读性的机制。 |
| M13 | [T1](T1.md) | 专家宽度 h · Expert width | 对照保持函数的复制，检查受限表示或截断如何改变行动优势。 |
| M14 | [T2](T2.md) | 重训与架构迁移 · Retraining and transfer | 冻结规律和干预定义。原生输出相同不能保证行动效果相同。 |
| M15 | [T1](T1.md) | 逐例和总体 · Individual and population guarantees | 预先声明哪些样本可保住动作方向及裕度，再分别报告覆盖率和总体损失。 |
| M16 | [T3](T3.md) | 服务负载 · Workload and stability | 从索引、实际调用、缓存、生成长度推到批次工作量，区分吞吐与积压。 |
| M17 | [T3](T3.md) | 动态调度 · Scheduling and tail latency | 在先到先服务和解码优先下按所有到达请求统计延迟，保留未完成请求。 |
| M18 | [T3](T3.md) | 公平服务预算 · Feasible fixed reference | 锁定平均时延和尾部限制后，计算可行的最强固定参照。 |
| M19 | [T1](T1.md) | 重放与选专家的四臂 · Factorial action controls | 同一起点和总成本比较固定、仅重放、仅改专家与联合方案。去除时钟、步数和标记泄漏。 |
| M20 | [T1](T1.md) | 协同的适用范围 · Interaction versus feedback | 给固定方同价读口并允许重训。区分状态改变动作效果与状态帮助选择动作。 |

### 四个跨项检查

1. **执行**　发生了宣称的动作吗？恢复原状态后还有什么能被后续读取？
2. **价值**　哪个决策前信号能改变最优动作？观察和行动的费用由谁支付？
3. **强对照**　如果简单方案也能读同一信号、使用同一预算，优势还剩多少？
4. **归因**　两种操作合起来有用，是否真的说明第二个选择需要第一步的反馈？

最后一条尤其容易混淆。设第一步写入 x，第二步从自己的输入读出 y，最终输出 xy。第二步的效果依赖 x，但只要 y 提前可见，第二步的选择就可以预排。要证明反馈必要，须排除同成本的提前安排。
