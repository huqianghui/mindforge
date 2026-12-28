---
title: "session 字段三层归属与开轮/生成两关分离——Agent 模式下 create_response 从调节器退化为总闸"
id: voice-live-agent-c17
tags:
  - wiki
  - claim
---

### Claim: session 字段三层归属与开轮/生成两关分离——Agent 模式下 create_response 从调节器退化为总闸
- **ID**：voice-live-agent-c17
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-23
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-09-23｜支持｜[[Voice-Live系列06：轮次控制的五道关卡]]｜步骤：Agent 模式下 response.create 带 per-turn instructions 被拒，返回 not supported
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)｜response.create can specify response-specific configuration that overrides session defaults；instructions 原句：could guide the output audio if OpenAI voices are used but may not apply to Azure voices——支持"韵律不归提示词"。Agent 模式拒绝 per-turn instructions 官方未写，本轮未重测
- **复核**：2026-12-28 确认——依据：[Voice Live API reference 2026-04-10](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-04-10)（Agent 模式部分仍以 2026-09-23 实测为准，官方无文档）

> session 字段按控制权归属分三层：检测器参数（`threshold`/`silence_duration_ms`/`end_of_utterance_detection`）归 Speech 层；行为策略开关（`create_response`/`interrupt_response`/`auto_truncate`）归编排层；生成约束归 LLM 层——`turn_detection` 是跨层混合对象（与 [[speech-technology-stack]] 的功能流水线三层是不同切分轴，互为补充）。**开轮与生成是两个独立关卡**：`create_response` 只管要不要开轮、`instructions` 只管轮里说什么；关掉自动开轮后提示词"无处施力"而非"失效"，反向手动发不带约束的 `response.create` 模型照样自由发挥。"谁开轮 × 怎么约束"叉乘出七种使用形态（全自动/应用节拍/受约束轮次〔模型模式独有〕/脚本朗读/旁路生成 `conversation: "none"`/分阶段混合/push-to-talk），判断顺序：谁决定何时答 → 每轮任务是否一样 → 要不要托管知识库工具 → 音频质量与判停精度（正交）。应用节拍副产品=彻底消除 `conversation_already_has_active_response` 撞车；`interim_response` 是 Agent 推理耗时时编排器推的填充语，应用节拍下不出现；`create_response=false` 不影响数据采集（VAD 仍 commit/生成 user item/转写照跑）。Agent 模式拿走 session 级与 per-turn `instructions`（实测报错 "Overriding instructions in response.create is not supported"），保留 item 注入与 interim_response——模型模式"开轮但只说一句确认"的中间档在 Agent 模式不存在；`conversation.item.create` 是两种模式下唯一的内容级操控手段（官方 Agent quickstart 开场白=先塞 system item 再发空 `response.create`；官方原话 response 属性 "later overridable using the response.create event"）；VAD/EOU 参数可预置于 Agent metadata `microsoft.voice-live.configuration`（512 字符分块）。级联（文本）模型下 `modalities: audio` 是假的——音频由 Azure TTS 合成，"让模型小声慢点说"的提示词不可能生效，韵律要调 `voice.rate`/`voice.temperature` Speech 层参数〔文章自标推断，0.7〕；转写主链路（文本模型下 azure-speech 自动开启）/旁路（gpt-realtime 下仅留记录）随模型翻转。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2d34581f
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-09-25→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Voice Live API refer…；新增证据 官方文档/支持｜状态 stale→active｜确认：官方 API 参考写明 response.create 可覆盖会话默认、instructions 在 Azure 音色下可能不作用于发声；Agent 模式拒绝 per-turn instructions 官方无文档，仍以 09-23 实测为准｜校验 a0932ea3
