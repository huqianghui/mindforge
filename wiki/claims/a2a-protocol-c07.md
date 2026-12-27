---
title: "跨 Agent 调用至少三种身份——不得把用户 Token 原样转给下一个 Agent，发现能力与授权能力必须分开"
id: a2a-protocol-c07
tags:
  - wiki
  - claim
---

### Claim: 跨 Agent 调用至少三种身份——不得把用户 Token 原样转给下一个 Agent，发现能力与授权能力必须分开
- **ID**：a2a-protocol-c07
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
  - 规范｜2026-12-27｜支持｜[A2A Protocol Specification 1.0.0](https://a2a-protocol.org/latest/specification/)｜第 7 节：身份在协议层处理、凭据带外获取、服务端对每个请求认证并按自身策略授权；13.1 要求每次操作都做授权并按调用方边界收窄结果
  - 官方文档｜2026-12-27｜支持｜[Enterprise Implementation of A2A](https://a2a-protocol.org/latest/topics/enterprise-ready/)｜授权依据的身份可以是最终用户、客户端应用或两者；agent 访问后端前要做数据与操作级授权、最小权限。OAuth Token Exchange 是本条的实现建议，规范没有规定
- **复核**：2026-12-27 确认——依据：[A2A Protocol Specification 1.0.0](https://a2a-protocol.org/latest/specification/) 第 7、13 节，[Enterprise Implementation of A2A](https://a2a-protocol.org/latest/topics/enterprise-ready/)

> 用户、调用方 Agent 的工作负载身份、实际访问后端的执行身份要分别授权；代表用户时用 OAuth 2.0 Token Exchange 拿受众收窄的新 Token，工具调用前在策略执行层重新授权——"prompt 里写了不要访问其他部门数据"不是安全边界。Catalog 检索坚持"注册中心检索 + 权限过滤 + 语义匹配"，不把几百张 Card 丢给 LLM 自由挑：技术上最合适的 Agent 不代表调用方有权使用。准入门禁三者分开验收：协议兼容（TCK）≠ 安全合规 ≠ 业务质量。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3e37ed42
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 确认——依据：[A2A Protocol Specifi…；新增证据 规范/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 48735b28
