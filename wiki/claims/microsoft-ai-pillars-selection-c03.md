---
title: "接缝处的硬约束比功能差异更决定成败——managed app 调 agent、Voice Live 绑定、数字人渲染、私网发布都只有一条官方路"
id: microsoft-ai-pillars-selection-c03
tags:
  - wiki
  - claim
---

### Claim: 接缝处的硬约束比功能差异更决定成败——managed app 调 agent、Voice Live 绑定、数字人渲染、私网发布都只有一条官方路
- **ID**：microsoft-ai-pillars-selection-c03
- **关于**：[[microsoft-ai-pillars-selection]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[copilot-studio-harness-selection]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-08
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[copilot-studio-harness-selection]]

> 浏览器里的 managed app 同步调不到任何 harness 的 agent；Copilot Studio 的语音只在 Standard harness 上，harness 建后不能互转；Copilot Studio 挂 Foundry agent 要求主 agent 是 Microsoft Copilot harness（原 GitHub Copilot harness）、Foundry agent 开启 Activity 协议；Voice Live 的 agent 绑定只认 Prompt Agent 且必须 Entra 认证；数字人渲染只能来自 Azure Speech avatar；关闭公网的 Foundry project 不能从 portal 发布到 M365；managed app 只服务内部 Entra 用户。另有一票否决项：gpt-realtime 在 Global Standard 下可能在资源地域之外处理数据，严格驻留的客户要先过合规。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0aad0b22
