# 数学基础 · Foundations

[首页](README.md) · [大问题](BIG_QUESTIONS/README.md) · [复算](EVALUATION.md) · [文献](index/SOURCES.md)

下面是可以手算的基线。每一条都依赖明确的信息和行动限制。它们没有证明模型会自主发现线索。The results below are elementary baselines. They isolate the value of a **given** cue. None assumes that a learned system has discovered such a cue.

## F1 · 盒子的提示能告诉你什么？ / Action before answer

两只盒子里的值 $X_0,X_1$ 和提示 $S$ 是三个独立公平比特。明天的问题索引 $Q$ 以概率 $p$ 取 $S$，否则取 $1-S$，其中 $1/2\le p\le1$，翻转独立于所有比特。要回答 $Y=X_Q$。今天可按提示选一只盒子，读取、保存它的值。明天知道 $Q$ 后可以用保存的值答题，却不能再读另一只盒子。

1. **还未开盒。** 给定任意有正概率的 $(S,Q)$，目标硬币仍然公平。仅凭提示直接猜，最优正确率为 $1/2$。
2. **开盒。** 选中目标时答对，未选中时目标仍是独立公平比特。因此答对率等于 $1/2$ 加上命中率的一半。
3. **最佳策略。** $Q$ 的边缘分布均匀，固定选盒或与提示无关的事先随机混合都只有 $1/2$ 命中率。看见 $S$ 后按提示选最优，命中率 $p$。两种答对率之差为

$$
\frac{1+p}{2}-\frac34=\frac{2p-1}{4}.
$$

$p=1/2$ 时增益消失。允许另一方也读提示，简单复制即可追平。允许明天仍能读一盒，则等到知道 $Q$ 再开盒即可全对。这个例子没有给读取提示加额外费用。若一单位正确率的价值为 1，读提示的额外效用成本为 $c$，则净优势为上述差减 $c$。

**Proof in English.** The two payload bits are independent and fair. The fair signal predicts which one will be requested with probability $p$ and is independent of the payloads. Before looking inside a box even the pair $(S,Q)$ leaves the answer fair. Opening a box gives accuracy one on a hit and one half on a miss. The best fixed hit rate is one half. Following the signal attains the best conditional hit rate $p$. Giving a cheap rule the same cue closes the gap. If a read remains available after the query arrives, waiting attains perfect accuracy.

## F2 · 什么时候更细的信号有价值？ / Refining a decision

两项行动 L、R 均在每个样本的同一上限内可执行。冻结其后续策略。令 $D=Y_R-Y_L$ 为最终得分差，取值可正可负。$F$ 是双方已有的特征，$S$ 是新增信号。考虑有限观察和不限制计算的理想选择器。

$$
V(S\mid F)=\frac{\mathbb E|\mathbb E[D\mid F,S]|-\mathbb E|\mathbb E[D\mid F]|}{2}.
$$

**证明。** 以总选 L 为起点。观察 $Z$ 后，在 $\mathbb E[D\mid Z]>0$ 时改选 R，期望增量为条件均值正部的期望。将正部写成 $(x+|x|)/2$，分别代入 $(F,S)$ 和 $F$ 相减，一次项相消。根据绝对值的三角不等式，增量非负。严格为正当且仅当某个正概率的粗类别里，细分后同时出现正、负两种有正概率的条件均值。

若 $S$ 已由 $F$ 确定，公式给出零。真实系统仍可能因为某种表示更容易读出而省钱，须另行限制算法和读出预算。若读信号改变剩余动作菜单或使某项超支，必须先重建可行集合。

**Proof in English.** With observation $Z$, choose R where its conditional advantage is positive. Relative to L this earns the expectation of the positive part. Expand $x_+=(x+|x|)/2$ and subtract the coarse policy value. The linear terms cancel. Strict gain requires and suffices for a positive-mass coarse cell to split into positive and negative conditional advantages. This statement fixes the two feasible policies. A signal that costs resources can change feasibility.

## F3 · 先算上限，再决定是否训练 / Headroom

在同一批题上分别运行两项行动，按 0 或 1 评分。定义 $a=P(Y_R=1,Y_L=0)$，$b=P(Y_R=0,Y_L=1)$。给一个事后全知的选择器每道题的两个结果，相对最佳固定方的优势为

$$
\mathbb E[\max(Y_R,Y_L)]-\max(\mathbb E[Y_R],\mathbb E[Y_L])=\min(a,b).
$$

**证明。** 两方同时答对的部分记作 $u$。全知选择器得 $u+a+b$，较好的固定方得 $u+\max(a,b)$。相减即得。若二者总是同错同对，即使各自只有一半正确，也没有选择空间。

**Proof in English.** Both methods win together with probability $u$. Hindsight wins $u+a+b$, the better fixed method wins $u+\max(a,b)$. Their difference is the smaller exclusive win rate. The identity concerns two fixed branches under a specified coupling. It gives no bound for a third action or for reallocating budget across cases.

两条边缘正确率不能恢复同题的独赢率。涉及采样时需说明分支共享的随机因素。实测上限还受样本误差影响。参见 [Tian 与 Pearl，式 23](https://ftp.cs.ucla.edu/pub/stat_ser/R271-A.pdf#page=15)。

## F4 · 晚决策能否模拟早决策？ / Waiting

若对每个合法早期策略，都存在一个合法晚期策略，在同一资源与期限内保留全部所需信息，并能复现相同的终局得分分布，晚期策略的最优期望得分至少与早期一样。证明只需对早期策略的可复制得分逐一取上确界。

这是一条排除条件。找到一个状态被覆盖，只说明模拟可能变得困难。要证明严格优势，还要排除其他同价补救。

**English.** If every feasible early policy has a feasible late simulation with the same terminal score distribution, the late optimum is at least the early optimum. Take the supremum over simulations. Failure to exhibit a simulation does not prove strict early advantage.

## 从数学到机器 / What remains

上述推导没有回答系统如何在没有具体问题时自己形成有用的标记。尤其要区分外界已经定义、暂不揭晓的 $Q$ 与系统自己提出的新问题。前者可检验提前准备，后者还需要[独立核验的发现实验](BIG_QUESTIONS/T5.md)。
