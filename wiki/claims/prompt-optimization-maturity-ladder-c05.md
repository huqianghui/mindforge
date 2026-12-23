---
title: "阶梯是数据飞轮中圈的优化环节：L0→L2 每上一级人的参与从\"人改人看\"退到\"人定评估集、算法闭合回路\"；L1 用 RLHF 式主观分、L2 才可能接 RLVR 式客观分；L2→RSI 的迁移阈值尚未知"
id: prompt-optimization-maturity-ladder-c05
tags:
  - wiki
  - claim
---

### Claim: 阶梯是数据飞轮中圈的优化环节：L0→L2 每上一级人的参与从"人改人看"退到"人定评估集、算法闭合回路"；L1 用 RLHF 式主观分、L2 才可能接 RLVR 式客观分；L2→RSI 的迁移阈值尚未知
- **ID**：prompt-optimization-maturity-ladder-c05
- **关于**：[[prompt-optimization-maturity-ladder]]、[[data-flywheel]]、[[recursive-self-improvement]]、[[rlvr]]
- **关于关系**：[[data-flywheel]] `uses` [[prompt-optimization-maturity-ladder]]；[[rlvr]] `constrains` [[prompt-optimization-maturity-ladder]]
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

> FinOps 系列 02 把三层嵌套循环（经济飞轮 / 工程数据飞轮 / RSI）的中圈定义为"使用洞见 → 评估 → 优化 → 部署"，优化手段沿本阶梯 prompt 改写 → APO → SFT → RL 升级（[[data-flywheel]]）。评估信号的成熟度对应 reward 来源：L1 阶段 LLM-judge 主观分是 RLHF 式信号、人闭合回路；到 L2 才有机会接 RLVR 式客观 reward、算法闭合回路；内圈 RSI 在 replay 中比较策略几乎只能建立在 RLVR 式信号上（主观分离线不可重得）。飞轮路线在右栏任务上的四步（人当验证器积累带标签样本 → 客观 reward 可用成功率上升 → 越过迁栏阈值 → 人力转向下一批）中，L1 阶段的 bad case 正是 L2 评估集的种子——与本页 30~50 条起步 / 100+ 条稳定的迁移阈值一致。开放问题：从 L2 到 RSI 是否有类似阈值还是取决于 replay 的 coverage。FLAN lesson 的提醒：L2 产出的 prompt 配方 / skill 文本 / 微调数据在模型换代后可能归零，评估集与验收标准最抗归零应优先投资。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8b8aeecf
