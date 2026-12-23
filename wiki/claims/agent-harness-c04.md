---
title: "Harness 不单列一层——Framework 是材料、Harness 是成品，Runtime 把它当作可替换的进程托管"
id: agent-harness-c04
tags:
  - wiki
  - claim
---

### Claim: Harness 不单列一层——Framework 是材料、Harness 是成品，Runtime 把它当作可替换的进程托管
- **ID**：agent-harness-c04
- **关于**：[[agent-harness]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]、[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]

> 用 LangGraph 写完 loop、规划、工具调用、审批就得到一个 harness；Claude Code、Codex 是别人搭好的 harness。最好的佐证来自 Runtime 一侧：kagent 的 Agent 资源有 Harness 字段，可选自带 Go / Python ADK、Claude Code、Codex 或自定义镜像；Agent Substrate 声明"适配任何 framework 或 harness"。Harness Engineering 是贯穿 Framework 与 Runtime 的工程方法，不是一个部署层次。与 [[harness-engineering]] 已有的"framework 是 dev-time 工具包、harness 是 run-time 实体""Harness 面向 model、Runtime 面向 infra"两条 Claim 一致，这里补的是 Runtime 视角的证据。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9afd985a
