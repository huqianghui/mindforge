---
title: "三层按三个问题划分；Framework 与 Runtime 的边界是\"逻辑 vs 设施\"，不是\"有没有 Session\""
id: agent-framework-c01
tags:
  - wiki
  - claim
---

### Claim: 三层按三个问题划分；Framework 与 Runtime 的边界是"逻辑 vs 设施"，不是"有没有 Session"
- **ID**：agent-framework-c01
- **关于**：[[agent-framework]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]

> LangGraph（Thread / Checkpointer / Store）、Google ADK（SessionService / MemoryService）、Microsoft Agent Framework（AgentSession / Context Provider）都原生提供 Session 与 State，所以看到"Session 管理"不能就归到 Runtime。真正的分界是：Framework 定义状态长什么样、什么时候存、怎么恢复；Runtime 提供让这些逻辑可靠的环境——存储在哪、进程被杀了谁拉起、两个用户的会话怎么隔离。判别法：问这个能力"换一个 Runtime 还在不在"——换集群仍成立的（状态结构、编排逻辑）属 Framework，换环境要重配的（存储、隔离、网络）属 Runtime。有官方文档支撑（三个框架的 API 名称可核对）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5f4a5918
