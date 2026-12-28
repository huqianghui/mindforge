---
title: "麦克风上行是自伤源——PCM16 24 kHz 加 base64 加 JSON 封装实测 540~680 kbps，在 300 kbps 上行下把自己的 SDP 挤死；降 16 kHz 约 400 kbps 直接消除，A/B 词错误率均 0.0%；UDP 被封则 WebRTC 下发无画无声，兜底改为 avatar 经 WebSocket 下发或放弃 avatar"
id: weak-network-adaptive-degradation-c06
tags:
  - wiki
  - claim
---

### Claim: 麦克风上行是自伤源——PCM16 24 kHz 加 base64 加 JSON 封装实测 540~680 kbps，在 300 kbps 上行下把自己的 SDP 挤死；降 16 kHz 约 400 kbps 直接消除，A/B 词错误率均 0.0%；UDP 被封则 WebRTC 下发无画无声，兜底改为 avatar 经 WebSocket 下发或放弃 avatar
- **ID**：weak-network-adaptive-degradation-c06
- **关于**：[[weak-network-adaptive-degradation]]
- **来源**：[[Voice-Live系列12：数字人弱网表现]]、[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-09-30
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列12：数字人弱网表现]]｜步骤：限速下对比麦克风上行码率与下行受损
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列01：Agent实现架构]]
- **限定**：[[realtime-protocol-selection-c12]] — avatar 可设 `output_protocol: websocket` 经 WS 下发，UDP 不可用时数字人仍能保留（2026-10-16 更正，2026-12-28 标题同步，原为冲突 #16）

> 上行限到 300 kbps（无丢包）两轮均失败：能建起会话的那轮 ICE 收集从平时 1 秒拖到 4.3 秒，`session.avatar.connect` 发出后 SDP 应答等不到，30 秒超时——不是网络慢，是麦克风流把上行占满，携带数 KB SDP 的事件排在几百个音频帧后面发不出去，这是自伤不是环境限制。16 kHz 落地：前后端各一处常量，后端把生效采样率回显在连接确认事件里供前端比对防两边漂移；用同一段录音做假麦克风在 24 与 16 kHz 会话下各转写一遍，词错误率都是 0.0%、整句逐字一致（假麦克风 WAV 是 48 kHz 是文件采样率不是会话参数，`input_audio_sampling_rate` 只有 16000 / 24000 两档）。上行独立于形态，A 到 E 任何一级都一律 16 kHz。UDP 封锁：Chromium 策略禁用非代理 UDP 后 avatar 连接 60 秒内从未 connected；avatar 模式下 WS 上不发 `response.audio.delta`，所以准确描述是"用户能被听到和转写，数字人既无画面也无声音"，兜底是重建不带 avatar 的会话让 PCM 走 WebSocket（P4），交付手册同时写明放行 UDP 3478。

> **2026-10-16 更正**（[[Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析]]）：标题里"兜底只能放弃 avatar"已不成立——avatar `output_protocol: websocket` 实测把音视频合成一路分片 MP4 经 WS 下发、无 ICE，UDP 不可用时数字人也能保留；代价是 TCP 队头阻塞、约多 30% 流量、前端改 MSE，且没有 WebRTC 的抖动缓冲 / NACK / FEC / 码率自适应，弱网表现需重测。"UDP 被封则无画无声"对 WebRTC 下发仍成立。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.85→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1edde518
- 2026-12-28 10:05｜人工（用户裁决，Claude Code 执行）｜论断 麦克风上行是自伤源——PCM16 24 kHz 加 base64 加 JSON…→麦克风上行是自伤源——PCM16 24 kHz 加 base64 加 JSON…；最近更新 2026-10-02→2026-12-28；新增关系 限定 realtime-protocol-selection-c12｜不变｜冲突 #16 裁决（2026-12-28）：标题末句按 2026-10-16 更正改写，与 realtime-protocol-selection-c12、voice-live-agent-c20 一致｜校验 9276e029
