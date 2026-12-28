---
title: "打断（barge-in）在「音频走 WebSocket PCM」下行上服务端无可截断对象——Azure 在不到 1 秒内灌完整段音频并立刻 `completed`，`interrupt_response` / `auto_truncate` 空转，截断只能由客户端播放队列决定"
id: turn-taking-c08
tags:
  - wiki
  - claim
---

### Claim: 打断（barge-in）在「音频走 WebSocket PCM」下行上服务端无可截断对象——Azure 在不到 1 秒内灌完整段音频并立刻 `completed`，`interrupt_response` / `auto_truncate` 空转，截断只能由客户端播放队列决定
- **ID**：turn-taking-c08
- **关于**：[[turn-taking]]
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]（2026-10-03 实测更正）
- **首次出现**：2026-10-03
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-03｜支持｜[[Voice-Live系列06：轮次控制的五道关卡]]｜n=1；步骤：合成 WAV 让候选人声音精确落在读题中途，WS PCM 下行上 interrupt_response 空转
  - 推断｜2026-10-03｜限定｜作者判断｜只对 WS PCM 下行成立，数字人 WebRTC 音轨未测
  - 官方文档｜2026-12-28｜支持｜[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)｜官方客户端在 speech_started 时跳过客户端已排队的播放音频
  - 官方文档｜2026-12-28｜限定｜[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)｜output_audio_buffer.clear 仅 avatar 模式支持，服务端有待播队列的是数字人路径
- **复核**：2026-12-28 确认——依据：[Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration)、[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)

> 实测时序：`response.done status=completed` 后 10 ms 候选人开口触发 `speech_started`，随后连续说 5.1 秒 Azure 没有任何事件。根因是**投递与播放的时间尺度不同**——Azure 在 783 ms 内投递了 4275 ms 的音频，候选人开口时服务端眼里早已没有"正在进行的 response"，要截断的内容全在**客户端播放队列**里，服务端碰不到。所以「取消正在播的 response」这一判起动作在 WS PCM 路上不成立。限定范围：数字人在场时音频走 WebRTC 音轨、RTP 由 Azure 持续推送可随时停，机制不同；官方 Reference 注明 `output_audio_buffer.clear` 目前只在 avatar 模式支持（清除服务端已排队的音频与视频），说明这条路上服务端确有可截断的队列，本条结论在那条路上不一定成立，仍未实测（有形象时不发 `response.audio.delta`，实验做不出来）。产品侧后果是「候选人插话要不要掐掉已排队音频」变成纯客户端决定，该项目选择不掐（重叠最多约 4 秒，听两个声音比漏半道题可接受）。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/限定｜等级 （无）→已验证；置信度 0.7（单项目实测，合成 WAV 精确落在读题中途；仅对 WS PCM 下行成立，数字人 WebRTC 音轨未测）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 da38862f
- 2026-12-28 16:04｜/revalidate｜最近更新 2026-10-04→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 确认——依据：[Use Voice Live with …；新增证据 官方文档/支持、官方文档/限定；引文改写｜状态 stale→active｜确认：本人实测（n=1）无新证据推翻；官方文档与之方向一致——官方客户端示例要求收到 speech_started 就"Skip any queued playback audio"（队列在客户端）；官方 `output_audio_buffer.clear` 只在 avatar 模式支持，说明服务端持有待播队列的路径恰是数字人路径，印证"数字人 WebRTC 路径机制不同、原结论在那条路上未必成立"的限定。｜校验 85aa5cd1
