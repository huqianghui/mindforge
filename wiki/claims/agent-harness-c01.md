---
title: "OpenForge 给出 harness 的正式学术定义——orchestration scaffold，Agent = Model + Harness + Environment 三元结构"
id: agent-harness-c01
tags:
  - wiki
  - claim
---

### Claim: OpenForge 给出 harness 的正式学术定义——orchestration scaffold，Agent = Model + Harness + Environment 三元结构
- **ID**：agent-harness-c01
- **关于**：[[agent-harness]]
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-09-12
- **最近核实**：2026-11-29
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-11-29｜支持｜[OpenForge RL（arXiv 2607.21557）HTML 全文](https://arxiv.org/html/2607.21557)｜待确认是否读过全文
  - 官方文档｜2026-11-29｜支持｜[OpenAI Shell 工具文档](https://developers.openai.com/api/docs/guides/tools-shell)
  - 推断｜2026-07-30｜支持｜[[Foundry-Toolbox与Skills解析]]
- **复核**：2026-11-29 确认——依据：[OpenForge RL（arXiv 2607.21557）HTML 全文](https://arxiv.org/html/2607.21557) 引言原文"inference harnesses: orchestration scaffolds such as Claude Code, Codex, and OpenClaw that manage multi-turn interaction, tool use, and context"，全文以"any harness in any environment"把 harness 与 environment 作为两条独立轴（三元结构为本条对其框架的归纳，非论文逐字定义）；[OpenAI Shell 工具文档](https://developers.openai.com/api/docs/guides/tools-shell)"Hosted containers don't have outbound network access by default"——container_auto 例证仍成立

> OpenForge 论文（arXiv:2607.21557）把 harness 正式定义为 orchestration scaffold——组织 prompt、管理工具调用、维护交互状态的编排脚手架，并把 Agent 拆成 Model + Harness + Environment 三元：Model 决策、Harness 编排、Environment 提供可执行世界（文件系统、shell、网络）。相比"模型之外的一切"（LangChain）与"信息管道代码"（Meta-Harness），三元结构额外切出 Environment 一层——同一 harness 挂不同 environment（有网/断网容器、真实/沙箱文件系统）行为语义不同，这层区分在托管平台选型时是实打实的约束（如 Responses API shell tool 的 `container_auto` 默认断网）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8e1e3240
