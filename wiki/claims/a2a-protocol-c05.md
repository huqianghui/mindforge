---
title: "协议层已成型、中间件层还在拼装——官方无统一 Registry API，企业应自定义一层薄 Registry 抽象防锁定"
id: a2a-protocol-c05
tags:
  - wiki
  - claim
---

### Claim: 协议层已成型、中间件层还在拼装——官方无统一 Registry API，企业应自定义一层薄 Registry 抽象防锁定
- **ID**：a2a-protocol-c05
- **关于**：[[a2a-protocol]]
- **来源**：[[企业级A2A方案：从微服务治理到Agent互操作层]]
- **首次出现**：2026-10-20
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]
  - 官方文档｜2026-12-27｜支持｜[Agent 发现（A2A 官方）](https://a2a-protocol.org/latest/topics/agent-discovery/)｜“The current A2A specification does not prescribe a standard API for curated registries”
  - 官方文档｜2026-12-27｜支持｜[A2A 官方仓库 README](https://github.com/a2aproject/A2A)｜官方 SDK 为 Python、Go、JS、Java、.NET、Rust 六种；a2a-inspector、a2a-tck 仓库仍在维护
  - 官方文档｜2026-12-27｜支持｜[Nacos Agent 管理](https://nacos.io/docs/next/manual/user/ai/agent-registry)｜3.3（2026-10-29 发布，当前 3.3.1）升级为 Agent 资源管理与 RAD；Search 的条件是名称子串、业务标签、协议，文档明确“不能等同于对 AgentCard 内任意 skills 或描述执行语义搜索”
- **复核**：2026-12-27 修订（细节）——依据：[Nacos Agent 管理](https://nacos.io/docs/next/manual/user/ai/agent-registry)（Nacos 3.3 的检索能力）、[Agent 发现（A2A 官方）](https://a2a-protocol.org/latest/topics/agent-discovery/)（无标准 Registry API）；判断不变

> 规范（1.0）、六种语言官方 SDK、Inspector 与 TCK 已就绪；Registry 方面 Nacos 3.1 起原生支持 A2A Agent Card，3.3 起升级为通用 Agent 资源管理（RAD 提供搜索、发现、订阅），可按名称子串、业务标签、调用协议筛选，但仍不对 Agent Card 里的 skills 做语义检索，Consul / Eureka 需挂元数据或在其上建 Catalog；Gateway 基本是"现有网关 + A2A 适配"（SSE 长连接、`A2A-Version` / `tenant` / `traceparent` 透传、Task ID 入日志），"能代理 HTTP ≠ 支持 A2A"。因为没有标准 Registry API，即使都"支持 A2A"不同产品也不能互换，建议自定义 `registerAgent / searchAgents / resolveEndpoint` 等企业接口，具体实现关进适配器。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 16f4ddc0
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 修订（细节）——依据：[Nacos Agent 管理](…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订（细节）：按官方规范与文档复核（2026-12-27）｜校验 ba74e926
