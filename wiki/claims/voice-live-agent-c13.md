---
title: "四种语音要求各有专属控制面——提示词表达表演意图、语音接口生成声音、声音自带的时间数据驱动嘴型"
id: voice-live-agent-c13
tags:
  - wiki
  - claim
---

### Claim: 四种语音要求各有专属控制面——提示词表达表演意图、语音接口生成声音、声音自带的时间数据驱动嘴型
- **ID**：voice-live-agent-c13
- **关于**：[[voice-live-agent]]
- **来源**：[[Blender系列04：人物面试动画实战]]
- **首次出现**：2026-09-07
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-09-07｜支持｜[[Blender系列04：人物面试动画实战]]
  - 官方文档｜2026-09-07｜支持｜[Azure Speech：Get facial position with viseme](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)｜方案未实跑接入
  - 官方文档｜2026-09-07｜支持｜[OpenAI Create speech 接口](https://developers.openai.com/api/reference/resources/audio/subresources/speech/methods/create)
  - 官方文档｜2026-12-28｜支持｜[OpenAI Deprecations](https://developers.openai.com/api/docs/deprecations)｜gpt-4o-mini-tts 三个版本与 tts-1 / tts-1-hd 于 2026-10-01 宣布弃用、2027-01-06 下线，替代 gpt-realtime-2.1-mini
  - 官方文档｜2026-12-28｜支持｜[OpenAI Create speech](https://developers.openai.com/api/reference/resources/audio/subresources/speech/methods/create)｜原句：Returns the audio file content, or a stream of audio events；for new integrations, migrate to gpt-realtime-2.1-mini through the Realtime API
  - 官方文档｜2026-12-28｜支持｜[Azure Speech：Get facial position with viseme](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)｜原句：Each frame (in 60 FPS) contains an array of 55 facial positions；Audio offset 以 ticks（100 nanoseconds）计
- **复核**：2026-12-28 修订——依据：[OpenAI Deprecations](https://developers.openai.com/api/docs/deprecations)、[OpenAI Create speech](https://developers.openai.com/api/reference/resources/audio/subresources/speech/methods/create)、[Azure Speech：Get facial position with viseme](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)

> 语音驱动动画时四种容易混淆的要求各有专属控制面：**发音正确**（人名/多音字）靠发音词典、phoneme/say-as/sub；**声调正确**靠音素/拼音声调标记（Azure SAPI 记法如 `lin 2 yue 4`）；**韵律自然**靠声音选择、自然语言 instructions 或 SSML prosody/style/break；**口型对应**靠与最终音频对应的 viseme/面部系数或强制对齐——**"请让嘴型同步"这句提示词本身不会产生毫秒级时间表**，提高整句 pitch 也不会纠正读错的声调。两条 API 路线的分界：OpenAI 一侧用自然语言 instructions 控制口音情绪语速，但不给 phoneme / viseme 时间轴——Speech 接口只返回音频文件或音频事件流，原来举例的 `gpt-4o-mini-tts` 已宣布 2027-01-06 下线，官方让新接入改走 realtime 模型（`gpt-realtime-2.1-mini`）；在 Voice Live 里，viseme / blendshapes 只随 Azure 音色输出（API 参考的 animation 示例配的是 azure-custom 音色，另见本页"S2S 与混合式的真开关是 voice 配置字段"一条）（2026-12-28 复核改写）；Azure Speech `zh-CN` 支持 Viseme ID + **55 项面部系数按 60 FPS 输出**（进 24 fps 渲染端要做时间换算），事件时间用 100 纳秒 tick，**不能用网络回调到达时间当动画时间**（事件在音频数据可用时触发，可能远早于播放）。配套六条同步工程规则：一次合成是一个完整版本（台词/参数/WAV/事件/音频 SHA-256 一起存档）、锁定声音之后再定嘴型、音频剪辑与事件用同一时间映射、区分片段起点和发声起点、统一视频时间基准、最终合成后再查偏移。这是"数字人=viseme 时间轴"Claim 的直接工程续证——viseme 不只驱动云端视频合成，同样可驱动本地渲染载体（Blender 形态键、three.js blendshape），前提是渲染端有对应控制面（"把 55 项数值塞进 3 个形态键不叫精细同步"）。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.8（OpenAI/Azure Speech 官方文档核对，方案未实跑接入）→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 30a1e255
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-09-12→2026-12-28；复核 （无）→2026-12-28 修订——依据：[OpenAI Deprecations]…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜状态 stale→active｜修订：OpenAI 例子里的 gpt-4o-mini-tts 已宣布弃用、2027-01-06 下线，例子改为 realtime 路线；Speech 接口只返回音频、Azure viseme 55 项 60 FPS 与 100 ns tick 仍成立｜校验 666d5c4f
