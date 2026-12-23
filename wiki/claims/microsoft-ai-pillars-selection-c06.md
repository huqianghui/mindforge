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
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[github-copilot]]
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]

> 代码在 GitHub、身份与设备用 Entra / Intune 时，Copilot 基本是开发者侧的默认选项：agent 本来就在 PR 里，身份、设备、审计不用另起。它和另外两个支柱通过同一套 Copilot harness 相连——Copilot Studio 的 Microsoft Copilot harness（原 GitHub Copilot harness）、Foundry 的 `microsoft_copilot_preview` 托管 harness 都是同一套，所以"用 GitHub Copilot 的 harness 做业务 agent"的现实路径是 Foundry 托管 harness，而不是让业务用户用 GitHub Copilot。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6823de72
