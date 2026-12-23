---
title: "注册中心以谁为准二选一——Kubernetes API（CRD 即注册表，与沙箱、会话打通）或 Nacos（版本、审核、可见性、订阅，适合多集群与非 Kubernetes 系统）；选后者要自己写双向同步"
id: agent-platform-c05
tags:
  - wiki
  - claim
---

### Claim: 注册中心以谁为准二选一——Kubernetes API（CRD 即注册表，与沙箱、会话打通）或 Nacos（版本、审核、可见性、订阅，适合多集群与非 Kubernetes 系统）；选后者要自己写双向同步
- **ID**：agent-platform-c05
- **关于**：[[agent-platform]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]

> 以 Kubernetes API 为准：CRD 本身就是注册表，controller 生成卡片并发布，revision 用内容哈希自己写。以 Nacos 为准：它托管 AgentCard、MCP server、Skill、Prompt 及版本，内置草稿与审核，按命名空间和可见性发现、SDK 订阅；要自己写 CRD 状态 → Nacos、Nacos 审核结果 → status 的同步，只同步 Ready 的版本。kagent 适合声明式 agent 为主；企业目录面向 Teams、Copilot。我的组合：kagent 管声明式、自定义 CRD 管另外两类、agentgateway 单独一套做 agent 网关、OpenFGA 管调用授权、Nacos 只在跨集群跨技术栈时再加。真正要投入的是 controller 的语义校验与"协议到会话 API"的适配，开源项目替不了。设计结论，Nacos 未实测。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 051ce880
