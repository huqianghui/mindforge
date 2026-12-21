---
title: "Agent 365 SDK 不绑定 Copilot Studio，跑在 AWS、用 LangGraph 写的 agent 也能接——但遥测要求租户里至少一个用户有 E7 或 Agent 365 许可，否则被静默丢弃、请求照样返回 200"
id: entra-agent-id-c16
tags:
  - wiki
  - claim
---

### Claim: Agent 365 SDK 不绑定 Copilot Studio，跑在 AWS、用 LangGraph 写的 agent 也能接——但遥测要求租户里至少一个用户有 E7 或 Agent 365 许可，否则被静默丢弃、请求照样返回 200
- **ID**：entra-agent-id-c16
- **关于**：[[entra-agent-id]]
- **来源**：[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 它不构建 agent，只给已存在的 agent 加身份、受治理的 Work IQ 工具和通知；trace 的根上必须有合法的 invoke_agent span，否则只能在 Defender 高级搜索里查到；Work IQ 工具要 M365 Copilot 许可且只支持 OBO，S2S agent 用不了；通知要给 agent 分配用户账号，目前只在 Frontier 预览。
