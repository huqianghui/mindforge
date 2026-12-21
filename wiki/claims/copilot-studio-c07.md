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
- **最近更新**：2026-10-29
- **置信度**：0.8
- **状态**：active

> 误判过程：经 Work IQ 传 `agentId`，调用成功、格式正确、`agentId` 被回显、耗时变长，四条都"对"，但格式是调用方提示词要求的、回显对任意值成立、变慢可能只因允许上网——没有一条是只有 agent 才会产生的。复测用裸问题"澳大利亚的首都"：直接用 agent 时以 `RELATED: none` 结尾，经 Work IQ 五次都没有，与不传无法区分。最好建 agent 时就埋指纹。后续反例：这道题被写进记录实验的文章，文章又成了知识库 agent 的知识源，agent 引用它答出堪培拉——按知识库答不算违规，但题目从此失效；换题前先 `grep` 知识文件。方法本身属 [[generation-evaluation-separation]] 的"验证陈述纪律"在 agent 路由上的实例。
