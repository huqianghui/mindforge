---
title: "金字塔底层——三层循环都压在\"做对的任务\"上；中圈资产按可能被清零折旧，评估集与验收标准最抗归零"
id: data-flywheel-c05
tags:
  - wiki
  - claim
---

### Claim: 金字塔底层——三层循环都压在"做对的任务"上；中圈资产按可能被清零折旧，评估集与验收标准最抗归零
- **ID**：data-flywheel-c05
- **关于**：[[data-flywheel]]、[[bitter-lesson]]
- **来源**：[[FinOps系列02：数据飞轮与RSI]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列02：数据飞轮与RSI]]

> slide《How can that be possible?》四层金字塔 algorithms < compute < data < doing the right task，越底层杠杆越大。对齐：algorithms = 内圈 RSI 与中圈 APO→SFT→RL（最小，在给定任务上提几个点）；compute = 外圈算力投资与 token 价格（传统 FinOps 盯住的那层）；data = 中圈积累的评估集与轨迹（决定优化有没有原料）；doing the right task = [[cost-per-task]] 的两变量分桶与"成功由接收方定义"（决定上面三层有没有意义）。警告：RSI 只能在给定任务上让策略变好、飞轮只能在给定任务上积累数据，都不能纠正任务选错；Goodhart 在此视角就是"任务定义错了"的症状。两个例子：FLAN lesson（instruction tuning 六千引用，事后看最优用量为零——算法层投入被更底层变化整体抹掉）；Bitterest lesson（GPT-2 时代没做 RLHF 不是缺算法算力，是没人把"按人类偏好对齐"当要做的任务，"doing the right task"在 LLM 史上只发生过约一次半）。推论：预算与杠杆成正比——花在选任务与定义成功上的时间不应少于 token 压缩与优化算法；中圈的 prompt 配方/skill 文本/微调数据在模型换代后都可能归零，要按"可能被清零"折旧，评估集与接收方判定标准最不易归零应优先投资。（把 [[bitter-lesson]]"通用方法+算力胜过领域知识"再推一层：连方法都不是关键）

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 288f89aa
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 data-flywheel `extends` bitter-lesson→（删）｜不变｜关系类型按用户裁决改写：data-flywheel extends bitter-lesson｜校验 971cc8c4
