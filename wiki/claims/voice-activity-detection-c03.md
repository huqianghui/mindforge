---
title: "Silero VAD 实现轻量级高效 VAD"
id: voice-activity-detection-c03
tags:
  - wiki
  - claim
---

### Claim: Silero VAD 实现轻量级高效 VAD
- **ID**：voice-activity-detection-c03
- **关于**：[[voice-activity-detection]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-22
- **最近核实**：2026-11-22
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-22｜支持｜[Silero VAD README](https://github.com/snakers4/silero-vad)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[Voice-Live系列01：Agent实现架构]]
- **复核**：2026-11-22 确认——依据：[Silero VAD README](https://github.com/snakers4/silero-vad)：JIT 模型约 2MB，30+ ms 音频块单 CPU 线程处理不到 1ms，MIT 许可

> 2MB 模型，< 1ms per 32ms audio chunk，实现 IDLE-LISTENING-PROCESSING-SPEAKING 状态机，支持 barge-in。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 65a6ce93
