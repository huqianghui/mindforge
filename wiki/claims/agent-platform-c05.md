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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 官方文档｜2026-12-28｜支持｜[Nacos AI Registry Overview](https://nacos.io/en/docs/v3.2/manual/user/ai/ai-registry-overview)｜Nacos 3.2 内置 AI Registry，托管 Agent、MCP、Skill、Prompt，带草稿、审核、发布与可见范围
  - 官方文档｜2026-12-28｜支持｜[Nacos Console Manual](https://nacos.io/en/docs/latest/manual/admin/console)｜Agent 可从 A2A AgentCard 导入；审核节点决定提交即发布或需审核
- **复核**：2026-12-28 确认——依据：[Nacos AI Registry Overview](https://nacos.io/en/docs/v3.2/manual/user/ai/ai-registry-overview)、[Nacos Console Manual](https://nacos.io/en/docs/latest/manual/admin/console)

> 以 Kubernetes API 为准：CRD 本身就是注册表，controller 生成卡片并发布，revision 用内容哈希自己写。以 Nacos 为准：它托管 AgentCard、MCP server、Skill、Prompt 及版本，内置草稿与审核，按命名空间和可见性发现、SDK 订阅；要自己写 CRD 状态 → Nacos、Nacos 审核结果 → status 的同步，只同步 Ready 的版本。kagent 适合声明式 agent 为主；企业目录面向 Teams、Copilot。我的组合：kagent 管声明式、自定义 CRD 管另外两类、agentgateway 单独一套做 agent 网关、OpenFGA 管调用授权、Nacos 只在跨集群跨技术栈时再加。真正要投入的是 controller 的语义校验与"协议到会话 API"的适配，开源项目替不了。设计结论，Nacos 未实测。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 051ce880
- 2026-12-28 16:27｜/revalidate｜最近更新 2026-11-16→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[Nacos AI Registry Ov…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Nacos 官方文档逐项印证它托管 Agent（可从 A2A AgentCard 导入）、MCP Server、Skill、Prompt，带草稿、审核、发布状态与可见范围、命名空间发现；kagent 声明式 agent、CRD 与控制器也核到。"要自己写双向同步"在官方文档里没有现成同步件的说法，属合理推论，未见反例。｜校验 844f6afc
