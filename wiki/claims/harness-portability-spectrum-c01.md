---
title: "离模型越近越可移植——skill/MCP 高、prompt 中、subagent/hook/command 低"
id: harness-portability-spectrum-c01
tags:
  - wiki
  - claim
---

### Claim: 离模型越近越可移植——skill/MCP 高、prompt 中、subagent/hook/command 低
- **ID**：harness-portability-spectrum-c01
- **关于**：[[harness-portability-spectrum]]、[[model-context-protocol]]、[[skill-pattern]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-12-21
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-12-21 修订（冲突 #4）——依据：[[copilot-studio-harness-selection-c01]]（harness 建后不能互转）；"换 harness"补上"要重建"的限定

> 离模型近的资产只依赖"模型能读文本"这一最普适能力；离模型远的资产依赖 harness 私有机制（hook 挂的是 harness 内部生命周期事件，事件模型本身就是实现细节，换 harness 事件就不存在——hook 可移植性几乎为零）。Copilot Studio 三 harness 并存提供产品级证据：同一需求换 harness 要重建 agent（harness 建后不能互转），跑出的行为也不同，"选 harness 就是选行为语义"。
