---
title: "GitHub Copilot 在客户方案里的位置是开发者侧与代码平台——选型先问代码托管在哪、身份与设备用什么"
id: microsoft-ai-pillars-selection-c06
tags:
  - wiki
  - claim
---

### Claim: GitHub Copilot 在客户方案里的位置是开发者侧与代码平台——选型先问代码托管在哪、身份与设备用什么
- **ID**：microsoft-ai-pillars-selection-c06
- **关于**：[[microsoft-ai-pillars-selection]]、[[github-copilot]]
- **关于关系**：[[microsoft-ai-pillars-selection]] `uses` [[github-copilot]]
- **来源**：[[github-copilot]]、[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-08
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> 代码在 GitHub、身份与设备用 Entra / Intune 时，Copilot 基本是开发者侧的默认选项：agent 本来就在 PR 里，身份、设备、审计不用另起。它和另外两个支柱通过同一套 Copilot harness 相连——Copilot Studio 的 Microsoft Copilot harness（原 GitHub Copilot harness）、Foundry 的 `microsoft_copilot_preview` 托管 harness 都是同一套，所以"用 GitHub Copilot 的 harness 做业务 agent"的现实路径是 Foundry 托管 harness，而不是让业务用户用 GitHub Copilot。
