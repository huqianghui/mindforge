---
title: "ROI 必须站在接收方算——\"成功\"的判定归接收方，验收口径与优化口径分开"
id: cost-per-task-c03
tags:
  - wiki
  - claim
---

### Claim: ROI 必须站在接收方算——"成功"的判定归接收方，验收口径与优化口径分开
- **ID**：cost-per-task-c03
- **关于**：[[cost-per-task]]、[[generation-evaluation-separation]]、[[recursive-self-improvement]]
- **关于关系**：[[generation-evaluation-separation]] `grounds` [[cost-per-task]]；[[recursive-self-improvement]] `constrains` [[generation-evaluation-separation]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]、[[FinOps系列02：数据飞轮与RSI]]、[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列01：从token价格到任务花费]]
  - 推断｜2026-09-26｜支持｜[[FinOps系列02：数据飞轮与RSI]]
  - 推断｜2026-09-26｜支持｜[[TypeSafe-Jev：可校准的决策原语]]
  - 官方文档｜2026-12-28｜限定｜[Building abundant intelligence](https://openai.com/index/building-abundant-intelligence)｜供给方也把"成功结果的完整成本（含监督与错误）"当度量单位，支持成功判定落在结果端；"验收与优化口径分开""Goodhart 后果"仍是推断
- **复核**：2026-12-28 确认——依据：[Building abundant intelligence](https://openai.com/index/building-abundant-intelligence)

> 生产方视角："返回了结果、没报错、token 很少"=完成得很便宜；接收方视角："能不能直接用、改的时间是否比自己写还长"才是完成。slide 把 Slop/Spam 放在 Too good to be true 栏正是警告：站生产方它最便宜，站接收方价值为负。工程含义两条：① 成功判定归接收方不归生成方——与 [[generation-evaluation-separation]] 同一原则；② 验收分逐字节不动作历史可比业务口径，优化用 reward 单独设计——[[reward-design-three-inputs]] 的"两本账"在 FinOps 语境同样成立；不分家的后果是 Goodhart（cost per task 直接当 RSI 目标会学到省钱但降质：少验证、缩输出、模糊情况直接宣告完成，错误暴露有延迟）。

> 2026-12-23 合并重复 Claim：generation-evaluation-separation-c13 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e08e0cd1
- 2026-12-23 13:01｜Claude Code（合并重复）｜关于 cost-per-task→cost-per-task、generation-evaluati…；来源 FinOps系列01：从token价格到任务花费→FinOps系列01：从token价格到任务花费、FinOps系列…；新增证据 推断/支持、推断/支持；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 11398d87
- 2026-12-23 13:02｜Claude Code（合并修复）｜关于关系 （无）→generation-evaluation-separation `g…｜不变｜合并重复时漏并被删条目的「关于关系」，从 git 历史取回补上｜校验 5adfc075
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 generation-evaluation-separation `groun…→generation-evaluation-separation `groun…｜不变｜关系类型按用户裁决改写：cost-per-task extends generation-evaluation-separation｜校验 4ca6953b
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-09-28→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[Building abundant in…；新增证据 官方文档/限定｜状态 stale→active｜确认：这是设计原则，不随产品版本变；OpenAI 的度量口径（"成功结果"、含复核与错误）同方向，但它是供给方，不直接证明"接收方判定"。｜校验 0858ee8d
