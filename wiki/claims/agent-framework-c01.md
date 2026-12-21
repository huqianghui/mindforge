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
- **置信度**：0.8
- **状态**：active

> LangGraph（Thread / Checkpointer / Store）、Google ADK（SessionService / MemoryService）、Microsoft Agent Framework（AgentSession / Context Provider）都原生提供 Session 与 State，所以看到"Session 管理"不能就归到 Runtime。真正的分界是：Framework 定义状态长什么样、什么时候存、怎么恢复；Runtime 提供让这些逻辑可靠的环境——存储在哪、进程被杀了谁拉起、两个用户的会话怎么隔离。判别法：问这个能力"换一个 Runtime 还在不在"——换集群仍成立的（状态结构、编排逻辑）属 Framework，换环境要重配的（存储、隔离、网络）属 Runtime。有官方文档支撑（三个框架的 API 名称可核对）。
