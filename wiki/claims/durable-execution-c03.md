---
title: "高可用最后比的是故障时少重做，不只是接管快——编码 harness 一轮重做是让模型从头再来，checkpoint 勤一点重做范围就小"
id: durable-execution-c03
tags:
  - wiki
  - claim
---

### Claim: 高可用最后比的是故障时少重做，不只是接管快——编码 harness 一轮重做是让模型从头再来，checkpoint 勤一点重做范围就小
- **ID**：durable-execution-c03
- **关于**：[[durable-execution]]
- **来源**：[[AKS-Agent-Runtime系列06：会话管理与高可用]]、[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列05：会话生命周期与回收]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 三副本实测中进程被杀约 15 秒接管、第一轮从头重做；验证模型里一轮只是"睡 20 秒"，真实编码 harness 一轮重做的代价是整轮模型调用与工具执行，远大于接管那几秒。所以两个杠杆比缩短 lease 更重要：terminationGracePeriod 按 harness 单轮时长设，让发版和缩容走优雅退出（0.1 秒交接、零重做）；checkpoint 频率决定真被杀时回退到哪。
