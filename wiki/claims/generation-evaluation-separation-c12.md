---
title: "judge 与 speaker 分离的第四域实例——语音轮次：判断与说出在同一 response 内则无人能否决"
id: generation-evaluation-separation-c12
tags:
  - wiki
  - claim
---

### Claim: judge 与 speaker 分离的第四域实例——语音轮次：判断与说出在同一 response 内则无人能否决
- **ID**：generation-evaluation-separation-c12
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列08：应答门控]]

> 训练循环、延迟测量、验证纪律之后的第四域：`create_response=true` 时"答完了没"的判断与"接下来说什么"的生成发生在同一个 response 里、无人能否决——这是提示词约束追问行为失效的结构原因。拆成独立 judge 调用（输出结构化 JSON）后，追问从模型自由行为变成应用显式触发的 `response.create`——生成/评估分离原则在实时语音链路的落地形态。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 79a3d5ba
