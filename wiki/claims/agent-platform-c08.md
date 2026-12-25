---
title: "一个完整的 agent 方案要七层——Framework 或 Harness、Runtime、Gateway、注册与发现、身份、观测、安全合规；微软栈能拼齐七层，边界在 Azure 之外"
id: agent-platform-c08
tags:
  - wiki
  - claim
---

### Claim: 一个完整的 agent 方案要七层——Framework 或 Harness、Runtime、Gateway、注册与发现、身份、观测、安全合规；微软栈能拼齐七层，边界在 Azure 之外
- **ID**：agent-platform-c08
- **关于**：[[agent-platform]]、[[agent-harness]]
- **关于关系**：[[agent-harness]] `part-of` [[agent-platform]]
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

> 第三方平台的 agent 只能只读同步进 Agent 365，代码级的身份与观测要接 Agent 365 SDK；网关拆成 AI Gateway、APIM、AGC 三个产品；托管运行时只在 Azure 上，策略也只在流量经过微软组件时才生效。全开源方案能搭起来，缺的是 agent 作为一等身份对象的生命周期治理和 DLP、合规这一层；混合方案让 Entra 与 Agent 365 做唯一台账和身份源，他云数据路径用 agentgateway 与 kagent。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b46922b2
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-harness `part-of` agent-platform｜不变｜边 Claim 归位：论断说明 [[agent-harness]] `part-of` [[agent-platform]]（2026-12-25 用户确认按预判写回）｜校验 383e7ad0
