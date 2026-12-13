# 复算与实验 · Evaluation

[首页](README.md) · [English home](README.en.md) · [数学基础 / Foundations](FOUNDATIONS.md) · [大问题](BIG_QUESTIONS/README.md) · [Big Questions](BIG_QUESTIONS/README.en.md)

## 1 · 已有的精确例子 / Reproduce now

在仓库根目录使用 Python 3.10 或更新版本。所有命令仅用标准库，无需模型或联网。

Run these commands from the repository root with Python 3.10 or later. All four run offline with the standard library and require no model.

```bash
python -I -B examples/twinkle.py
python -I -B examples/twinkle.py --p 1/2
python -I -B examples/twinkle.py --pairs examples/decisions.csv examples/outcomes.csv
python -I -B -m unittest discover -s tests -v
```

第一个命令列举 16 个状态和全部四种确定性二元规则，按概率精确求和。默认提示可靠度为 3/4。第二个命令用无信息的提示做负对照。第三个命令对同题分支结果计分。测试用 51 档提示可靠度、1,024 种五题二元结果表和每表三种粗分组检查公式，并覆盖错误输入。这些有限检查用于找计算错误。

The first command sums exact probabilities across 16 states for each of the four deterministic binary rules. The cue is correct with probability 3/4 by default. The second command uses an uninformative cue as a negative control. The third scores paired outcomes on the same cases. The tests check 51 cue reliabilities, all 1,024 binary outcome tables for two actions on five cases, three coarse partitions per table and invalid inputs.

| 例子 Example | 预期值 Expected |
|---|---|
| 直接答、固定选、按提示选、免费晚读 · Direct answer / fixed / cue / free late read, p = 3/4 | 1/2 · 3/4 · 7/8 · 1 |
| 固定选、按提示选 · Fixed / cue, p = 1/2 | 3/4 · 3/4 |
| 左、右、标记策略、基线 · Paired L / R / marked / baseline | 5/8 · 4/8 · 6/8 · 5/8 |
| 事后全知、相对最佳固定的增益 · Paired hindsight / gain over fixed | 7/8 · 2/8 |

### 配对数据格式 / Paired inputs

- [decisions.csv](examples/decisions.csv) 用 `id,mark,baseline`，两个策略各选 L 或 R。在查看分支终值之前冻结。<br>Each policy chooses L or R. Freeze both choices before revealing outcomes.
- [outcomes.csv](examples/outcomes.csv) 用 `id,L,R`，同题两项各记 0 或 1。每份文件 ID 唯一且集合相同。<br>Record both outcomes as 0 or 1. Each ID must occur exactly once in each file.
- 这八行是手写的算术样例。两份文件分开放置无法自动证明没有泄漏。工具只算等权配对统计，不认证时间顺序、预算相等或统计显著性。<br>The eight rows are synthetic. Separate files alone cannot rule out leakage. The calculator gives each case equal weight. It cannot certify the order of events, equal budgets or statistical significance.

## 2 · 尚未完成的两种研究 / Proposed studies

**A · 延后揭晓的问题。** 抽取文档并按来源划分训练、调试和留出。标记者读到材料时看不到具体问题。先提交标记，再揭晓由外部准备的多个问题。报告每份材料的正确率变化。这能测准备能力。

**B · 自主形成问题。** 同一来源材料上不提供具体问题，只提前约定领域、预算和有效发现标准。标记者输出一个位置或一对位置，也允许放弃。下游调查者读取材料和标记，自主提出可反驳的问题并提交核验物。预先定义的例子包括能重放的反例、可机械验证的推导、在未参与提问的留出数据上成立的预测。

**A · Withheld questions.** Split the documents by source into training, development and held-out sets. The marker sees the material and commits a mark before an external evaluator reveals several prepared questions. Report the change in accuracy per document. This tests preparation.

**B · Forming a question.** Specify the domain, budget and criteria for a valid finding in advance. Leave the question open. The marker selects one location, a pair of locations or none. A fresh investigator reads the source and any marks, poses a falsifiable question and supplies evidence. Examples include a reproducible counterexample, a mechanically checkable derivation or a prediction confirmed on data withheld during question formation. Success in A alone cannot establish B.

### 最小实验记录 / Minimal record

| 时刻 | 登记内容 |
|---|---|
| 0 | 冻结任务范围、输入来源划分、模型版本、读写权限、允许标记的数量与编码长度、总预算、最小有意义增益和核验规则。 |
| 1 | 记录标记位置、可见信息、生成代价及提交时间。对照方拿到同一份原文。禁止自由文本理由、隐藏排序和计时旁路。 |
| 2 | 对相同来源独立分叉。随机分配原标记、同文档内位置与长度匹配的替代标记、抹去标记、廉价排序、全部资源直接探索。 |
| 3 | 下游使用相同的研究流程、模型和总上限。额外查询、传输、保存、生成及重算都收费。抹去标记时分别测固定预算损耗对照和返还节省资源的强对照。 |
| 4 | 隐藏分组后验证结果。独立检查重复、已知结论改写和无意义命题。报告试验总数、失败与零发现的来源，避免只挑成功案例。 |

| Stage | What to record |
|---|---|
| 0 | Fix the task scope, source splits, model version, read and write permissions, number and bit length of marks, total budget, minimum meaningful gain and verification rules. |
| 1 | Log the selected locations, available information, marking cost and commitment time. Give every control the same source. Exclude free-text explanations and hidden signals in ordering or timing. |
| 2 | Start independent runs from each source. Randomly assign the original mark, a substitute matched for position and length in the same document, an erased mark, a cheap ranking rule or direct exploration with the entire budget. |
| 3 | Use the same downstream procedure, model and total spending limit. Charge for extra queries, transfers, storage, generation and recomputation. Test erasure twice, once with the marking cost still charged and once with the saved resources returned to exploration. |
| 4 | Keep verifiers blind to the assigned condition. Independently screen for duplicates, restatements of known results and vacuous claims. Report all trials, including failures and sources with zero findings. |

**主读数**　固定每份材料的总探索预算，以每份材料上独立核验通过的、不同的有效发现数为主。预先限定候选提交数，固定核验开销上限并记录实际成本。按来源计算同题差，对独立来源做配对区间估计。用同一材料的多次采样不能增加独立来源数。若允许大量假设，预先说明多重检验与留出验证。分开报告“对系统新”和“对文献新”。

**Primary outcome**　At a fixed exploration budget per source, count distinct findings that pass independent verification. Cap submissions and verification spending in advance and log actual costs. Compute paired differences within each source and estimate intervals across independent sources. Repeated runs on one source do not increase the independent sample size. If testing many hypotheses, specify how to handle multiple comparisons and held-out validation in advance. Report novelty to the system separately from novelty in the literature.

### 红队检查 / Failure conditions

- 替换标记后效果不变，不能归因给具体选择。<br>If swapping leaves the results unchanged, the evidence cannot attribute the gain to this particular selection.
- 位置、长度、稀有度、惊异度或简单打分追平，采用廉价方案。<br>If position, length, rarity, surprise or another simple score matches the result, use the cheaper rule.
- 标记可编码完整问题，测试退化为传递已形成的问题。限制可选位置，报告能传多少位，另用独立解码器尝试还原问题。<br>A mark may transmit a question already formed. Limit the available locations, report their capacity in bits and ask an independent decoder to recover the question.
- 时间戳只能确立外显先后。若标记者内部早已形成完整问题，当前实验无法排除这一点。<br>Timestamps establish the order of observable events. The marker may already have formed the question internally.
- 若只做了数据集内比较，结论限于该分布。若区间仍宽，结论留待检验。<br>Within-dataset comparisons support conclusions only for that distribution. Wide intervals leave the question open.

[给出一个先例、失败结果或更强对照](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/issues)时，请标明 T0–T5 编号、信息时间线、预算和可核验的记录。

When [reporting prior work, a failed test or a stronger control](https://github.com/ShokouP/LLM-Papers-Math-and-Evaluation/issues), include the T0–T5 question ID, when each signal became available, the budget and a verifiable record.
