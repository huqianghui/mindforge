---
title: "Agent 的价值=交给它的内容决定权；重复回应=开轮关卡放行次数，与提示词无关——转写指纹排查法与 response.created 验证标准"
id: voice-live-agent-c18
tags:
  - wiki
  - claim
---

### Claim: Agent 的价值=交给它的内容决定权；重复回应=开轮关卡放行次数，与提示词无关——转写指纹排查法与 response.created 验证标准
- **ID**：voice-live-agent-c18
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列07：重复致谢排查]]、[[Voice-Live系列08：应答门控]]、[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-09-24｜支持｜[[Voice-Live系列07：重复致谢排查]]｜步骤：转写指纹排查重复回应，定位到开轮关卡放行次数
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列08：应答门控]]
  - 推断｜2026-09-24｜支持｜[[Voice-Live系列06：轮次控制的五道关卡]]
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜原句：the server generates an audio response for the predefined text, bypassing model inference for text generation. The message is added to the conversation context history
  - 官方文档｜2026-12-28｜支持｜[Add proactive messages to a Voice Live agent](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-proactive-messages)｜pre-generated assistant message 列为第一种主动消息做法：Synthesized by TTS、Under full developer control
- **复核**：2026-12-28 确认——依据：[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)、[Add proactive messages to a Voice Live agent](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-proactive-messages)

> "谁开轮 × 谁给内容"2×2 控制权矩阵：external API 与 bank linear 两种 persona 同在"应用开轮 + 现成文本逐字读"行——Agent 价值为零且 Agent 模式是负资产（丢 per-turn `instructions`/多一圈 Foundry runtime/无 `interim_response`），应走 `?model=` + 最小模型（生产 external-brain persona 用 gpt-4.1-mini 即此用法）；**传声筒也绕不开模型**——Voice Live 没有"说这句话"事件，文本进 TTS 的唯一入口是 response、response 的唯一入口是模型（`?model=`/`?agent_id=` 必选其一）；response 档是串行两段不是并列选项：门控链 VAD→EOU→LLM judge→两段式提交归应用侧、与 model/agent 无关，开轮后"说什么"才轮到二选一。VL07 生产实证：**重复回应=开轮关卡放行次数**——三个开轮来源要分别关（VAD 判停走 `create_response`；前端"我答完了"补发的裸 `response.create` 不走 VAD 也不受 `create_response` 管；无噪音也能三次：中途停顿/说完停下/按钮补发，噪音与回声只是放大器）。转写指纹排查法：每个 `response.created` 向前配对最近 user item 的转写——空=噪音 / 半句=停顿 / 复述自己的话=回声；级联模型下先开轮再等转写（`response.create` 在 `speech_stopped` 时即发），读日志按此顺序。十三步完整流程三段归属：门控段全在应用侧与挂不挂 Agent 无关 / 开轮生成段仅推理是 persona 定义生效处 / 播出段；两个易漏点：judge 异步竞态复查（放行瞬间用户又开口则丢弃）、`acked` 只翻一次。验证标准：`response.created` 次数严格等于门控放行次数（面试场景=读题次数），多出的每一个都能用指纹表分类。
>
> 2026-10-02 修正（Voice Live 系列09）："传声筒也绕不开模型"只对了前半句——response 确实是文本进 TTS 的唯一入口，但 `response.create` 可带 `pre_generated_assistant_message`，服务端对给定文本直接合成音频、跳过模型推理（`input_tokens: 0`），所以 response 不一定调模型。本条"Agent 价值为零 / 应走 `?model=` + 最小模型"的结论不受影响且被坐实：模型在嘴型会话里只当会话宿主与保险丝，详见下方脚本朗读机制化 Claim。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.85→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ffae0e3f
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-10-02→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Voice Live API refer…；新增证据 官方文档/支持、官方文档/支持｜状态 stale→active｜确认：pre_generated_assistant_message 跳过模型推理、写进对话历史由最新 API 参考与主动消息指南确认，坐实 10-02 修正；开轮关卡与指纹排查是生产实测，产品侧无矛盾变化｜校验 46c19f9a
