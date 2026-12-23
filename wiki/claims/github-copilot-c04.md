---
title: "团队级自动化有两条路——Automations 是产品内配置的功能，Agentic Workflows 是进仓库、走 PR、编译成 Actions YAML 的代码"
id: github-copilot-c04
tags:
  - wiki
  - claim
---

### Claim: 团队级自动化有两条路——Automations 是产品内配置的功能，Agentic Workflows 是进仓库、走 PR、编译成 Actions YAML 的代码
- **ID**：github-copilot-c04
- **关于**：[[github-copilot]]
- **来源**：[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-07
- **最近核实**：2026-11-03
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]
  - 官方文档｜2026-11-03｜支持｜[Copilot Automations](https://github.blog/changelog/2026-10-28-build-shared-workflows-for-your-team-with-copilot-automations)
  - 官方文档｜2026-11-03｜支持｜[GitHub Agentic Workflows](https://github.blog/changelog/2026-10-28-github-agentic-workflows-generally-available)

> Copilot Automations 把触发条件、提示词、模型、工具组合成重复执行的工作；共享 automation 读权限可见、写权限可编辑，用量归仓库所属组织，GitHub 上的动作署名为 Copilot。GitHub Agentic Workflows（开源）用自然语言 Markdown 描述推理型任务，编译成标准 Actions YAML，跑在现有 runner 组和策略下，可换别的 coding agent；默认只读、沙箱容器、Agent Workflow Firewall、safe outputs 校验、独立威胁检测 job。对执行环境有要求（自托管 runner、走评审）的团队选后者。Dreaming 的运行结果也在 Copilot app 的 Automations 里看。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 32c4ca6b
