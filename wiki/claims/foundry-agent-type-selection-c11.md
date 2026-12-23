---
title: "按\"loop 归谁\"分三类 agent——B 类（基于现成编码 harness）在作者眼里像 A、在运行时眼里像 C；真正的成本分界在 A 与 B 之间，Foundry 的 Prompt ≈ A、Hosted ≈ C，B 没有直接对应"
id: foundry-agent-type-selection-c11
tags:
  - wiki
  - claim
---

### Claim: 按"loop 归谁"分三类 agent——B 类（基于现成编码 harness）在作者眼里像 A、在运行时眼里像 C；真正的成本分界在 A 与 B 之间，Foundry 的 Prompt ≈ A、Hosted ≈ C，B 没有直接对应
- **ID**：foundry-agent-type-selection-c11
- **关于**：[[foundry-agent-type-selection]]、[[agent-harness]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订）、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> A 声明式：作者只写指令、选模型、挂 MCP 与知识源，loop 是平台的通用 loop，几百个 agent 可共用一个服务、需要执行代码再按需领沙箱。B 基于现成 harness：作者写 AGENTS.md、skills、MCP 配置，没有一行 loop 代码，但跑的 loop 需要文件系统和 shell，每会话独占一个沙箱。C 自写 loop：Agent Framework / LangGraph 打成镜像。B 与 C 每会话一个 Kata VM，成本与冷启动是另一个量级。kagent 1.x 的 Harness（`kagent` / `byo` / `codex` / `claude`）分别落在三类上；本系列参考实现本质上是一个只做 B 类的平台。这给本页"Runtime 归属"主线补了一个维度：Prompt + Copilot harness 一档是"Microsoft 跑 loop"的 B 类变体，而"用第三方编码 CLI 当 harness"的 B 类在 Foundry 内没有托管形态。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c8fac8cd
