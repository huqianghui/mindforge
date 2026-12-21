---
title: "昂贵模型判断、廉价模型执行——按风险分级而非按能力高低"
id: model-routing-c02
tags:
  - wiki
  - claim
---

### Claim: 昂贵模型判断、廉价模型执行——按风险分级而非按能力高低
- **ID**：model-routing-c02
- **关于**：[[model-routing]]
- **来源**：[[CodexSaver：基于MCP的模型路由]]
- **首次出现**：2026-05-11
- **最近更新**：2026-12-06
- **置信度**：0.85
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：官方 [fendouai/CodexSaver](https://github.com/fendouai/CodexSaver) README："Use the expensive model for judgment"，Codex 负责 reasoning、ambiguity、protected domains、approval，worker 处理 low-risk throughput；路由状态仍为 `preview` / `delegated_execution` / `codex_takeover`；v3.4 起风险判断细化到任务内的动作级（action-level risk policy、partial handoff），方向不变。16x 价差与 56% 是价格相关的估算，本轮未核

> 核心逻辑：「昂贵模型负责判断（reasoning），廉价模型负责执行（volume），永远不混淆两者」。留给旗舰模型：架构设计、安全审查、受保护域、最终审批、复杂多步推理；委派给廉价 worker：写单元测试、生成文档/注释、代码搜索与解释、样板填充、格式化。三种路由状态：`codex_takeover`（留宿主）/ `delegated_execution`（委派廉价模型）/ `preview`（仅展示决策）。DeepSeek vs OpenAI 旗舰输入 token 价差达 16x，假设 60% 是低风险执行类任务，单路由即省 ~56%。
