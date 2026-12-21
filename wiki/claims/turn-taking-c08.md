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
- **最近更新**：2026-10-04
- **置信度**：0.7（单项目实测，合成 WAV 精确落在读题中途；仅对 WS PCM 下行成立，数字人 WebRTC 音轨未测）
- **状态**：active

> 实测时序：`response.done status=completed` 后 10 ms 候选人开口触发 `speech_started`，随后连续说 5.1 秒 Azure 没有任何事件。根因是**投递与播放的时间尺度不同**——Azure 在 783 ms 内投递了 4275 ms 的音频，候选人开口时服务端眼里早已没有"正在进行的 response"，要截断的内容全在**客户端播放队列**里，服务端碰不到。所以「取消正在播的 response」这一判起动作在 WS PCM 路上不成立。限定范围：数字人在场时音频走 WebRTC 音轨、RTP 由 Azure 持续推送可随时停，机制不同，原结论在那条路上很可能成立但未测（有形象时不发 `response.audio.delta`，实验做不出来）。产品侧后果是「候选人插话要不要掐掉已排队音频」变成纯客户端决定，该项目选择不掐（重叠最多约 4 秒，听两个声音比漏半道题可接受）。
