---
title: "狭义 platform 与 runtime 的治理各有一份——runtime 的治理平面在数据路径上逐请求判断，platform 在数据路径之外管台账、身份生命周期与合规；客户要的\"自主可控\"多半指前者"
id: agent-platform-c03
tags:
  - wiki
  - claim
---

### Claim: 狭义 platform 与 runtime 的治理各有一份——runtime 的治理平面在数据路径上逐请求判断，platform 在数据路径之外管台账、身份生命周期与合规；客户要的"自主可控"多半指前者
- **ID**：agent-platform-c03
- **关于**：[[agent-platform]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **首次出现**：2026-11-16
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]

> Runtime 的治理平面：出站网关、模型网关、授权决策点、凭据注入，每个请求都经过（[[ai-gateway]]、[[relationship-based-access-control]]、[[credential-out-of-sandbox]]）。Platform：Agent 365 的注册表纳管微软自家、第三方和自建平台上的 agent，Entra Agent ID 给每个 agent 身份并套上 owner、sponsor、条件访问，Defender 与 Purview 管安全合规——它不运行 agent，也不在请求路径上（Nacos 一类注册中心同理："找得到"不等于"调得通、管得住"）。两处靠 agent 身份、网关路由、OTel trace 对接（层间接口见 [[agent-infra-three-layers]]）。所以跑在自己 AKS 上的 agent 照样能登记进 Agent 365，自建 runtime 不必重造 platform。归纳自三篇文章，未做 Agent 365 实接。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5a691b2b
