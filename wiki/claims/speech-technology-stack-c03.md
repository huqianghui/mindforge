---
title: "VAD barge-in 支持对自然对话体验至关重要"
id: speech-technology-stack-c03
tags:
  - wiki
  - claim
---

### Claim: VAD barge-in 支持对自然对话体验至关重要
- **ID**：speech-technology-stack-c03
- **关于**：[[speech-technology-stack]]、[[voice-activity-detection]]
- **关于关系**：[[voice-activity-detection]] `part-of` [[speech-technology-stack]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[Silero VAD README](https://github.com/snakers4/silero-vad)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Voice-Live系列01：Agent实现架构]]
- **复核**：2026-11-22 确认——依据：[Silero VAD README](https://github.com/snakers4/silero-vad)：JIT 模型约 2MB，30+ ms 音频块单 CPU 线程处理不到 1ms

> 用户说话时打断 Agent 语音输出。Silero VAD（2MB 模型，< 1ms per 32ms audio chunk）实现 IDLE-LISTENING-PROCESSING-SPEAKING 状态机。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→理论与方法；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9cc8096e
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→voice-activity-detection `part-of` spee…｜不变｜边 Claim 归位：论断说明 [[voice-activity-detection]] `part-of` [[speech-technology-stack]]（2026-12-25 用户确认按预判写回）｜校验 9c896a6a
