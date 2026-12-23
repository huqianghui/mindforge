---
title: "小于 δ_min 的真实提升在门控眼里与噪声无法区分——accept/reject 退化成抛硬币"
id: pre-run-three-number-accounting-c02
tags:
  - wiki
  - claim
---

### Claim: 小于 δ_min 的真实提升在门控眼里与噪声无法区分——accept/reject 退化成抛硬币
- **ID**：pre-run-three-number-accounting-c02
- **关于**：[[pre-run-three-number-accounting]]
- **来源**：[[SkillOpt系列04：APO与SkillOpt联合展望]]
- **首次出现**：2026-07-15
- **最近更新**：2026-07-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-15｜支持｜[[SkillOpt系列04：APO与SkillOpt联合展望]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 δ_min/配对比较（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> `δ_min ≈ 2×σ_d/√n`（95% 置信）是 gate 能"看见"的最小真实差异。val=100、σ_d=0.12 时 δ_min≈0.024——比 video2frames 的整个剩余空间（≤0.02）还大，训练就是在烧 token 原地踏步（实战篇 149 万 token 事故的统计学版本）。反解 `n ≈ (1.96×σ_d/δ)²`：想分辨 +0.01 需要约 550 条 val，每步 gate 评估成本完全不成比例。这与 [[automatic-prompt-optimization]] 页"要可靠确认 Δ 需 SE ≤ Δ/2"的教训同源，但把它前移成了**开跑前的例行判断式**而非事后复盘。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0b6263a3
