---
title: "Agent 行为回归是传统 CI 测不出的新回归类别——今天的门禁靠作者自我申报触发"
id: harness-engineering-c13
tags:
  - wiki
  - claim
---

### Claim: Agent 行为回归是传统 CI 测不出的新回归类别——今天的门禁靠作者自我申报触发
- **ID**：harness-engineering-c13
- **关于**：[[harness-engineering]]
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-14
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 第三方文章｜2026-12-13｜支持｜[microsoft/vscode#312854](https://github.com/microsoft/vscode/pull/312854)
  - 推断｜2026-07-14｜支持｜[[Agent=Model+Harness]]
- **复核**：2026-12-13 确认——依据：GitHub API 实查（2026-12-13）：microsoft/vscode 带 `~requires-eval-assessment` 标签的 PR 仍是 9 个（最新一个为 2026-05-23），其中 8 个由作者本人打标签、1 个（#316277）由 vs-code-engineering[bot] 打；[microsoft/vscode#312854](https://github.com/microsoft/vscode/pull/312854) 修 shell integration 中途断开导致的挂起，补的是 30 秒数据空闲回退（`30_000`），带该标签并已合并

> 模型没换、代码没 bug，但改一个工具 description、动一行 system prompt，agent 就可能整体变笨——单元测试全绿、产品体验回归。判断标准不是"改没改 prompt"而是"会不会改变 agent 感知到的世界"：microsoft/vscode#312854 只修终端 shell integration 挂起 bug（加 30 秒定时器）也要过评测门禁，因为终端是 `run_in_terminal` 的行为地基。实证（GitHub API 查证，截至 2026-07）：`~requires-eval-assessment` 标签的 9 个 PR 里 8 个由作者本人手打、仅 1 个由 bot 自动打——本质是**自我申报制**，依赖资深成员的直觉与团队文化。当改 harness 的主力变成 agent，约束需分层：L1 确定性路径规则（保召回）、L2 语义指令（AGENTS.md 自评）、L3 独立 reviewer agent（never self-approve）；成本不对称（漏报=回归上线，误报=多跑一轮评测）决定默认值应是"不确定时打标签"。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 第三方文章/支持、推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 02381e10
