---
title: "Agent Blueprint 承担四职责——模板、凭据持有者、容器、创建入口"
id: entra-agent-id-c01
tags:
  - wiki
  - claim
---

### Claim: Agent Blueprint 承担四职责——模板、凭据持有者、容器、创建入口
- **ID**：entra-agent-id-c01
- **关于**：[[entra-agent-id]]
- **来源**：[[Entra-Agent-ID的双层身份模型]]
- **首次出现**：2026-08-03
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[Agent identities in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-identities)
  - 推断｜2026-08-03｜支持｜[[Entra-Agent-ID的双层身份模型]]
- **适用范围**：2026-11-29 补限定——"经 blueprint 签发的 FIC、模拟子身份"描述的是 multi-instance；single-instance 的 Agent ID 同样没有自己的凭据，但直接用 blueprint 上的凭据和共享的 client ID 一步拿 token，没有模拟这一步（系列 07 原文明确要求补此限定）。结论"无自有凭据、单租户"不变。
- **复核**：2026-11-07 确认——依据：[Agent identities in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-identities)

> 官方定义 Blueprint 是创建 agent identity 的模板对象：① 模板（共享属性：description、app roles、认证协议设置）；② 凭据持有者（FIC 推荐 / Certificate / Client Secret 三种，Agent Identity 自身零凭据）；③ 容器（1:N 父子关系）；④ 创建入口（服务用 Blueprint 的 client ID + 凭据经 Microsoft Graph API 创建 agent identity）。基于 Microsoft Learn 官方文档核对。

## 修改记录

- 2026-12-23 11:14｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ef0c78fd
