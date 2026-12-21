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

### Claim: Agent Loop 核心只需 30 行 Python
- **ID**：agent-loop-architecture-c01
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：shareAI-lab/learn-claude-code 与 mini-claude-code README 仍以 while 循环（stop_reason!=tool_use 返回，否则执行工具并回灌）为核心：https://github.com/shareAI-lab/learn-claude-code

> while 循环 + model 调用 + 工具执行 + 结果回灌，"One loop & Bash is all you need"。

### Claim: Tool Dispatch 模式——添加新工具只需往 dispatch map 加一行
- **ID**：agent-loop-architecture-c02
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：mind1949 镜像 README 的 s02 motto 'Adding a tool means adding one handler'；官方仓库 s02_tool_use 仍是 stable tool dispatch layer：https://github.com/shareAI-lab/learn-claude-code

> agent loop 本身一字不改，这是 Tool Dispatch 模式的核心优势。

### Claim: TodoWrite 是 harness "行为纠偏"能力的首次展现
- **ID**：agent-loop-architecture-c03
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：官方仓库 s05_todo_write / 旧版 s03 TodoWrite 仍在（https://github.com/shareAI-lab/learn-claude-code）；但『连续 3 轮提醒』等细节本轮未在 README 层面核实

> **现行结论（2026-11-07 修订）**：TodoWrite 仍是 planning 机制（现仓库章节为 s05_todo_write，旧 12-session 版为 s03），提醒阈值细节标注未复核
>
> 以下为原记录：
> 引入任务追踪后，model 被强制同一时间只有一个 in_progress 任务；连续 3 轮不调用 todo 工具时系统自动注入提醒。

### Claim: learn-claude-code 的 12 session 分三梯队
- **ID**：agent-loop-architecture-c04
- **来源**：[[Claude-Code系列02：learn-claude-code|learn-claude-code]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：官方仓库现为 s01–s17（含 s15 integrated harness、s16 workflow runtime、s17 goal loop），旧 12 课保留在 agents/ 与 docs/ 过渡目录：https://github.com/shareAI-lab/learn-claude-code；另见 wytheglobal 备份 README（2026.04.14 版 s00–s19 分章）

> **现行结论（2026-11-07 修订）**：旧 12 session 三梯队分法仍可作历史描述，但上游已重构为 s01–s17（含权限、hooks、MCP/plugin、workflow runtime、goal loop），需注明版本差异并重写梯队划分
>
> 以下为原记录：
> 基础层（Agent 能做什么）、隔离层（怎么管理注意力）、协作层（多 Agent 怎么协同），对应 Claude Code 从 Agent Loop 到 Teams/Worktree 的完整机制。

### Claim: action loop 是 agent loop 在 GUI 操作域的实例化——观察对象换成屏幕状态、动作换成 UI 事件
- **ID**：agent-loop-architecture-c05
- **来源**：[[Computer-Use与Browser-Use系列三：自己实现]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：Browserless 文档（https://docs.browserless.io/ai-integrations/computer-use/openai-computer-use）描述同一循环：发任务→执行 actions→回传截图→循环至无 computer_call；Playwright 作 handler 背后的执行环境。第三方文档，OpenAI 官方页本轮未提取

> Computer Use 的 action loop（截图 → 模型返回 action JSON → handler 执行 → 截取新状态回传）与 agent loop 的 while 循环同构：都是"模型判断 + 执行 + 结果回灌"。区别仅在实例化域——观察从工具返回值变成截图/DOM/Accessibility Tree，动作从 API 调用变成 click/type/scroll。关键分层认知：模型返回的 action 只是协议（不会自己执行），**action handler 是使用者要写的翻译层**，Playwright/xdotool 只是 handler 背后的执行环境。"One loop & Bash is all you need" 在 GUI 域的对应物是 "One loop & screenshot+click is all you need"——loop 骨架不变，工具面变了。

### Claim: agent loop 的物理域实例化——分层多频率控制回路：三档频率来自时间尺度分离，五个本质分野
- **ID**：agent-loop-architecture-c06
- **来源**：[[机器人系统系列02：Agent循环的物理形态]]、[[落地实践系列03：分层选型决策]]、[[VLA系列04：π0、FAST与Hi-Robot]]、[[VLA系列05：π0.5与实时分块]]
- **首次出现**：2026-09-18
- **最近更新**：2026-09-25
- **置信度**：0.7
- **状态**：active

> 软件 Agent 的单个 while 循环在具身系统里被物理时间拆成三层嵌套：任务层 0.1–1Hz（最像软件 loop）/策略层 10–50Hz（VLA/扩散策略）/控制层 100–1000Hz（经典控制器，通常没有模型），外加绕开模型的独立安全监视器。频率由该层对付的物理过程时间尺度决定、允许计算量与频率成反比、相邻层约 10 倍 time-scale separation。五个本质分野：**结束信号来源**（软件 loop 模型自宣告结束 vs 外部验证）、时间角色（回合制 vs 实时异步）、工具性质（确定性 vs 概率性技能）、观测性质、安全边界位置（安全层独立于模型）——"软件 Agent 的 loop 是模型驱动、回合制、确定性工具、自宣告结束；具身的 loop 是分层多频率、实时异步、概率性技能、外部验证结束、安全层独立于模型"。部署侧数据点：GR00T Policy Server TensorRT 加速 H100 11.7→35.9Hz 恰落策略层窗口；π0 三个频率口径分解（块生成延迟 73ms ≠ 调用速率 ≠ 控制频率 50Hz ≠ 重规划 1.25Hz）；Hi Robot 系统 2 约 1s 或语言反馈触发/系统 1 高频出块——实时语言反馈成一等输入（物理域 barge-in）。VLA"块内一次联合生成+块间拿 observation 重规划"与软件 loop 同构，区别只在频率与代价；RTC"边执行边生成"与流式工具调用/speculative execution 同构。这是继 Computer Use action loop（08-30）后第二个跨域实例化。


### Claim: agent loop 不是什么——exploration policy/搜索编排不在现有 coding agent 的 harness 里
- **ID**：agent-loop-architecture-c07
- **来源**：[[2026-09-22-Dream-RSI]]
- **首次出现**：2026-09-22
- **最近更新**：2026-09-25
- **置信度**：0.6
- **状态**：active

> 给"agent loop 是什么"补边界：Claude Code/OpenCode 的 harness 是**单轨执行器**——提供 loop、session、context 压缩、记忆、权限、沙箱，不含并行候选、分支比较、预算分配；探索决策隐式混在 LLM 的"下一步做什么"里；plan mode 是权限门不是搜索。Dream-RSI 的 exploration policy 是在 coding agent 之外新加的编排层（两层结构：Policy Developer Agent 改 Discovery Agent 的"指挥方式"），使探索 explicit and programmable；日常对应物是 fan-out + pick-the-winner 的分发脚本。（论文初读，置信度留低）

### Claim: 一个请求不是一次模型调用而是一段多轮运行——继续的原因有三种：要调工具、输出被截断要恢复、上下文超限要压缩；工具层分路由表和控制面两层
- **ID**：agent-loop-architecture-c08
- **来源**：[[Claude-Code系列01：核心概念与设计哲学]]
- **首次出现**：2026-04-16
- **最近更新**：2026-11-24
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论

> Claude Code 的循环是"组装上下文 → 发给模型 → 返回文本或 tool_use → 执行工具、结果写回 messages → 继续"，状态是 messages、轮次、工具运行环境。循环继续不只因为 tool_use，还有 max_tokens 截断后的恢复和上下文超限后的压缩。简单任务通常 1~3 轮，复杂任务 10~50 轮以上，轮数越多上下文越大，越容易触发压缩丢信息。循环本身不做任何智能决策（不判断该不该调工具、任务是否完成），决策全交给模型，这是它和传统工作流引擎的根本区别。工具层两层：路由表只做"工具名到处理函数"的查表，新增工具不改循环；控制面决定怎么执行——路径安全检查、Bash 在沙箱里跑、写操作要用户确认、并发安全分区（安全的批量并行、排他的串行）。代价是模型自己选工具，会在不需要时过度读文件，也会在需要时跳过验证直接回答。

## 冲突与演进

- 2026-11-24：/extract-knowledge 厚度补抽 Claude Code 系列 01：新增"多轮运行的三种继续原因与工具层两层"一条。
- 2026-08-30：注入 action loop 实例化 Claim（Computer Use 系列三），4 月 stale 页注入 active 新证据——agent loop 范式获得 GUI 操作域的跨域验证。
- 2026-11-07：/revalidate 全库复核（证据分类）——确认 3

## 关联概念

- [[harness-engineering]] — `part-of` Agent Loop 是 Harness 的运行时核心
- [[cybernetics-agent-design]] — `implements` Agent Loop 是控制论负反馈机制的工程载体

## 来源日记

- [[Claude-Code系列02：learn-claude-code|learn-claude-code]] — Agent Loop 架构完整拆解
- [[Claude-Code系列01：核心概念与设计哲学]] — 循环的继续原因、工具路由表与控制面
