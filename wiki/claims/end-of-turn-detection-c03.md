---
title: "EOU 只决定\"何时触发判停\"，不决定\"是否放行开轮\"——挡得住句中想词，挡不住完整句后想下一要点，也挡不住客户端补发"
id: end-of-turn-detection-c03
tags:
  - wiki
  - claim
---

### Claim: EOU 只决定"何时触发判停"，不决定"是否放行开轮"——挡得住句中想词，挡不住完整句后想下一要点，也挡不住客户端补发
- **ID**：end-of-turn-detection-c03
- **关于**：[[end-of-turn-detection]]
- **来源**：[[Voice-Live系列08：应答门控]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **置信度**：0.75
- **状态**：active

> `speech_stopped` 一旦发出，`create_response=true` 就照常开轮。句子完整了，EOU 不知道这道题有几个要点——那是 LLM judge 的事（知道任务、几百 ms~1s、不该放在 Speech 层实时路径上；正确叠法：EOU 洗干净 `speech_stopped` 触发，judge 决定接下来干什么）。空转写（噪音、回声）没有完整性可判，多半等到 `timeout_ms` 后照发。输出应当是概率而非布尔值，阈值由应用定——这是两段式提交（T1 试探/T2 确认）的前提。
