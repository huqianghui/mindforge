---
title: "对话轮次延迟的首个生产实测分解——VAD 静音判定窗是每轮最大单项，话轮判停是决策参数而非技术延迟"
id: turn-taking-c04
tags:
  - wiki
  - claim
---

### Claim: 对话轮次延迟的首个生产实测分解——VAD 静音判定窗是每轮最大单项，话轮判停是决策参数而非技术延迟
- **ID**：turn-taking-c04
- **关于**：[[turn-taking]]、[[voice-activity-detection]]
- **关于关系**：[[voice-activity-detection]] `extends` [[turn-taking]]
- **来源**：[[Voice-Live系列03：数字人出场延迟优化]]
- **首次出现**：2026-09-15
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-15｜支持｜[[Voice-Live系列03：数字人出场延迟优化]]｜n=24（生产 5 session×3 语音轮 + 直连对照 3 session×3 轮，零失败；WS 脚本按 100ms 块实时推流）
  - 官方文档｜2026-11-29｜支持｜[Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview)
- **复核**：2026-11-29 确认——依据：[[Voice-Live系列03：数字人出场延迟优化]] 10-01 补测逐轮三轮首音频 1071/1069/1067 ms 不退化，与本条"多轮稳定"一致、分段数字未被后续文章推翻；产品侧 [Voice Live API Reference 2026-06-01-preview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-api-reference-2026-06-01-preview) 仍提供 semantic VAD 与 end-of-utterance 判停配置，判停窗仍是可调参数

> Azure Voice Live 生产实测把"说完话→听到回复"切成分段中位：**semantic VAD 判停 ~0.86s + 转写终稿 ~0.2s + LLM 首 token ~0.2s + TTS 首块音频 ~0.2s ≈ 1.5s**（直连对照 1.39~1.59s）。最大单项是 VAD 的静音判定窗——它**不是技术延迟而是话轮决策参数**：可调收紧换响应速度，代价是把用户停顿误判为"说完"的风险上升。这正是"Turn-Taking≠端点检测"的生产实证：对话节奏的第一杠杆在话轮判停策略层，不在 STT/LLM/TTS 管线层——文本轮（跳过 VAD+STT）首文本 0.51s/首音频 0.63s 是管线净成本下界，语音轮与文本轮的差值几乎全部是话轮判停+转写成本。多轮稳定性：同 session 轮 1/2/3 各阶段中位几乎重合（上下文增长不影响首 token）、两组 24 个语音轮零失败方差极小——话轮管线本身相当稳定，与出场链路的长尾异常形成对照。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.8（生产 5 session×3 语音轮 + 直连对照 3 session×3 轮，24 轮零失败；WS 协议层脚本以 100ms 块实时节奏推流模拟真实麦克风）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a71ac76a
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→voice-activity-detection `extends` turn…｜不变｜边 Claim 归位：论断说明 [[voice-activity-detection]] `extends` [[turn-taking]]（2026-12-25 用户确认按预判写回）｜校验 a00d3437
