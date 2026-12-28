---
title: "Speech Out 层的\"声\"与 LLM 层的\"字\"是两套控制面——语速、表现力 / 情绪、发音走 `session.voice` 会话级参数而非逐句 SSML；旋钮不等于生效要靠回显断言；`voice.type` 与模型是硬约束，配错静默失败"
id: speech-technology-stack-c12
tags:
  - wiki
  - claim
---

### Claim: Speech Out 层的"声"与 LLM 层的"字"是两套控制面——语速、表现力 / 情绪、发音走 `session.voice` 会话级参数而非逐句 SSML；旋钮不等于生效要靠回显断言；`voice.type` 与模型是硬约束，配错静默失败
- **ID**：speech-technology-stack-c12
- **关于**：[[speech-technology-stack]]
- **来源**：[[Voice-Live系列09：脚本朗读的机制化]]
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列09：脚本朗读的机制化]]｜步骤：SDK 与 API 参考核对后回显断言实测；voice.type 允许清单取自 Azure 报错原文
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜Azure 标准音色支持 temperature / rate / pitch / volume / style / custom_lexicon_url / custom_text_normalization_url
  - 官方文档｜2026-12-28｜支持｜[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)｜azure-realtime 只接受 azure-realtime-native 音色，反向亦然
- **复核**：2026-12-28 修订——依据：[Voice Live API reference 2026-07-15](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-07-15)

> prompt 只能影响模型生成出来的字；读题走 `pre_generated` 时连字都不是模型生成的，prompt 对"语气"毫无作用。语音层由会话的 `voice` 对象控制（`session.update`）：`name` 选声音（600 多种神经语音，HD 语音更有表现力）、`temperature` 0~1 表现力 / 情绪起伏（HD 语音生效，即 FAQ 里的 voice temperature）、`rate` "0.5"~"1.5" 语速（字符串）、`style` 说话风格、`pitch` / `rate` / `volume`（voice 对象上的平铺字段，取值遵循 SSML prosody 规则，如 `+10%` / `-2st` / `-6dB`，2026-01-01-preview 及之后的 API 参考已列出）、`custom_lexicon_url`（发音词典，格式同 SSML lexicon，"SLA""OKR"这类缩写怎么念——与本页 G2P / Lexicon Claim 的机制同源）、`custom_text_normalization_url`（数字日期读法）。两个限制：**它们是会话级参数不是逐句 SSML**——`pre_generated` 文本是纯文本，文档未声明支持内联 `<speak>` / `<prosody>`，"这题读慢一点"的路径是在两次读题之间 `session.update` 改 voice（切换延迟待 live 验证）；**情绪不能像 SSML `express-as` 逐句指定**，只能靠 `temperature` + `style` + 选一个本身有情绪特征的声音。系列04"输出表现力上限是 Azure TTS（HD Voice / Custom Voice + SSML）"的上限说法不变，但在 Voice Live 会话内触达它的手段是 `voice` 参数。实践教训：管理端的语音温度 / 语速旋钮只被旧的构建器用到、实际会话构建器只传 `name` 与 `type`——"以为在控制，其实那条路径根本没接上"，只有抓 WS 帧断言 `session.updated` 回显的 `voice.temperature` / `voice.rate` 才知道生效没有；接上之后原本"无害"的输入范围（温度 0~2、语速 0.5~2）要重审，超范围会让 `session.update` 被拒、整条语音通道 "Voice unavailable"。**`voice.type` 与模型是硬约束**：`azure-realtime` 只配 `azure-realtime-native`；`gpt-realtime` 配 `openai` / `azure-standard` / `azure-platform` / `azure-custom` / `custom` / `azure-personal` / `avatar-voice-sync`（不含 native）；配错报 `invalid_voice_type`，失败形态是 `rtc.call.error` 回来而 SDP answer / PeerConnection / 出向音频全正常只是永远无回复，排查判据必须用业务信号。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8（`azure-ai-voicelive` SDK 与 API 参考核对；回显断言实测；`voice.type` 允许清单 2026-10-01 实测）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c593a4b5
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-10-02→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Voice Live API refer…；新增证据 官方文档/支持；引文改写｜状态 stale→active｜修订：voice 对象字段（temperature 0~1、rate、style、lexicon、text normalization）与"azure-realtime 只配 native 音色"的硬约束被官方参考证实；但正文把 `prosody` 说成对象、并标"2026-04-10 及之后"，实际是 `pitch` / `rate` / `volume` 平铺在 voice 上，2026-01-01-preview 起就有。｜校验 13d98a40
