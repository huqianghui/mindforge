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
- **首次出现**：2026-05-31
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-05-31｜支持｜[[Agentic-Engineering：质量与成本一体化]]
  - 官方文档｜2026-12-28｜支持｜[Improving token efficiency in GitHub Agentic Workflows](https://github.blog/ai-and-ml/github-copilot/improving-token-efficiency-in-github-agentic-workflows)｜Auto-Triage −62%（109 次运行）、Security Guard −43%、Smoke Claude −59%、Daily Community Attribution −37%、Daily Compiler Quality −19%；用 API 日志、每日审计优化 workflow、MCP 裁剪、CLI 替代
- **复核**：2026-12-28 修订——依据：[Improving token efficiency in GitHub Agentic Workflows](https://github.blog/ai-and-ml/github-copilot/improving-token-efficiency-in-github-agentic-workflows)

> Agentic Engineering 是学科（把 agent 系统做得可靠、高效、可治理），Harness Engineering 是其中"怎么控制 agent 运行"的技术方法论，FinOps 是"谁来治理成本"的组织能力，质量工程是"保障什么指标"。FinOps 三段：Inform（token 看板、会话级消耗、按 schema / context / output 拆分、异常检测）、Optimize（RTK / Caveman、插件配置档、模型路由、MCP 审计、skill 沉淀）、Operate（token 预算、托管插件强制策略、月度复盘）。引用 GitHub Agentic Workflows 团队的自用数据：API 代理日志 + 审计与优化 workflow + MCP 裁剪 + CLI 替代，各工作流的 Effective Tokens 降幅为 19%~62%（自动分诊 −62%、冒烟测试 −59%、安全门用相关性门控跳过 LLM −43%、社区归因 −37%、编译质量 −19%），数据来自 GitHub 官方博客原文，个别工作流（Contribution Check）反而上升 5%。与本页"任务花费"公式的关系：这些手段几乎都只压第一项（模型调用），成功率与错误成本仍要靠验收与门控。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜首次出现 2026-05→2026-05-31；证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 整理证据项；「首次出现」按来源文章 created 补为 2026-05-31｜校验 8ee67126
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-11-16→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 修订——依据：[Improving token effi…；新增证据 官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：GitHub 官方博客原文已找到，数字大体核对；但 "持续降低 40~62%" 的措辞不精确：官方是各工作流 19%~62% 的 Effective Tokens 降幅（Daily Compiler Quality 只有 19%，还有一个 Contribution Check 上升 5%）；正文把"二手引用未核对"改成已核原始来源。｜校验 1a0afc77
