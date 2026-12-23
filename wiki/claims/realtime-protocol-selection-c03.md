---
title: "Voice Live 事件主要走 WebSocket，DataChannel 非必需"
id: realtime-protocol-selection-c03
tags:
  - wiki
  - claim
---

### Claim: Voice Live 事件主要走 WebSocket，DataChannel 非必需
- **ID**：realtime-protocol-selection-c03
- **关于**：[[realtime-protocol-selection]]
- **来源**：[[WebSocket与WebRTC深度对比]]
- **首次出现**：2026-05-22
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-05-22｜支持｜[[WebSocket与WebRTC深度对比]]
- **复核**：2026-11-07 修订——依据：依据：Azure/VoiceLive/Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析.md 明确 VAD 事件走 WebSocket；Azure/VoiceLive/Voice-Live系列16：传输层概念对齐.md 第 193 行事件通道可为同 WS 或另开 DataChannel

> **原论断**：双通道架构中两条路径职责严格解耦
>
> **修订说明（2026-11-07 修订）**：去掉“VAD 事件走 DataChannel”，改为 Voice Live 里事件主要走 WebSocket，DataChannel 非必需
>
> 以下为原记录：
> WebSocket（主控制面）：session control、tool calling、config 修改、错误通知、AI response lifecycle——可靠（TCP）语义控制。WebRTC DataChannel（就地控制）：VAD 事件、streaming token、fine-grained sync——低延迟与音频同链路。即使 PeerConnection 已建立，WebSocket 仍负责系统级控制。

## 修改记录

- 2026-12-23 11:29｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 49050b6c
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 双通道架构中两条路径职责严格解耦→Voice Live 事件主要走 WebSocket，DataChannel …；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 1c3dae84
