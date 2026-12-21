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
- **关于关系**：[[voice-agent-build-approach]] `contrasts` [[copilot-studio]]；[[copilot-studio]] `contrasts` [[voice-agent-build-approach]]
- **来源**：[[Foundry-Agent与Copilot-Studio的选型]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-08
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务

> Copilot Studio 一侧：DTMF、转人工、答录机检测、上下文交给坐席现成，但只在 Standard harness 上、与 D365 绑得紧、可调的轮次参数少，gpt-realtime 在 Global Standard 下的处理地域要先过合规。Voice Live 一侧：semantic VAD、降噪与回声消除、自定义音色、模型三档或 BYOM，有 Call Center Voice Agent Accelerator 模板起步，但 IVR 菜单、转人工、录音要基于 ACS Call Automation 自己写。Hosted Agent 现在也有官方的 Telephony integration 文档，可作为第三条路评估。
