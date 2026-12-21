---
title: "Agent Card 描述\"能做什么\"而非\"有哪些 endpoint\"——Skill 不是函数签名，Well-Known URI 不是发现算法"
id: a2a-protocol-c02
tags:
  - wiki
  - claim
---

### Claim: Agent Card 描述"能做什么"而非"有哪些 endpoint"——Skill 不是函数签名，Well-Known URI 不是发现算法
- **ID**：a2a-protocol-c02
- **关于**：[[a2a-protocol]]
- **来源**：[[企业级A2A方案：从微服务治理到Agent互操作层]]
- **首次出现**：2026-10-20
- **最近更新**：2026-10-24
- **置信度**：0.8
- **状态**：active

> Skill 只声明"我能做竞争分析"，不规定 `analyze(a, b)` 参数，调用方仍发 Message、输入由 Agent 自己理解；Skill 供其他 Agent **选择**，而不只是调用——这是它与 OpenAPI operation 不等价的地方。`/.well-known/agent-card.json` 只是约定入口，调用方仍须先知道域名，企业规模下靠 Registry/Catalog（规范把 Well-Known、Registry、预配置地址并列为三种发现方式）。认证后才给的信息放 Extended Agent Card。依据为 1.0 官方规范。
