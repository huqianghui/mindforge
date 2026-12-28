---
title: "反向判据：何时不该挂 Agent——\"应用开轮 + 现成文本逐字读\"下 Agent 价值为零且 Agent 模式是负资产"
id: foundry-agent-type-selection-c09
tags:
  - wiki
  - claim
---

### Claim: 反向判据：何时不该挂 Agent——"应用开轮 + 现成文本逐字读"下 Agent 价值为零且 Agent 模式是负资产
- **ID**：foundry-agent-type-selection-c09
- **关于**：[[foundry-agent-type-selection]]
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列06：轮次控制的五道关卡]]
  - 官方文档｜2026-12-28｜限定｜[Quickstart: Voice Live with Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-agents-quickstart)｜agent 模式下可配置 interim_response（tool 与 latency 触发），"无 interim_response"的产品细节过时
- **复核**：2026-12-28 修订——依据：[Quickstart: Voice Live with Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-agents-quickstart)

> "谁开轮 × 谁给内容"2×2 控制权矩阵给本决策页补上缺失的反向判据（现页只讲组合方向）：**Agent 的价值 = 交给它的内容决定权**。VAD 自动开轮+模型自由生成=价值高；应用开轮+模型自由生成=中；应用开轮+现成文本逐字读=零——external API 与 bank linear 两种 persona 同在此行，挂 Agent 反而是负资产（丢 per-turn `instructions`、多一圈 Foundry runtime；interim_response 在 agent 模式下已可配置，不再是差异点），应走 `?model=` + 最小模型、Agent 字段留空；应用开轮+per-turn instructions 约束=模型模式独有档（Agent 模式失去 per-turn 参数化——"Voice Live 组合方向相反"Claim 的补充）。Agent 在语音场景的四个正向落点：分阶段混合、追问、内容无法预写、多 persona 共享同一 brain。产品配置启示：brain 类型应显式分三档 external-brain / foundry-agent / model+instructions。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 890e8c95
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-09-25→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 修订——依据：[Quickstart: Voice Li…；新增证据 官方文档/限定；引文改写｜状态 stale→active｜修订：矩阵与"Agent 价值 = 交给它的内容决定权"属设计推理，不随版本变化；但里面的产品细节"Agent 模式无 interim_response"已被官方快速入门推翻（Voice Live 接 Foundry agent 的官方示例配置了 interim_response，触发条件为 tool 与 latency）；"Agent 模式丢 per-turn instructions"本轮没有找到官方原句可核。｜校验 a96b725a
