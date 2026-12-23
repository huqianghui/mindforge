---
title: "bounded autonomy 与 ODD 安全退出是调节器框架的物理域实例；MPC receding horizon 是\"规划一长段、执行一小段\"的控制论正形"
id: cybernetics-agent-design-c07
tags:
  - wiki
  - claim
---

### Claim: bounded autonomy 与 ODD 安全退出是调节器框架的物理域实例；MPC receding horizon 是"规划一长段、执行一小段"的控制论正形
- **ID**：cybernetics-agent-design-c07
- **关于**：[[cybernetics-agent-design]]
- **来源**：[[具身智能全景]]、[[落地实践系列02：自动驾驶与世界模型]]、[[机器人系统系列03：角色与实现的分离]]
- **首次出现**：2026-09-17
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-17｜支持｜[[具身智能全景]]
  - 推断｜2026-09-17｜支持｜[[落地实践系列02：自动驾驶与世界模型]]
  - 推断｜2026-09-17｜支持｜[[机器人系统系列03：角色与实现的分离]]

> 物理世界落地形态普遍是 bounded autonomy（信息理解→人工审核→边界内自动执行），与软件 Agent 权限模型（read-only→approval→auto-accept）完全同构；L4 自动驾驶把"知道自己不知道"工程化——perception confidence 低于阈值即主动降级/fallback/Minimal Risk Maneuver，ODD 边界安全退出比"开得更好"更难也更关键（负反馈的边界条件设计）。MPC（Model Predictive Control）"规划一长段、执行一小段、再重规划"是 receding horizon 闭环——2026-09-17 裁决不为其单独建页、归口控制论概念族的第二次证据来源；机器人系统的七角色分解中，控制与安全两个角色是"实现从手工设计换成学习得到"这场替换里最稳定的锚。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b06d89ff
