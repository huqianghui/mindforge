---
title: "在改成 reward>0 阈值过滤的本地版本上，留用样本数 80→86 是自举飞轮转动的实证；官方示例按比例切时这个数不能当信号"
id: sft-rejection-sampling-hands-on-c01
tags:
  - wiki
  - claim
---

### Claim: 在改成 reward>0 阈值过滤的本地版本上，留用样本数 80→86 是自举飞轮转动的实证；官方示例按比例切时这个数不能当信号
- **ID**：sft-rejection-sampling-hands-on-c01
- **关于**：[[sft-rejection-sampling-hands-on]]
- **来源**：[[Agent-Lightning系列06：SFT实战]]
- **首次出现**：2026-06-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-06-26｜支持｜[[Agent-Lightning系列06：SFT实战]]｜步骤：同一配置跑两轮自举，留用样本数 80 → 86
  - 官方文档｜2026-12-28｜限定｜[agent-lightning v0.3.0 sft_algorithm.py](https://github.com/microsoft/agent-lightning/blob/v0.3.0/examples/unsloth/sft_algorithm.py)｜官方示例按 reward 排序取前 triplet_fraction，留用数 = 总数 × 0.5，只随 triplet 总数变，不反映答对的轨迹数
- **复核**：2026-12-28 修订——依据：[agent-lightning v0.3.0 sft_algorithm.py](https://github.com/microsoft/agent-lightning/blob/v0.3.0/examples/unsloth/sft_algorithm.py)

> **原论断**：留用样本数 80→86 是自举飞轮转动的直接实证
>
> **修订说明（2026-12-28 修订）**：原标题"留用样本数 80→86 是自举飞轮转动的直接实证"没写条件。12-28 复核核到官方 sft_algorithm.py 各版本都是按 reward 排序取前 50%，这组数字来自本地改成阈值过滤的副本；标题补上条件，与正文限定一致（/detect-conflict 冲突 #3）。
>
> 以下为原记录：
>
> 同样 64 条题、同样 `reward>0` 阈值，留用样本从 iter0 的 80 涨到 iter1 的 86 = version_1 比 version_0 答对的轨迹更多。这是「模型越训越强 → 正确轨迹越多 → 可训样本越多」的 ReST 飞轮在真实数据上的直接证据，比 train_loss 下降更能反映进步。


> 2026-12-28 复核限定：这组 80 → 86 来自本地改成 `reward > 0` 阈值过滤的副本；官方示例按 reward 排序后切前 50%，那样留用数只随 triplet 总数变，不能当飞轮信号。要在官方示例上看飞轮，应看 reward > 0 的 triplet 数或 holdout 准确率。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 424385bd
- 2026-12-28 17:01｜/revalidate｜最近更新 2026-11-07→2026-12-28；复核 2026-11-07 确认——依据：库内无矛盾：git log 与 grep …→2026-12-28 修订——依据：[agent-lightning v0.3…；新增证据 官方文档/限定；引文改写｜不变｜修订：80→86 是在本地阈值版本上测得；官方按比例切时留用数只随总数变，不能当飞轮信号｜校验 8c525160
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜论断 留用样本数 80→86 是自举飞轮转动的直接实证→在改成 reward>0 阈值过滤的本地版本上，留用样本数 80→86 是自举…；引文改写｜不变｜修订：冲突 #3：标题加上本地阈值版本的条件，与正文限定一致｜校验 1a194773
