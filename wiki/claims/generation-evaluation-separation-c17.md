---
title: "工程优化域实例：生成设计变快变便宜后，瓶颈转到评估——高保真仿真每个设计要几天到几周，评估的可信度和速度决定了能优化到哪"
id: generation-evaluation-separation-c17
tags:
  - wiki
  - claim
---

### Claim: 工程优化域实例：生成设计变快变便宜后，瓶颈转到评估——高保真仿真每个设计要几天到几周，评估的可信度和速度决定了能优化到哪
- **ID**：generation-evaluation-separation-c17
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-12-16｜支持｜[[GPT-6.3-Astra升级背后的后训练逻辑]]

> OpenAI 马自达博客的原话（2026-12-18 全文核对）："generating new designs becomes faster and less costly, and the bottleneck shifts to evaluating those designs through high-fidelity physics simulations"。agent 团队并行探索得越多，仿真时间越成为瓶颈；换成代理模型提速后，代理的准确性与适用范围又成了新瓶颈，且可能被钻空子。博客给出的研究方向是让 agent 学会何时信近似预测、何时花钱跑高保真仿真。和 [[model-harness-codesign]] 新增的"harness 价值往评估侧移"是同一判断在两个层面：训练侧（验证器决定后训练能力边界，见 [[rlvr]]）与使用侧（评估决定 agent 能被放手多远）。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1e2bd9b2
