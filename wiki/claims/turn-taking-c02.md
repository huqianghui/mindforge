---
title: "半双工范式下 Turn-Taking 是语音 Agent 的核心难题"
id: turn-taking-c02
tags:
  - wiki
  - claim
---

### Claim: 半双工范式下 Turn-Taking 是语音 Agent 的核心难题
- **ID**：turn-taking-c02
- **关于**：[[turn-taking]]
- **来源**：[[Speech技术全景]]
- **首次出现**：2026-04-11
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：依据：Azure/VoiceLive/Voice-Live系列04：GPT-Live-1对数字人方案的影响.md 第 76 行：全双工 GPT-Live-1 使“轮次”概念消失

> **现行结论（2026-11-07 修订）**：半双工（VAD 判停）范式下是核心难题；全双工模型下该难题被模型吸收
>
> 以下为原记录：
> Turn-Taking 是语音 Agent 中"最被低估也最关键"的技术。它决定了对话是否自然——错误的话轮切换会导致打断用户或无法及时回应。
