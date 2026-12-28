---
title: "机制稳 ≠ 效果赢——100 任务无污染配对对决：SkillOpt 增益未泛化（gate 过拟合 val）、APO 边缘胜出、任务天花板 soft ≤ +0.02"
id: skillopt-c07
tags:
  - wiki
  - claim
---

### Claim: 机制稳 ≠ 效果赢——100 任务无污染配对对决：SkillOpt 增益未泛化（gate 过拟合 val）、APO 边缘胜出、任务天花板 soft ≤ +0.02
- **ID**：skillopt-c07
- **关于**：[[skillopt]]、[[automatic-prompt-optimization]]
- **关于关系**：[[skillopt]] `contrasts` [[automatic-prompt-optimization]]
- **来源**：[[SkillOpt系列03：提示词调优实战]]
- **首次出现**：2026-07-15
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-07-15｜支持｜[[SkillOpt系列03：提示词调优实战]]｜n=100（100 个任务无污染配对对决，SkillOpt 增益未泛化）
- **复核**：2026-11-07 确认——依据：依据：Notes/SkillOpt 系列03 git log --since=2026-07-15 无内容修订；同期 07-15 联合展望文章与之一致

> video2frames 三方对决（baseline / APO best / SkillOpt best），可比性三道保障：评分逐字节移植、同 target 同 judge、对两个优化器都无污染的 100 任务测试集。结果对 SkillOpt 不客气：soft 上 APO best 0.8056 > baseline 0.7879 > SkillOpt best 0.7846；配对差值 APO−SkillOpt +0.0210±0.0114（t=1.84, p≈0.07），SkillOpt−baseline −0.0033（持平）——旧 30 任务集上看到的 +0.008 是 **gate 对 val 的过拟合加噪声**（30 任务集单次 eval 方差 ±0.01–0.02 根本无法区分参赛者）。四条解读：① 门控保证的是"在 val 上不退步"，但 val 本身就是被反复优化的对象，不能替代 held-out 验证；② 全部差距在 judge_score，分类分量饱和 0.94–1.00 无梯度信号；③ `hard` 反而 baseline 最高（0.59）——调优把边缘任务压到阈下，又一个 hard 不适合做 gating 的实证；④ 保守机制（小步长+在位者保护）在提升空间本来就小（soft ≤ +0.02）的任务上，护住的可能只是 baseline 附近的小邻域——不摆动的代价是探索不足，APO 正因跳得远才摸到天花板。**机制选型要以任务的可提升空间和评估噪声为前提，而非无条件偏好"更稳"；移植优化器的完整闭环必须以无污染 held-out 配对对决收尾，否则"移植成功"只是管道意义上的成功。**

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2e2a2eca
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 skillopt `contrasts` automatic-prompt-o…→skillopt `contrasts` automatic-prompt-o…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 1e26cf27
