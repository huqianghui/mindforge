---
title: "用户调用的是应用定义而不是编码 CLI——平台把会话 API 同时包成 MCP 工具，因为沙箱里的 harness 本身是 MCP 客户端；参考实现不走 A2A"
id: agent-session-control-plane-c11
tags:
  - wiki
  - claim
---

### Claim: 用户调用的是应用定义而不是编码 CLI——平台把会话 API 同时包成 MCP 工具，因为沙箱里的 harness 本身是 MCP 客户端；参考实现不走 A2A
- **ID**：agent-session-control-plane-c11
- **关于**：[[agent-session-control-plane]]、[[ai-gateway]]、[[a2a-protocol]]、[[agent-harness]]、[[model-context-protocol]]
- **关于关系**：[[agent-session-control-plane]] `uses` [[model-context-protocol]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-15
- **最近更新**：2026-12-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **复核**：2026-12-28 待定——依据：参考实现非公开，外部无法核对；有权限时对照当前代码复核

> 应用定义写五件事：运行时类（镜像或预热池并钉死 harness，作者不能换）、工作区文件、入口（会话 API / 定时 / Teams 绑定 / CI 模板）、资源动作申请、默认模型。调用分三层：用户调应用、控制面驱动每一轮、沙箱里跑的才是 CLI。会话 API 的工具面是建会话、投递 prompt（返回 turn ID 不等结果）、读更新、读条目、中止；agent 调 agent 走委托服务建子会话。没有 A2A 卡片，调用方按命名空间 + 应用名直接打会话 API——也就没有独立的 agent 网关（见 [[ai-gateway]]）。来自对参考实现的阅读。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 af65e43f
- 2026-12-28 14:48｜/revalidate｜最近更新 2026-11-15→2026-12-28；复核 （无）→2026-12-28 待定——依据：参考实现非公开，外部无法核对；有权限时对照…｜不变｜待定：参考实现非公开，应用定义、会话 API 工具面与"不走 A2A"均无外部来源可核｜校验 64a4c32e
