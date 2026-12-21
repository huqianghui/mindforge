---
title: "物理世界的落地形态普遍是 bounded autonomy，与软件 Agent 权限模型（read-only → approval → auto-accept）完全同构；L4 自动驾驶的\"知道自己不知道\"是其工程化极致"
id: embodied-ai-c04
tags:
  - wiki
  - claim
---

### Claim: 物理世界的落地形态普遍是 bounded autonomy，与软件 Agent 权限模型（read-only → approval → auto-accept）完全同构；L4 自动驾驶的"知道自己不知道"是其工程化极致
- **ID**：embodied-ai-c04
- **关于**：[[embodied-ai]]
- **来源**：[[具身智能全景]]、[[落地实践系列02：自动驾驶与世界模型]]
- **首次出现**：2026-09-17
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> 物理世界里"模型幻觉"的代价是碰撞和损坏，所以落地顺序普遍是：先信息理解与分析建议 → 保留人工审核 → 明确边界内自动执行。自动驾驶侧的对应物：L4 真正难的不是"开得好"而是 ODD 边界上的安全退出——perception confidence 低于阈值时主动降级/fallback/Minimal Risk Maneuver；SAE 分级是责任坐标系而非智能坐标系（L2→L3 跳变是责任转移）。
