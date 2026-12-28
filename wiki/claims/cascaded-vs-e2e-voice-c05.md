---
title: "\"配置级切换\"的另一面是宿主不可拆——Voice Live 会话必须配模型，模型是会话宿主（VAD / STT / TTS / avatar 都挂在模型会话上）；嘴型会话里它一句不生成只当宿主与保险丝；彻底不配模型要换成 Speech 服务的实时 TTS avatar 并自建 VAD / STT，即退回自建级联流水线"
id: cascaded-vs-e2e-voice-c05
tags:
  - wiki
  - claim
---

### Claim: "配置级切换"的另一面是宿主不可拆——Voice Live 会话必须配模型，模型是会话宿主（VAD / STT / TTS / avatar 都挂在模型会话上）；嘴型会话里它一句不生成只当宿主与保险丝；彻底不配模型要换成 Speech 服务的实时 TTS avatar 并自建 VAD / STT，即退回自建级联流水线
- **ID**：cascaded-vs-e2e-voice-c05
- **关于**：[[cascaded-vs-e2e-voice]]
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]（第四节）
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列09：脚本朗读的机制化]]
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜连接必须指定 model 或 agent；pre_generated 绕过模型文本生成
  - 官方文档｜2026-12-28｜支持｜[Real-time synthesis for text to speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/real-time-synthesis-avatar)｜Speech 实时数字人经 WebRTC 下发，是独立于 Voice Live 的路径
- **复核**：2026-12-28 确认——依据：[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)、[Real-time synthesis for text to speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/real-time-synthesis-avatar)

> 本决策 07-21 Claim 说 Voice Live 把级联与端到端统一在同一 API 后、切换成本降到配置级；系列09 补上这枚硬币的另一面：**会话身份就是"一个模型 + 一组语音能力"**，建连 URL 必须带 `model=<区域原生模型>`（swedencentral 上如 gpt-5-mini / gpt-4o / gpt-4.1-mini，自己部署的 deployment 名不算——"region 可用性才是真分水岭"在模型字段上的另一面）或 `agent_name`，没有"纯 TTS 会话"这种类型。所以即使应用一次都不让模型"想"（读题全走 `pre_generated`），会话也要有个模型坐在那里——它是会话的**宿主**，不是应用在用的功能。在嘴型会话里它只剩三件事：当宿主（承载 VAD / STT / TTS / avatar）、当保险丝（reader prompt 作 system item 注入，万一哪条代码路径误发裸 `response.create` 也按"只读稿、不追问"行事）、真正用到它的只剩编辑器 Playground。对照系列06 控制权矩阵"应用开轮 + 应用给现成文本"这一行会话内模型价值为零的判断没变，变的是"零价值但拆不掉"的原因：不是"文本必须经它复述"，而是"会话必须有个宿主"。**想彻底不配模型，可以，但换产品**：Azure Speech 服务的实时 TTS avatar（Speech SDK avatar synthesis，WebRTC 出音视频）是纯 TTS 加数字人、不涉及任何 LLM，代价是听（STT + VAD）要自己另接 Speech 的识别服务、轮次管理自己写——这就回到了系列01 的级联流水线，dialog manager、句子缓冲、打断都要自己拼；一条连接变多条，延迟与状态同步自理；已踩平的 Voice Live 坑（首读被 avatar 握手切掉、cancel-then-speak、重连状态）要在新管线上重来一遍。对"题库驱动 + 需要听候选人 + 偶尔 judge 出声"的场景，留在 Voice Live、把模型当宿主更省：读题走 TTS、模型输入成本归零、架构不变；系列06 7.3"省掉模型这 0.6 s 不值这个改动"的账不用算了——推理开销已被 `pre_generated` 省掉且不用换产品。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4848894c
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-10-02→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Voice Live API refer…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：API 参考仍写明连接必须带 `model` 或 agent 参数；Speech 数字人实时合成仍是独立的 WebRTC 产品，不含 LLM 与听的链路。"VAD/STT/TTS/avatar 都挂在模型会话上"是作者对机制的推断，文档没有这样表述。｜校验 2f26a8c7
