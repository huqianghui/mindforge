---
title: "模型配置的真分水岭是 region 可用性而非模型类型——\"两类都支持\"获部署实测直接续证"
id: cascaded-vs-e2e-voice-c03
tags:
  - wiki
  - claim
---

### Claim: 模型配置的真分水岭是 region 可用性而非模型类型——"两类都支持"获部署实测直接续证
- **ID**：cascaded-vs-e2e-voice-c03
- **关于**：[[cascaded-vs-e2e-voice]]
- **来源**：[[Voice-Live系列03：数字人出场延迟优化]]
- **首次出现**：2026-09-14
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-09-14｜支持｜[[Voice-Live系列03：数字人出场延迟优化]]｜步骤：生产部署对照测试中踩到 region 不可用并修复
  - 官方文档｜2026-11-29｜支持｜[How to use the Voice Live API](https://learn.microsoft.com/azure/ai-services/speech-service/voice-live-how-to)
  - 官方文档｜2026-11-29｜支持｜[Voice Live API overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live)
- **复核**：2026-11-29 确认——依据：[How to use the Voice Live API](https://learn.microsoft.com/azure/ai-services/speech-service/voice-live-how-to)"The endpoint path is the same for all models, but model availability depends on the resource's region"（官方文档独立佐证，置信度 +0.1）；[Voice Live API overview](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live) 定价分档同时列 realtime 模型与 gpt-4.1 / gpt-5.x 等文本模型，"两类都支持"仍成立
- **支持**：[[cascaded-vs-e2e-voice-c02]] — 部署实测续证：Voice Live 对模型类型没有"只能语音专用模型"的限制

> 生产对照测试发现并修复的配置坑直接续证上一条 Claim：Voice Live 对模型类型没有"只能语音专用模型"的限制——原生 Realtime 与级联（gpt-5.4-mini 这类文本模型 + Azure STT/TTS）**两类都支持**，级联 vs 端到端确实已降级为配置项。真正的部署分水岭是**同一模型在不同 region 对 Voice Live 的可用性**：配了当前 region 不可用的模型，症状是"永远停在 text、控制台报 Model X is not supported in this region"（本次即 gpt-5.4-mini 在该 region 不可用，换该 region 可用的 gpt-4o / gpt-4.1-mini 即恢复）。落地含义：部署检查清单要加一条硬检查项——`VOICE_LIVE_DEFAULT_MODEL`（bicep 参数）必须在部署 region 对 Voice Live 可用；"架构决策降级为配置项"的另一面是**配置项的坑也升级为架构级症状**（表现为整条语音链路不通，而非清晰的配置错误提示）。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 本人实测/支持、官方文档/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.9（生产部署对照测试中实际踩坑并修复）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6a43cddc
