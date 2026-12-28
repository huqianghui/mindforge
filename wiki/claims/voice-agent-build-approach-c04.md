---
title: "电话入口单独看底座——有 D365 Contact Center、要标准 IVR 走 Copilot Studio 语音 agent，要自定义体验、模型或数据驻留走 Voice Live + ACS"
id: voice-agent-build-approach-c04
tags:
  - wiki
  - claim
---

### Claim: 电话入口单独看底座——有 D365 Contact Center、要标准 IVR 走 Copilot Studio 语音 agent，要自定义体验、模型或数据驻留走 Voice Live + ACS
- **ID**：voice-agent-build-approach-c04
- **关于**：[[voice-agent-build-approach]]、[[copilot-studio]]
- **关于关系**：[[copilot-studio]] `contrasts` [[voice-agent-build-approach]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Foundry-Agent与Copilot-Studio的选型]]
  - 官方文档｜2026-12-28｜支持｜[Use interactive voice response in your agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/voice-agents-tools-knowledge-mcp)｜Copilot Studio 语音 agent 在标准 harness 上，支持 DTMF、转接、上下文变量
  - 官方文档｜2026-12-28｜支持｜[Real-time agents overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-realtime-voice-agents)｜GPT-Realtime 在 Global Standard 下可能跨地理处理数据
  - 官方文档｜2026-12-28｜支持｜[Use the Call Center Voice Agent Accelerator](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-telephony)｜Voice Live + ACS Call Automation 的呼叫中心模板
  - 官方文档｜2026-12-28｜限定｜[Integrate telephony channels with a voice agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/voice-agent-telephony-channels)｜Foundry 语音 agent 自带电话通道（Teams Phone 扩展、Twilio；SIP 预览）
- **复核**：2026-12-28 修订——依据：[Use interactive voice response in your agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/voice-agents-tools-knowledge-mcp)、[Real-time agents overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-realtime-voice-agents)、[Use the Call Center Voice Agent Accelerator](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-telephony)

> Copilot Studio 一侧：DTMF、转人工、答录机检测、上下文交给坐席现成，但只在 Standard harness 上、与 D365 绑得紧、可调的轮次参数少，gpt-realtime 在 Global Standard 下的处理地域要先过合规。Voice Live 一侧：semantic VAD、降噪与回声消除、自定义音色、模型三档或 BYOM，有 Call Center Voice Agent Accelerator 模板起步，但 IVR 菜单、转人工、录音要基于 ACS Call Automation 自己写。Foundry 语音 agent 现在也有官方的电话通道（Teams Phone 扩展、Twilio，SIP 为预览），可作为第三条路评估。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 99f0575d
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-11-08→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Use interactive voic…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：Copilot Studio 一侧（标准 harness、DTMF、转接、答录机检测、GPT-Realtime 在 Global Standard 下可能跨地域处理）与 Voice Live + ACS + Call Center Accelerator 一侧都核到；但"第三条路"已不止 Hosted Agent：Foundry 语音 agent 本身有官方电话通道（Teams Phone 扩展、Twilio，SIP 为预览），正文应写成 Foundry 语音 agent 的电话集成。｜校验 dc94889e
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 voice-agent-build-approach `contrasts` …→copilot-studio `contrasts` voice-agent-…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 83b1ee0b
