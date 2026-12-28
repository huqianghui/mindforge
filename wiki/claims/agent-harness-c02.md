---
title: "Agent framework 是 dev-time 概念，harness 是 run-time 实体——framework 是\"造 harness 的工具包\""
id: agent-harness-c02
tags:
  - wiki
  - claim
---

### Claim: Agent framework 是 dev-time 概念，harness 是 run-time 实体——framework 是"造 harness 的工具包"
- **ID**：agent-harness-c02
- **关于**：[[agent-harness]]、[[agent-framework]]
- **关于关系**：[[agent-harness]] `uses` [[agent-framework]]
- **来源**：[[2026-08-10-周一]]
- **首次出现**：2026-08-10
- **最近更新**：2026-08-10
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-10｜支持｜[[2026-08-10-周一]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> Agent framework（LangGraph/CrewAI/AutoGen）提供 loop 原语、状态管理、工具注册等零件，但行为语义的关键决策（system prompt、终止条件、context 压缩）留给开发者——你用 framework 的产出物才是 harness；Claude Code / GitHub Copilot 是决策已做完的**成品 harness**。判别测试：**开箱能否直接完成任务**——Claude Code 装上就能改代码（harness），LangGraph 装上什么都不发生（framework）。三层链条：Framework —(你开发)→ Harness —(部署于)→ Runtime。中间形态是"harness 提取物"：Claude Agent SDK / OpenAI Agents SDK 是把成品 harness 的 loop/compaction/permission 抽成库，framework 形态但内含近完整 harness。两词来自不同部落：harness 流行于 coding agent/评测圈（价值主张"帮模型接触世界"），framework 流行于应用开发圈（价值主张"帮开发者抽象模型"）——方向相反，"Agent = Model, Not Framework" 正是对重 framework 封装路线的立场表态。OpenForge 三元结构里没有 framework 的位置，因为运行期它已消融在 harness 里。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 24719649
- 2026-12-28 10:08｜人工（用户裁决，Claude Code 执行）｜关于关系 agent-harness `contrasts` agent-framewo…→agent-harness `uses` agent-framework｜不变｜冲突检测边层面问题裁决（2026-12-28）：边改为 agent-harness uses agent-framework｜校验 251d31bc
