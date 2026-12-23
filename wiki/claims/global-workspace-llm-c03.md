---
title: "五大功能特性验证 GWT 吻合——其中\"选择性参与\"最硬：移除 J-space 多步推理跌至近零"
id: global-workspace-llm-c03
tags:
  - wiki
  - claim
---

### Claim: 五大功能特性验证 GWT 吻合——其中"选择性参与"最硬：移除 J-space 多步推理跌至近零
- **ID**：global-workspace-llm-c03
- **关于**：[[global-workspace-llm]]
- **来源**：[[2026-07-23-语言模型中的全局工作空间]]
- **首次出现**：2026-07-23
- **最近更新**：2026-08-04
- **最近核实**：2026-07-23
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-23｜支持｜[[2026-07-23-语言模型中的全局工作空间]]
  - 实验论文｜2026-07-23｜支持｜[语言模型中的全局工作空间（Anthropic Research）](https://www.anthropic.com/research/global-workspace)｜论文原文
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Global Workspace J-space logit lens

> ① Reportability：J-space 内容可被模型口头报告；② Controllability：可指示模型"默想"某概念而不说出（silent thought 写入 J-space）；③ Internal reasoning：多跳推理的中间量（spider→ant 类推理链）在 J-space 中因果可寻；④ Flexible deployment：同一概念可同时向多个任务部署（France→China 平移同时改变多个下游行为）；⑤ Selective involvement：简单任务移除 J-space 影响很小，多步推理任务性能跌至接近零——J-space 恰好在"需要全局广播"的任务上不可或缺，与 GWT 对意识功能的预言（自动任务不需要工作空间、复合任务需要）一致。

## 修改记录

- 2026-12-23 13:06｜迁移（第 9 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f6c04258
