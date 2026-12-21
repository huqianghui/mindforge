---
title: "AI 成本治理要从个人技巧变成组织能力——按 Inform → Optimize → Operate 循环运营：先有会话级可见性与归因，再部署压缩、路由、MCP 裁剪，最后定预算与强制策略；最便宜的模型调用是不发起的那一次"
id: cost-per-task-c07
tags:
  - wiki
  - claim
---

### Claim: AI 成本治理要从个人技巧变成组织能力——按 Inform → Optimize → Operate 循环运营：先有会话级可见性与归因，再部署压缩、路由、MCP 裁剪，最后定预算与强制策略；最便宜的模型调用是不发起的那一次
- **ID**：cost-per-task-c07
- **关于**：[[cost-per-task]]
- **来源**：[[Agentic-Engineering：质量与成本一体化]]
- **首次出现**：2026-05
- **最近更新**：2026-11-16
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验

> Agentic Engineering 是学科（把 agent 系统做得可靠、高效、可治理），Harness Engineering 是其中"怎么控制 agent 运行"的技术方法论，FinOps 是"谁来治理成本"的组织能力，质量工程是"保障什么指标"。FinOps 三段：Inform（token 看板、会话级消耗、按 schema / context / output 拆分、异常检测）、Optimize（RTK / Caveman、插件配置档、模型路由、MCP 审计、skill 沉淀）、Operate（token 预算、托管插件强制策略、月度复盘）。引用 GitHub Agentic Workflows 团队的自用数据：API 代理日志 + 审计与优化 workflow + MCP 裁剪 + CLI 替代，持续降低 40~62%（自动分诊 −62%、冒烟测试 −59%、安全门用相关性门控跳过 LLM −43%）。数据为二手引用，未核对原始来源。与本页"任务花费"公式的关系：这些手段几乎都只压第一项（模型调用），成功率与错误成本仍要靠验收与门控。
