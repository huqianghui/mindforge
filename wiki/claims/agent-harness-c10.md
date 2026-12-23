---
title: "经 ACP 接入宿主的外部 Agent 带着自己的模型、工具、权限和账号进来——宿主提供上下文、对话界面和改动审查，但管不住 Agent 自己的审批设置：本身不做工具确认的 Agent，宿主怎么设都直接执行"
id: agent-harness-c10
tags:
  - wiki
  - claim
---

### Claim: 经 ACP 接入宿主的外部 Agent 带着自己的模型、工具、权限和账号进来——宿主提供上下文、对话界面和改动审查，但管不住 Agent 自己的审批设置：本身不做工具确认的 Agent，宿主怎么设都直接执行
- **ID**：agent-harness-c10
- **关于**：[[agent-harness]]
- **来源**：[[PKC系列03：Huabu与知识库的研究工作台]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-12-11｜支持｜[[PKC系列03：Huabu与知识库的研究工作台]]｜步骤：桌面端 agent 经 ACP 读 Huabu 的 Space 目录并写出研究简报
  - 官方文档｜2026-12-13｜支持｜[microsoft.github.io/Huabu/docs/ai/external-agents](https://microsoft.github.io/Huabu/docs/ai/external-agents)
- **复核**：2026-12-13 核对一致——依据：Huabu 手册 External Agents（"An agent harness is the environment that runs your agent and provides its model access, tools, and permissions … Huabu supplies the Space context, conversation interface, and change review"；自动识别十种 ACP Agent，含 GitHub Copilot、Claude Agent、Gemini、Codex；"Claude and Codex require their ACP adapters, not only the native CLI"；"An agent with no confirmation of its own runs its tools without asking either way"）https://microsoft.github.io/Huabu/docs/ai/external-agents ；其余为作者 2026-12-11 本机实测

> 实测：Copilot CLI 在 Huabu 默认的 Manual 权限下每次调用都要人批准，一次搭画布批了 18 次；Codex 经 `@agentclientprotocol/codex-acp` 接入后，读的是本机同一个 Codex 目录——同一账号、配置、全局规则和 Skill，配置里的"不审批、完全访问"照样继承，全程没弹批准，Huabu 的 Manual 权限对它不起作用。所以要把它的工作目录指向重要仓库，先给这个 Profile 单独收紧权限。会话写进了 Codex 同一个会话库，但桌面端 Recents 不显示（会话发起方字段不同），没法跨端接着聊；文件层是通的。这是"把别家 harness 纳入自己编排"的又一形态：宿主只包一层界面，harness 的边界原样带进来。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8be29deb
