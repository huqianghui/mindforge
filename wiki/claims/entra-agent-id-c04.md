---
title: "1:N 工厂模型的六层设计动机——本质是大规模 Agent 的 Workload Identity 治理，不是新 App"
id: entra-agent-id-c04
tags:
  - wiki
  - claim
---

### Claim: 1:N 工厂模型的六层设计动机——本质是大规模 Agent 的 Workload Identity 治理，不是新 App
- **ID**：entra-agent-id-c04
- **关于**：[[entra-agent-id]]、[[workload-identity]]
- **关于关系**：[[entra-agent-id]] `is-a` [[workload-identity]]
- **来源**：[[Entra-Agent-ID的双层身份模型]]
- **首次出现**：2026-08-03
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 本人实测｜2026-08-03｜旁证｜[[Entra-Agent-ID的双层身份模型]]
  - 官方文档｜2026-11-07｜旁证｜[Agent identities, service principals, and applications](https://learn.microsoft.com/en-us/entra/agent-id/agent-service-principals)
  - 推断｜2026-08-03｜支持｜[[Entra-Agent-ID的双层身份模型]]｜设计动机是作者的解读
- **复核**：2026-11-07 确认——依据：[Agent identities, service principals, and applications](https://learn.microsoft.com/en-us/entra/agent-id/agent-service-principals)（一个 blueprint 产生多个 agent identity，凭据集中在 blueprint）

> "每个 Agent 一个 App Registration"技术可行但管理模式错配，六层动机：① 规模（17,000 Agent → 3 个 Blueprint）；② 凭据爆炸（Managed Identity→Blueprint FIC→N Agent，Agent 侧 secretless）；③ 策略继承（Conditional Access 等配在 Blueprint，继承非复制）；④ 一键熔断（禁用 Blueprint 全体失效）；⑤ Agent 生命周期以分钟/小时计，Blueprint 长存 = Factory Pattern（同构于 K8s Deployment/Pod）；⑥ 一级审计身份（每个 Agent 独立 Object ID + 日志 + Owner/Sponsor）。App Registration 假设"一个应用=一个身份"，Agent 世界是"一个 Runtime 动态创建上万实例各需独立身份"——Blueprint 解决的不是认证问题，是身份治理问题。
>
> **限定（2026-08-04 实测）**：1:N 是模型上限（Graph API 单 Blueprint ≤250 identity），Foundry 实践为 1:1 成对；"N"实际兑现在三处——共享 blueprint 的 1 个 identity 被 N 个未发布 agent 复用（方向相反的 N:1）、多租户分发时 1 blueprint 投影 N 个租户本地 identity（blueprint principal 机制）、fleet 场景预留。六层动机中①⑤按字面（一类 Agent 万级实例共享 Blueprint）在 Foundry 单租户实践中未兑现；②③④⑥不依赖 N，1:1 下依然成立。Blueprint 之间无继承关系（共享与专属 blueprint 是平级独立对象）。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→理论与方法；新增证据 本人实测/旁证、官方文档/旁证、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6517a9e5
- 2026-12-25 13:41｜/edge-claims｜关于关系 workload-identity `contrasts` entra-age…→entra-agent-id `is-a` workload-identity｜不变｜边 Claim 归位：用户 2026-12-25 定 agent 是一种新形态的 workload，contrasts 边退役，论断改为说明 entra-agent-id is-a workload-identity｜校验 e3d5c3c8
