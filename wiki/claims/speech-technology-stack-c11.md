---
title: "采样率与编解码按方向分——上行为机器听（识别器原生 16 kHz，8 kHz 以内信息足够），下行为人听（TTS 24 kHz 保 8~12 kHz 亮度）；Voice Live 输入默认 24 kHz 是协议继承，级联配置降 16 kHz 省三分之一上行且转写无差异；WS 上行只收 pcm16 / G.711 无 Opus，Opus 48 kHz 只是时钟标签"
id: speech-technology-stack-c11
tags:
  - wiki
  - claim
---

### Claim: 采样率与编解码按方向分——上行为机器听（识别器原生 16 kHz，8 kHz 以内信息足够），下行为人听（TTS 24 kHz 保 8~12 kHz 亮度）；Voice Live 输入默认 24 kHz 是协议继承，级联配置降 16 kHz 省三分之一上行且转写无差异；WS 上行只收 pcm16 / G.711 无 Opus，Opus 48 kHz 只是时钟标签
- **ID**：speech-technology-stack-c11
- **关于**：[[speech-technology-stack]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]（4.5.1，2026-09-30）、[[Voice-Live系列12：数字人弱网表现]]（§四）
- **首次出现**：2026-09-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-09-30｜支持｜[[Voice-Live系列01：Agent实现架构]]｜n=2（16 kHz 降采样 A/B，词错误率 0.0%）
  - 推断｜2026-09-30｜支持｜[[Voice-Live系列12：数字人弱网表现]]
  - 官方文档｜2026-12-28｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)｜输入采样率仅 16000 / 24000，默认 24000，会话中不可改
  - 规范｜2026-12-28｜支持｜[RFC 7587](https://www.rfc-editor.org/rfc/rfc7587)｜Opus 的 rtpmap 时钟恒为 48000
  - 官方文档｜2026-12-28｜限定｜[Voice Live API with WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)｜Voice Live 已提供音频 WebRTC 传输（预览）；sideband 控制下不支持 avatar 配置
- **复核**：2026-12-28 修订——依据：[How to use the Voice Live API](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to)、[RFC 7587](https://www.rfc-editor.org/rfc/rfc7587)、[Voice Live API with WebRTC](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-webrtc)

> 采样率意义由奈奎斯特定理决定（可记录最高频率 = 采样率一半）：8 kHz 电话发闷 / 16 kHz 语音识别行业标准与 Azure 语音默认 / 24 kHz 当前上行与 Azure 合成输出率 / 44.1 kHz CD。人声元音与音高在 1 kHz 以下，区分 s / f / sh / th 的关键信息在 8 kHz 以内，8 kHz 以上基本只剩"空气感"——对音乐有用、对认字没用。**Voice Live 输入默认 24 kHz 是 Realtime 协议继承**（`pcm16` 在协议里定义上就是 24 kHz，输入输出同一枚举）而非语音工程选择；级联配置下 24 kHz 上行到 Azure 就被降到 16 kHz 送进识别器，多传的那段 Azure 自己丢掉；`input_audio_sampling_rate` 只接受 16000 / 24000，默认值照顾协议兼容、开关留给知道自己在做什么的人。降到 16 kHz：原始 384→256 kbps、含 base64 与 JSON 封装实测 540~680→约 360~450 kbps；不受影响的有转写准确率（识别器本来就是 16 kHz 管线）、VAD 与断句、服务端降噪与回声消除（16 kHz 是这些模块的标准工作率）、数字人声音（下行另一条路）；顺带少一次重采样（浏览器麦克风原生多为 48 kHz）。**两边必须同时改**（`getUserMedia` 约束 + 采集 `AudioContext` + 后端 `input_audio_sampling_rate: 16000`，只改一边声音变调变速转写直接废），播放侧 24 kHz 不动，会话中途不可改；A/B 实测两档词错误率均 0.0%、整句逐字一致。**为什么只降采样不压缩**：WebSocket 本身与压缩无关，限制在应用层协议——Voice Live 的 WS 事件协议只收 `pcm16` / `g711_ulaw` / `g711_alaw`，没有 Opus（Opus 只在 WebRTC 音频轨里；Voice Live 现已提供音频 WebRTC 传输（预览，官方文档注明 sideband 控制下暂不支持 avatar 配置），数字人的音视频仍走自己的 `session.avatar.connect` WebRTC 连接）；G.711 是 8 kHz 窄带 8 位压扩 64 kbps 电话音质，识别准确率有可感知下降；`input_audio_buffer.append` 只收 base64 字符串，任何格式都再付 33% 编码开销。四种上行格式代价：pcm16@24k 384 / 512 kbps（协议默认，高频被丢弃）、pcm16@16k 256 / 341（识别器原生带宽理论无损）、G.711 64 / 85（上行极窄的最后一档）、Opus 24~32（WS 不支持）。**下行方向相反**：avatar 连接里的音频是 WebRTC 音频轨、强制 Opus（压缩后大小由码率决定而非采样率，24~32 kbps 已远超电话清晰度）；RFC 7587 规定 Opus 在 RTP / SDP 里永远写 48000，内部按内容自动选带宽档（NB / WB / SWB / FB），Azure TTS 24 kHz 源进 Opus 最多用到超宽带档——"Opus 48 kHz"与"该不该用 16 kHz"不是同一个问题；下行是给人听的，人耳对 8~12 kHz 敏感、那段决定合成语音是否发闷，这是微软把 TTS 定在 24 kHz 的原因，"24 降 16"只改上行 PCM 那条。真正值得质疑的是下行协商成立体声约 130 kbps（人头是单声道源，没有信息增益只让码率翻倍）。下行走 WS 的兜底会话里 `output_audio_format` 有 `pcm16_16000hz` / `pcm16_8000hz` 变体，可把 384 压到 256 / 128 kbps，代价是人耳可感的音质下降。原生音频模型（`gpt-realtime` 一支）在 24 kHz 上训练，换到它时输入降 16 kHz 的结论要重新评估。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.8（官方文档核对 + 16 kHz A/B 实测词错误率 0.0%）→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 409a4f63
- 2026-12-28 16:11｜/revalidate｜最近更新 2026-10-02→2026-12-28；复核 （无）→2026-12-28 修订——依据：[How to use the Voice…；新增证据 官方文档/支持、规范/支持、官方文档/限定；引文改写｜状态 stale→active｜修订：输入采样率只收 16000/24000（默认 24000）、WS 输入格式只有 pcm16 / G.711、输出 pcm16_16000hz / 8000hz 变体、Opus 时钟标签恒 48000 全部被官方文档与 RFC 证实；需更新的是"WebRTC 模式目前不支持 avatar"一句——Voice Live 现已有文档化的音频 WebRTC 传输（预览）。｜校验 79bdc93f
