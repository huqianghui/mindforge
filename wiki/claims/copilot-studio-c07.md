---
title: "判断回答确实来自某个 agent，要用只有 agent 指令才会产生的指纹，问不带格式要求的裸问题，并设\"直接用 agent\"\"不经过 agent\"两组对照；挂了知识源的 agent，拒答测试题要先确认不在资料里"
id: copilot-studio-c07
tags:
  - wiki
  - claim
---

### Claim: 判断回答确实来自某个 agent，要用只有 agent 指令才会产生的指纹，问不带格式要求的裸问题，并设"直接用 agent""不经过 agent"两组对照；挂了知识源的 agent，拒答测试题要先确认不在资料里
- **ID**：copilot-studio-c07
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列07：如何确认是Agent在回答]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
- **首次出现**：2026-10-28
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-28｜支持｜[[Copilot-Studio系列07：如何确认是Agent在回答]]｜步骤：指纹 + 直接用 agent / 待测路径 / 不经 agent 三组对照，查出 agentId 被忽略
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
  - 推断｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
  - 本人实测｜2026-12-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]｜n=3：ExecuteCopilotAsyncV2 三组只差 notificationUrl 一个字段，两次成功回答都以 agent 指令规定的 RELATED: none 结尾，据此判定是 agent 在答；Work IQ 传 agentId 时 agent 从未接手的结论不变（Work IQ Copilot MCP 仍是预览）
- **复核**：2026-12-28 确认——依据：[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]

> 误判过程：经 Work IQ 传 `agentId`，调用成功、格式正确、`agentId` 被回显、耗时变长，四条都"对"，但格式是调用方提示词要求的、回显对任意值成立、变慢可能只因允许上网——没有一条是只有 agent 才会产生的。复测用裸问题"澳大利亚的首都"：直接用 agent 时以 `RELATED: none` 结尾，经 Work IQ 五次都没有，与不传无法区分。最好建 agent 时就埋指纹。后续反例：这道题被写进记录实验的文章，文章又成了知识库 agent 的知识源，agent 引用它答出堪培拉——按知识库答不算违规，但题目从此失效；换题前先 `grep` 知识文件。方法本身属 [[generation-evaluation-separation]] 的"验证陈述纪律"在 agent 路由上的实例。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ac04ebe0
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 22bbde5d
- 2026-12-28 15:18｜/revalidate｜最近更新 2026-10-29→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 确认——依据：Copilot-Managed-Runti…；新增证据 本人实测/支持｜状态 stale→active｜确认：12-28 复测再次用同一套指纹 + 对照判定 agent 是否接手，方法成立；核心是自己的实验，改为实测经验类｜校验 57c3711b
