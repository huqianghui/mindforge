---
title: "发现分三层、授权另走一条路——集群内查 CRD（RBAC 管可见性）、跨框架用 A2A Agent Card、企业级同步到 agent 目录；卡片只放对外信息、只发布 Ready 的版本"
id: agent-platform-c04
tags:
  - wiki
  - claim
---

### Claim: 发现分三层、授权另走一条路——集群内查 CRD（RBAC 管可见性）、跨框架用 A2A Agent Card、企业级同步到 agent 目录；卡片只放对外信息、只发布 Ready 的版本
- **ID**：agent-platform-c04
- **关于**：[[agent-platform]]、[[a2a-protocol]]、[[agent-registry]]
- **关于关系**：[[agent-platform]] `uses` [[a2a-protocol]]；[[agent-registry]] `part-of` [[agent-platform]]；[[agent-registry]] `uses` [[a2a-protocol]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]

> 集群内：kubectl get agents 能看到完整定义（权限申请、会话策略、解析后的 digest、revision 历史），适合平台运维和同团队，别的框架与集群不认识这个 CRD。跨框架：controller 从 CRD 生成 Agent Card，按 /.well-known/agent-card.json 发布，只放名字、描述、skills、入口地址、认证方式、版本，版本号后带 revision 哈希让调用方看出 agent 变没变；三张卡片经 SDK 解析与 protobuf 严格模式两次校验通过。企业级：同步到企业 agent 目录，让 Teams、Copilot 等其他产品找得到 AKS 上的 agent——没有做，它要和 agent 自己的身份一起做。卡片里的认证声明和调用授权分开设计，"能被发现不等于能被调用"归口 [[a2a-protocol]]。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d3c7eba1
- 2026-12-25 14:23｜/edge-claims｜关于 agent-platform、a2a-protocol→agent-platform、a2a-protocol、agent-regis…；关于关系 agent-platform `uses` a2a-protocol→agent-platform `uses` a2a-protocol；agen…｜不变｜边 Claim 归位：发现分三层：跨框架用 A2A Agent Card、企业级同步到 agent 目录（2026-12-25 第三轮，用户确认准则）｜校验 09c085c7
