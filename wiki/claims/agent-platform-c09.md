---
title: "微软的 agent 治理只在流量经过微软组件时才生效——直连他云模型的流量 Agent 365 只看得到元数据；要纳入治理就让 agent 改调 AI Gateway 再转出去，代价是多绕一趟 Azure 区域"
id: agent-platform-c09
tags:
  - wiki
  - claim
---

### Claim: 微软的 agent 治理只在流量经过微软组件时才生效——直连他云模型的流量 Agent 365 只看得到元数据；要纳入治理就让 agent 改调 AI Gateway 再转出去，代价是多绕一趟 Azure 区域
- **ID**：agent-platform-c09
- **关于**：[[agent-platform]]、[[ai-gateway]]
- **关于关系**：[[ai-gateway]] `part-of` [[agent-platform]]
- **来源**：[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列05：完整Agent方案的三条路线]]

> 能管的是经过 AI Gateway、APIM、Global Secure Access 或接了 SDK 的那部分；AWS 上的 agent 直接调 Bedrock，Agent 365 管不到具体请求。延迟和跨云出站流量要先评估。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b79e34a6
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→ai-gateway `part-of` agent-platform｜不变｜边 Claim 归位：论断说明 [[ai-gateway]] `part-of` [[agent-platform]]（2026-12-25 用户确认按预判写回）｜校验 f450f70a
