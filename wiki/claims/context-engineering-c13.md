---
title: "让工作跨会话延续的单位有四种，按\"靠什么组织工作\"区分——ChatGPT project 围绕一组对话，Codex 的 local project 围绕本地目录，Copilot app 的 Projects 围绕一个持续推进的目标并负责调度，Huabu 的 Space 围绕一个问题、管资料之间的关系"
id: context-engineering-c13
tags:
  - wiki
  - claim
---

### Claim: 让工作跨会话延续的单位有四种，按"靠什么组织工作"区分——ChatGPT project 围绕一组对话，Codex 的 local project 围绕本地目录，Copilot app 的 Projects 围绕一个持续推进的目标并负责调度，Huabu 的 Space 围绕一个问题、管资料之间的关系
- **ID**：context-engineering-c13
- **关于**：[[context-engineering]]
- **来源**：[[PKC系列03：Huabu与知识库的研究工作台]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-13｜支持｜[learn.chatgpt.com/docs/projects](https://learn.chatgpt.com/docs/projects)
  - 官方文档｜2026-12-13｜支持｜[docs.github.com/en/copilot/how-tos/github-copilot-](https://docs.github.com/en/copilot/how-tos/github-copilot-app/working-with-projects)
  - 推断｜2026-12-11｜支持｜[[PKC系列03：Huabu与知识库的研究工作台]]
- **复核**：2026-12-13 部分核对——依据：ChatGPT Learn《Projects and chats》（local project 可挂多个目录，主目录用于 Git 操作并自动发现 `AGENTS.md`、skills、`config.toml`，worktree 动作作用于主仓库）https://learn.chatgpt.com/docs/projects ；GitHub Docs《Working with projects in the GitHub Copilot app》（public preview；"Give Copilot a goal, and it coordinates the work"，可跨多个 repo 或不选 repo；Overview 按 Needs input / Open / Working / Done 分组；Library 分 Agent 产物与 User 材料）https://docs.github.com/en/copilot/how-tos/github-copilot-app/working-with-projects 。ChatGPT project 的 Sources 部分本轮未逐项核对

> 前两种把同一件事的资料和会话放在一起，Copilot app 再往前一步管调度，三者都假设资料是一堆文件、任务是交付；Space 管的是资料之间的关系和动手之前的判断。所以它们不冲突：Copilot、Codex 都在 Huabu 的接入列表里，Huabu 更像坐在这些 Agent 前面的一层工作台（接入方式见 [[agent-harness]]）。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.65→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e6f19625
