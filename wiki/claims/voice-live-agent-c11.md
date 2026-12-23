---
title: "选型是一条光谱，延迟瓶颈在模型和工具而非 Voice Live 这层壳"
id: voice-live-agent-c11
tags:
  - wiki
  - claim
---

### Claim: 选型是一条光谱，延迟瓶颈在模型和工具而非 Voice Live 这层壳
- **ID**：voice-live-agent-c11
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-19｜支持｜[[Voice-Live系列02：解耦Agent-Service后的架构演进]]
- **复核**：2026-11-07 修订——依据：依据：Azure/VoiceLive/Voice-Live系列14：模型接入的三条路径.md 已把光谱扩为原生/BYOM/Agent 三条路径；Azure/VoiceLive/Voice-Live系列02：解耦Agent-Service后的架构演进.md 第 28 行称选型光谱仍成立

> **现行结论（2026-11-07 修订）**：在光谱上补 BYOM 与混合式两个位置；三笔账结论保留
>
> 以下为原记录：
> 直连 Realtime API ↔ 模式二（Voice Live 独立会话）↔ 模式三（挂 Agent）构成控制力递减、托管度递增的光谱。三笔账：延迟账（瓶颈排序为模型推理 > 网络 RTT > 语音层处理）、控制账（instructions/工具在谁手里）、运维账（VAD/降噪/回声消除是否自理）。企业级复杂场景最优解是模式三 + 分层用模型（简单问答留 Realtime、复杂推理走 Agent）。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 eb7b3834
