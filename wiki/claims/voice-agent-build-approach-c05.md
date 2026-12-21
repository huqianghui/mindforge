---
title: "Copilot Studio 没有内置数字人——只能自建前端拼\"转写 → agent → avatar\"三段，适合展示、不适合产品级体验"
id: voice-agent-build-approach-c05
tags:
  - wiki
  - claim
---

### Claim: Copilot Studio 没有内置数字人——只能自建前端拼"转写 → agent → avatar"三段，适合展示、不适合产品级体验
- **ID**：voice-agent-build-approach-c05
- **关于**：[[voice-agent-build-approach]]、[[copilot-studio]]
- **关于关系**：[[voice-agent-build-approach]] `contrasts` [[copilot-studio]]；[[copilot-studio]] `contrasts` [[voice-agent-build-approach]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[Voice-Live系列05：两类数字人头像]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-08
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> 数字人（照片级 avatar 的实时视频加口型）是 Azure Speech 的能力，入口是 Voice Live 会话里的 avatar 或 Speech SDK 的实时 avatar API。给 Copilot Studio agent 做数字人：前端用 Speech SDK 转写，文本经 Direct Line（Standard）或 M365 Agents SDK 发给 agent，回复交给实时 avatar 合成。代价：三段各一跳、延迟最高；没有 Voice Live 内置的轮次能力；回复整段返回；接不进 Voice Live 的 agent 绑定；匿名访客只能走 Direct Line 且只适用 Standard。数字人本身就是产品时，走 Voice Live + Foundry Prompt Agent。
