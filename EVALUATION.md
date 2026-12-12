# 复算与实验 · Evaluation

[首页](README.md) · [数学基础](FOUNDATIONS.md) · [大问题](BIG_QUESTIONS/README.md)

## 1 · 已有的精确例子 / Reproduce now

在仓库根目录使用 Python 3.10 或更新版本。所有命令仅用标准库。No model, internet access or external packages required.

```bash
python -I -B examples/twinkle.py
python -I -B examples/twinkle.py --p 1/2
python -I -B examples/twinkle.py --pairs examples/decisions.csv examples/outcomes.csv
python -I -B -m unittest discover -s tests -v
```

第一个命令列举 16 个状态和全部四种确定性二元规则，按概率精确求和。默认提示可靠度为 3/4。第二个命令用无信息的提示做负对照。第三个命令对同题分支结果计分。测试用 51 档提示可靠度、1,024 种五题二元结果表和每表三种粗分组检查公式，并覆盖错误输入。这些有限检查用于找计算错误。

| 例子 Example | 预期值 Expected |
|---|---|
| Direct answer / fixed / cue / free late read, p = 3/4 | 1/2 · 3/4 · 7/8 · 1 |
| Fixed / cue, p = 1/2 | 3/4 · 3/4 |
| Paired L / R / marked / baseline | 5/8 · 4/8 · 6/8 · 5/8 |
| Paired hindsight / gain over fixed | 7/8 · 2/8 |

### 配对数据格式 / Paired inputs

- [decisions.csv](examples/decisions.csv) 用 `id,mark,baseline`，两个策略各选 L 或 R。在查看分支终值之前冻结。Save the two decisions before revealing outcomes.
- [outcomes.csv](examples/outcomes.csv) 用 `id,L,R`，同题两项各记 0 或 1。每份文件 ID 唯一且集合相同。Pair both outcomes on identical IDs.
- 这八行是手写的算术样例。两份文件分开放置无法自动证明没有泄漏。工具只算等权配对统计，不认证时间顺序、预算相等或统计显著性。The eight rows are synthetic. The calculator cannot certify blinding, costs or uncertainty.

## 2 · 尚未完成的两种研究 / Proposed studies

**A · 延后揭晓的问题。** 抽取文档并按来源划分训练、调试和留出。标记者读到材料时看不到具体问题。先提交标记，再揭晓由外部准备的多个问题。报告每份材料的正确率变化。这能测准备能力。

**B · 自主形成问题。** 同一来源材料上不提供具体问题，只提前约定领域、预算和有效发现标准。标记者输出一个位置或一对位置，也允许放弃。下游调查者读取材料和标记，自主提出可反驳的问题并提交核验物。预先定义的例子包括能重放的反例、可机械验证的推导、在未参与提问的留出数据上成立的预测。

**A** hides externally prepared queries until marks are committed. Measure answer quality on later queries. **B** supplies a domain and verification rule but no specific question. A fresh investigator must formulate a question and supply a reproducible result. Study A alone cannot establish B.

### 最小实验记录 / Minimal record

| 时刻 | 登记内容 |
|---|---|
| 0 | 冻结任务范围、输入来源划分、模型版本、读写权限、允许标记的数量与编码长度、总预算、最小有意义增益和核验规则。 |
| 1 | 记录标记位置、可见信息、生成代价及提交时间。对照方拿到同一份原文。禁止自由文本理由、隐藏排序和计时旁路。 |
| 2 | 对相同来源独立分叉。随机分配原标记、同文档内位置与长度匹配的替代标记、抹去标记、廉价排序、全部资源直接探索。 |
| 3 | 下游使用相同的研究流程、模型和总上限。额外查询、传输、保存、生成及重算都收费。抹去标记时分别测固定预算损耗对照和返还节省资源的强对照。 |
| 4 | 隐藏分组后验证结果。独立检查重复、已知结论改写和无意义命题。报告试验总数、失败与零发现的来源，避免只挑成功案例。 |

**主读数**　固定每份材料的总探索预算，以每份材料上独立核验通过的、不同的有效发现数为主。预先限定候选提交数，固定核验开销上限并记录实际成本。按来源计算同题差，对独立来源做配对区间估计。用同一材料的多次采样不能增加独立来源数。若允许大量假设，预先说明多重检验与留出验证。分开报告“对系统新”和“对文献新”。

**Primary outcome**　At a fixed per-source budget, count distinct verified findings under a common submission cap. Blind the verifier. Include sources with zero discoveries. Compare arms within source, then estimate uncertainty over independent sources. Record all search and verification costs and distinguish new-to-agent findings from new-to-literature claims.

### 红队检查 / Failure conditions

- 替换标记后效果不变，不能归因给具体选择。If swapping leaves results unchanged, the specific mark lacks evidence of value.
- 位置、长度、稀有度、惊异度或简单打分追平，采用廉价方案。If a simple rule ties, the expensive signal lacks a demonstrated advantage.
- 标记可编码完整问题，测试退化为传递已形成的问题。限制可选位置，报告能传多少位，另用独立解码器尝试还原问题。A position is a communication channel. Test what it leaks.
- 时间戳只能确立外显先后。若标记者内部早已形成完整问题，当前实验无法排除这一点。An early timestamp cannot certify the absence of an internal question.
- 若只做了数据集内比较，结论限于该分布。若区间仍宽，结论留待检验。A wide interval is inconclusive.

[给出一个先例、失败结果或更强对照](https://github.com/ShokouP/Twinkle/issues)时，请标明 T0–T5 编号、信息时间线、预算和可核验的记录。
