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
- **关于关系**：[[copilot-studio]] `contrasts` [[voice-agent-build-approach]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]、[[Voice-Live系列05：两类数字人头像]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 推断｜2026-10-27｜支持｜[[Voice-Live系列05：两类数字人头像]]
  - 官方文档｜2026-12-28｜支持｜[Text to speech avatar overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-text-to-speech-avatar)｜数字人（TTS avatar）是 Azure Speech 的能力
  - 官方文档｜2026-12-28｜支持｜[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)｜Foundry 语音 agent 在配置里可直接启用 avatar（Voice Live + Foundry agent 路径）
- **复核**：2026-12-28 确认——依据：[Text to speech avatar overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-text-to-speech-avatar)、[Configure a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-voice-agent)

> 数字人（照片级 avatar 的实时视频加口型）是 Azure Speech 的能力，入口是 Voice Live 会话里的 avatar 或 Speech SDK 的实时 avatar API。给 Copilot Studio agent 做数字人：前端用 Speech SDK 转写，文本经 Direct Line（Standard）或 M365 Agents SDK 发给 agent，回复交给实时 avatar 合成。代价：三段各一跳、延迟最高；没有 Voice Live 内置的轮次能力；回复整段返回；接不进 Voice Live 的 agent 绑定；匿名访客只能走 Direct Line 且只适用 Standard。数字人本身就是产品时，走 Voice Live + Foundry Prompt Agent。


> 2026-12-28 复核补充：Foundry 语音 agent 的配置里已经直接支持 avatar；官方文档里没有找到 Copilot Studio 提供内置数字人的说明。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6e7b1c18
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-11-08→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Text to speech avata…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：正面部分核到——数字人是 Azure Speech 的能力，Copilot Studio 自定义应用经 Direct Line 通信，Foundry 语音 agent 配置里有 avatar；但"Copilot Studio 没有内置数字人"是否定性论断，我搜了官方 Learn 与 Tech Community 没有找到 Copilot Studio 提供内置 avatar 的文档，但缺失不能证明不存在，且没有读到"匿名访客只能走 Direct Line 且只适用 Standard"的原文。｜校验 2dbc2c80
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 voice-agent-build-approach `contrasts` …→copilot-studio `contrasts` voice-agent-…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 dd6b4db9
