---
title: "最常见的是三种组合——员工 + 客户双侧、重活下沉到 Foundry、同一个 agent 两个入口"
id: microsoft-ai-pillars-selection-c05
tags:
  - wiki
  - claim
---

### Claim: 最常见的是三种组合——员工 + 客户双侧、重活下沉到 Foundry、同一个 agent 两个入口
- **ID**：microsoft-ai-pillars-selection-c05
- **关于**：[[microsoft-ai-pillars-selection]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-08
- **置信度**：0.65
- **状态**：active
- **证据类型**：理论（长效）

> 员工 + 客户双侧：员工助手用 Copilot Studio，客户侧语音用 Voice Live + Foundry Prompt Agent，两边的 agent 都在 Agent 365 里登记。重活下沉：Copilot Studio 的 Microsoft Copilot harness（原 GitHub Copilot harness）做编排，把需要自定义运行时的那一步交给 Foundry agent（connected agent），结果写回 Dataverse。同一个 agent 两个入口：一个 Foundry Prompt Agent 既发布到 Teams 给员工打字用，又被 Voice Live 绑定给网页语音用，prompt 和工具只维护一份。
