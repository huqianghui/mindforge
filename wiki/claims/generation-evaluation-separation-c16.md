---
title: "agent 路由域实例——\"调用成功、格式正确、参数回显\"都不能证明某个 agent 接手了；要用只有它才会产生的指纹、问裸问题、设两组对照，且测试题要先确认不在被测方的资料里"
id: generation-evaluation-separation-c16
tags:
  - wiki
  - claim
---

### Claim: agent 路由域实例——"调用成功、格式正确、参数回显"都不能证明某个 agent 接手了；要用只有它才会产生的指纹、问裸问题、设两组对照，且测试题要先确认不在被测方的资料里
- **ID**：generation-evaluation-separation-c16
- **关于**：[[generation-evaluation-separation]]
- **来源**：[[Copilot-Studio系列07：如何确认是Agent在回答]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]、[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent的误判与跑通]]
- **首次出现**：2026-10-28
- **最近更新**：2026-10-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列07：如何确认是Agent在回答]]
  - 推断｜2026-10-28｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
  - 推断｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]

> 经 Work IQ 传 `agentId` 调 Copilot Studio agent 曾被判可行并上线：格式是调用方提示词要求的（生成方自己产出了"证据"）、`agentId` 对任意值回显、变慢另有解释——评估方读的全是生成方能伪造的信号。纠正法：选 agent 指令才会产生的指纹（`RELATED` 行）、去掉提示词里的格式要求、在"直接用 agent / 待测路径 / 不经过 agent"三处问并按矩阵判读，结论 `agentId` 被忽略。后续反例补一条纪律：被测方挂了知识源时，"资料外问题"可能已被写进资料（本库的实验记录又成了知识库 agent 的知识源，agent 合法答出），测试题要先 grep 知识文件。属"有能力执行 vs 本次确实执行"分开陈述的同族。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8c2fcab5
- 2026-12-28 14:37｜人工（用户确认，Claude Code 执行）｜来源 Copilot-Studio系列07：如何确认是Agent在回答、Copilo…→Copilot-Studio系列07：如何确认是Agent在回答、Copilo…｜不变｜来源文章改名：系列 10 标题按 2026-12-28 复测改为《调用 Copilot Studio Agent 的误判与跑通》；证据项出处保留旧名（文章 frontmatter 加 aliases 解析）｜校验 ba204656
