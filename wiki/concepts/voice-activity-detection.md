---
title: "Voice Activity Detection"
created: "2026-04-11"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - speech
  - voice
  - vad
aliases:
  - "VAD"
  - "语音活动检测"
related:
  - "[[cascaded-pipeline]]"
  - "[[speech-technology-stack]]"
  - "[[turn-taking]]"
  - "[[voice-live-agent]]"
  - "[[end-of-turn-detection]]"
---

# Voice Activity Detection

## 摘要

Voice Activity Detection（VAD）是实时语音交互中判断用户是否在说话的关键技术。现代实现分为两类：传统的 Server VAD（基于静音检测）和新一代 Semantic VAD（基于语义分类器）。深度学习 VAD 进一步分化为三条路径：Personal VAD（说话人条件化，13 万参数）、CNN+Attention VAD（时频双重注意力）、NAS-VAD（神经架构搜索，151K 参数，AUC 0.982）。Semantic VAD 本质只做 end-of-turn 检测，不等于打断能力——完整的 Voice Agent 打断需要 6 个组件协同。

## Claims

### Claim: OpenAI 提供两种 VAD 模式——Server VAD（静音检测）和 Semantic VAD（语义分类器）
- **ID**：voice-activity-detection-c01
- **来源**：[[2026-04-11-周六]]、[[2026-04-12-周日]]
- **首次出现**：2026-04-11
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：依据：OpenAI VAD 文档 https://developers.openai.com/api/docs/guides/realtime-vad ：server_vad 与 semantic_vad 两种；eagerness 取 low/medium/high/auto；Azure 对应 azure_semantic_vad 见 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-how-to

> OpenAI Realtime API 提供两种 VAD 模式：Server VAD 基于静音检测，可调参数包括 threshold、prefix_padding、silence_duration；Semantic VAD 使用语义分类器，通过 eagerness 参数控制打断灵敏度。参考：OpenAI Realtime VAD Guide。Azure 也有对应的 Semantic VAD vs Basic Server VAD。

### Claim: 基础能量 VAD 无法区分思考停顿和说完了
- **ID**：voice-activity-detection-c02
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：语义 VAD 解决思考停顿

> 500ms 静音触发 false end-of-turn，但用户可能只是在思考。Semantic VAD 通过语义分类器解决此问题。

### Claim: Silero VAD 实现轻量级高效 VAD
- **ID**：voice-activity-detection-c03
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-22
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-22 确认——依据：[Silero VAD README](https://github.com/snakers4/silero-vad)：JIT 模型约 2MB，30+ ms 音频块单 CPU 线程处理不到 1ms，MIT 许可

> 2MB 模型，< 1ms per 32ms audio chunk，实现 IDLE-LISTENING-PROCESSING-SPEAKING 状态机，支持 barge-in。

### Claim: 深度学习 VAD 分化为三条路径——Personal VAD / CNN+Attention / NAS-VAD
- **ID**：voice-activity-detection-c04
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-04-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Personal VAD NAS-VAD 论文；论文数字不随产品变化

> Personal VAD（说话人条件化，约 13 万参数，三分类：非语音/目标/非目标）；CNN+Attention VAD（时频双重注意力，约 15 万参数即超越更大 CNN）；NAS-VAD（神经架构搜索，151K 参数，AUC 0.982，跨数据集泛化性强）。三者与云端 Semantic VAD 不是竞争关系而是互补的不同层次——声学 VAD 捕获语音帧，语义 VAD 调优切分时机。

### Claim: OpenAI semantic_vad 只做 end-of-turn 检测，不等于打断能力（范围限定：指 OpenAI 模型内置 semantic_vad）
- **ID**：voice-activity-detection-c05
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> Semantic VAD 本质只判断"用户这一轮说话什么时候结束"，不决定"要不要打断 AI"。打断 = VAD 事件（speech_started）+ Interrupt Controller + 流式 TTS 控制。eagerness 参数只调 end-of-turn 阈值，不控制打断行为。
>
> 2026-09-25 范围限定（Voice Live 系列08）：本条对象是 **OpenAI `semantic_vad`**（模型内置、仅 gpt-realtime），成立；Azure `azure_semantic_vad` 是另一回事——官方定义为"噪音下更稳健的起止检测"，完整性判断（EOU）是另配的 `end_of_utterance_detection` 子对象，见对照 Claim 与 [[end-of-turn-detection]]。

### Claim: 完整 Voice Agent 打断需要 6 个必要组件协同
- **ID**：voice-activity-detection-c06
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-04-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：Interrupt Controller Backchannel；系列06/08 为后续篇无矛盾

> 6 个组件：Interrupt Controller（判断是否应打断）、Streaming ASR（实时转写区分意图）、Backchannel Filter（过滤"嗯/ok"等非打断信号）、可中断 TTS 流（mid-stream 停止）、Turn State Machine（IDLE→LISTENING→THINKING→SPEAKING→INTERRUPTED）、Latency 控制（ASR+网络+TTS 缓冲综合管理）。仅靠 Realtime API + Semantic VAD 不足以实现自然对话打断。

### Claim: VAD 与关键词唤醒（KWS）是互补不可替代的两种技术
- **ID**：voice-activity-detection-c07
- **来源**：[[2026-04-27-噪声环境下的VAD与语义端点检测|VAD 技术全景——从噪声环境论文到工业级语义端点检测]]
- **首次出现**：2026-04-27
- **最近更新**：2026-04-30
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：VAD KWS 互补

> VAD 检测"有无人声"（逐帧二值），KWS 检测"是否说了特定词"（事件触发）。VAD 无法替代 KWS——只用 VAD 会导致任何环境对话触发系统，功耗爆炸和隐私泄露。典型语音助手流水线：KWS（超低功耗 DSP 持续监听）→ VAD + ASR（主 CPU 激活后）→ Semantic VAD（云端判断说完没）。

### Claim: 同名"semantic VAD"两家语义不同——Azure azure_semantic_vad 管起止检测的噪音鲁棒性，EOU 另配；打断是编排层策略开关，与判停/开轮正交
- **ID**：voice-activity-detection-c08
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]、[[Voice-Live系列07：重复致谢排查]]、[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-23
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> Voice Live 实际有三种 VAD 归属两层：OpenAI `semantic_vad`（模型内置、仅 gpt-realtime、`eagerness`）与 Azure `azure_semantic_vad(_multilingual)`（Azure Speech 层、全模型可用）名似层异；只开 `azure_semantic_vad` 不配 EOU 块，停顿仍按 `silence_duration_ms` 一刀切。打断与开轮相互独立：`interrupt_response` 与 `create_response` 是两个正交的编排层开关——不需要为"应用全权控制开轮"关掉整个 VAD。反向实例（VL07 生产复现）：`interrupt_response=true` 下任何被判为语音的声音（含数字人回声）都会打断播报并开新一段用户发言、再触发一次开轮——"完整打断需 6 组件协同"的反向印证：打断链路每一环都可能被噪音/回声劫持，数字人场景需 Live-Reference AEC 治源头。

## 冲突与演进

- 2026-04-30：VAD 论文深入分析后，摘要扩展为涵盖深度学习三条路径和 Semantic VAD ≠ 打断能力的关键区分。原有 Claims 仍有效，新 Claims 补充了更细粒度的技术路径和系统级打断机制。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 1、长效 4、待定 1
- 2026-11-22：loop-revalidate（Loop⑥）复核——确认 1

## 关联概念

- [[end-of-turn-detection]] — `produces` VAD 判停信号是 EOU 完整性判断的触发输入（VAD 判"声音停了"，EOU 判"话说完了"）

- [[voice-live-agent]] — `part-of` Voice Live Agent 依赖 VAD 实现语音交互
- [[speech-technology-stack]] — `part-of` VAD 是 Speech 技术栈的基础组件
- [[turn-taking]] — `extends` Semantic VAD 本质是 Turn-Taking Policy 的接口，打断需要完整 Turn State Machine
- [[cascaded-pipeline]] — `part-of` VAD 是级联流水线的第一个模块（KWS → VAD → ASR → LLM → TTS）

## 来源日记

- [[2026-04-11-周六]] — Speech 相关技术调研中的 VAD 部分
- [[2026-04-12-周日]] — 追踪任务延续
- [[2026-04-27-周一]] — VAD 论文精读，深度学习 VAD 三条路径、Semantic VAD ≠ 打断、KWS vs VAD
