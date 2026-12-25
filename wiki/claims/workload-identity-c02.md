---
title: "SPIFFE / SPIRE 已是 agent 工作负载身份的共识底座——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent"
id: workload-identity-c02
tags:
  - wiki
  - claim
---

### Claim: SPIFFE / SPIRE 已是 agent 工作负载身份的共识底座——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent
- **ID**：workload-identity-c02
- **关于**：[[workload-identity]]、[[entra-agent-id]]
- **关于关系**：[[entra-agent-id]] `is-a` [[workload-identity]]
- **来源**：[[Agent基础设施系列08：Agent-Grid的网络层管控]]、[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]、[[Agent基础设施系列05：完整Agent方案的三条路线]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列08：Agent-Grid的网络层管控]]
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]]
  - 推断｜2026-11-25｜支持｜[[Agent基础设施系列05：完整Agent方案的三条路线]]

> Google 的 Agent Gateway 给每个 agent 一个 SPIFFE ID，默认用 mTLS 和 DPoP 做端到端认证；开源第四类方案身份用 SPIFFE/SPIRE 加 Keycloak。它解决"这个 agent 是谁"，不解决"谁对它负责、何时退役"，后者是目录身份（见 [[entra-agent-id]]）的事。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ff0ad565
- 2026-12-25 13:39｜/edge-claims｜关于关系 （无）→entra-agent-id `is-a` workload-identity｜不变｜边 Claim 归位：论断说明 [[entra-agent-id]] `is-a` [[workload-identity]]（2026-12-25 用户确认按预判写回）｜校验 8e4c5a1d
