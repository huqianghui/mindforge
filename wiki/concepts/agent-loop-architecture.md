---
title: "Agent Loop Architecture"
created: "2026-04-13"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - architecture
  - claude-code
aliases:
  - "Agent Loop"
  - "Agent 循环架构"
related:
  - "[[cybernetics-agent-design]]"
  - "[[harness-engineering]]"
---

# Agent Loop Architecture

## 摘要

Agent Loop 是所有 AI Agent 的运行时核心——一个 while 循环执行 model 调用 + 工具执行 + 结果回灌的过程。核心只需约 30 行代码，"One loop & Bash is all you need"。Claude Code 的 learn-claude-code 课程将其分为基础层、隔离层、协作层三个梯队，对应从单 Agent 到 Teams/Worktree 的完整机制。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-loop-architecture-c01]] Agent Loop 核心只需 30 行 Python（可用 · active）
- [[agent-loop-architecture-c02]] Tool Dispatch 模式——添加新工具只需往 dispatch map 加一行（可用 · active）
- [[agent-loop-architecture-c03]] TodoWrite 是 harness 的 planning 机制（可用 · active）
- [[agent-loop-architecture-c04]] learn-claude-code 已重构为 s01–s17，原三梯队划分需重写（可用 · active）
- [[agent-loop-architecture-c05]] action loop 是 agent loop 在 GUI 操作域的实例化——观察对象换成屏幕状态、动作换成 UI 事件（可用 · active）
- [[agent-loop-architecture-c06]] agent loop 的物理域实例化——分层多频率控制回路：三档频率来自时间尺度分离，五个本质分野（待验证 · active）
- [[agent-loop-architecture-c07]] agent loop 不是什么——exploration policy/搜索编排不在现有 coding agent 的 harness 里（待验证 · active）
- [[agent-loop-architecture-c08]] 一个请求不是一次模型调用而是一段多轮运行——继续的原因有三种：要调工具、输出被截断要恢复、上下文超限要压缩；工具层分路由表和控制面两层（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-sandbox-c08]] 把 agent 本身和它执行的代码分开选粒度——受信的 agent loop 走轻粒度，不可信代码按执行次数借 VM 沙箱（适用范围：自写 loop 且不处理大量不可信内容；多租户编码 harness 见下一条）（可用 · active）
- [[claude-code-agent-subagent-c04]] Teammate 对应官方的 Agent teams：队友有独立上下文、可以互发消息、共享任务列表，由 lead 协调；名字加 JSONL 收件箱的做法是教学实现（可用 · active）
- [[computer-use-c03]] action loop 是 agent loop 在 GUI 操作域的实例化——协议层/翻译层/执行层分离，官方只给协议不给执行器（可用 · active）
- [[react-paradigm-c02]] ReAct 是 Agent Loop 的最小完备形式（待验证 · active）

**说明本页关联的 Claim**

- [[claude-code-agent-subagent]] `uses` 本页：[[claude-code-agent-subagent-c04]]
- [[computer-use]] `extends` 本页：[[computer-use-c03]]
- [[react-paradigm]] `implements` 本页：[[react-paradigm-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽 Claude Code 系列 01：新增"多轮运行的三种继续原因与工具层两层"一条。
- 2026-08-30：注入 action loop 实例化 Claim（Computer Use 系列三），4 月 stale 页注入 active 新证据——agent loop 范式获得 GUI 操作域的跨域验证。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 3

## 关联概念

- [[harness-engineering]] — `part-of` Agent Loop 是 Harness 的运行时核心
- [[cybernetics-agent-design]] — `implements` Agent Loop 是控制论负反馈机制的工程载体
- [[negative-feedback]] — `implements` 工具结果带回偏差信号（测试失败、报错）时，这一轮就是一次负反馈修正

## 来源日记

- [[Claude-Code系列02：learn-claude-code|learn-claude-code]] — Agent Loop 架构完整拆解
- [[Claude-Code系列01：核心概念与设计哲学]] — 循环的继续原因、工具路由表与控制面

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-loop-architecture `part-of` harness-engineering｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 16087440
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-loop-architecture]] `implements` [[cybernetics-agent-design]]｜—｜批准关系 [[agent-loop-architecture]] `implements` [[cybernetics-agent-design]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 16087440
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜新增关系 agent-loop-architecture `implements` negative-feedback｜—｜批准关系 [[agent-loop-architecture]] `implements` [[negative-feedback]]：用户裁决反向：原 negative-feedback uses agent-loop-architecture（2026-12-28 /evolve-wiki 逐条确认）｜校验 1eb30ca7
