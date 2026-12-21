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
- **最近更新**：2026-08-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 离模型近的资产只依赖"模型能读文本"这一最普适能力；离模型远的资产依赖 harness 私有机制（hook 挂的是 harness 内部生命周期事件，事件模型本身就是实现细节，换 harness 事件就不存在——hook 可移植性几乎为零）。Copilot Studio 三 harness 并存提供产品级证据：同一 agent 配置换 harness 跑出不同行为，"选 harness 就是选行为语义"。
