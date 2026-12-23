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
- **最近更新**：2026-10-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[企业级A2A方案：从微服务治理到Agent互操作层]]

> 规范（1.0）、六种语言官方 SDK、Inspector 与 TCK 已就绪；Registry 方面 Nacos 3.1+ 原生支持 A2A Agent Card（检索仍以名称匹配为主，按 Skill 标签检索在规划中），Consul / Eureka 需挂元数据或在其上建 Catalog；Gateway 基本是"现有网关 + A2A 适配"（SSE 长连接、`A2A-Version` / `tenant` / `traceparent` 透传、Task ID 入日志），"能代理 HTTP ≠ 支持 A2A"。因为没有标准 Registry API，即使都"支持 A2A"不同产品也不能互换，建议自定义 `registerAgent / searchAgents / resolveEndpoint` 等企业接口，具体实现关进适配器。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 16f4ddc0
