---
title: "J-lens 用 ∂output/∂hidden 读\"准备说什么\"，突破 logit lens 的 embedding 相似度局限"
id: global-workspace-llm-c01
tags:
  - wiki
  - claim
---

### Claim: J-lens 用 ∂output/∂hidden 读"准备说什么"，突破 logit lens 的 embedding 相似度局限
- **ID**：global-workspace-llm-c01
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

> Logit lens 问隐藏状态"像哪个词"；J-lens 问"如果扰动这个隐藏状态，哪个输出 token 的概率变化最大"——即隐藏状态对输出的雅可比方向。二者的差异是"是什么"与"要做什么"的差异：一个 France-ready state 未必在 embedding 上接近 "France"，但对输出 "France" 的梯度最大。局限也来自定义：J-lens 是单 token 读出，而 J-space 存储的是方向/概念而非词——读出结果是概念的词汇投影，不是概念本身。

## 修改记录

- 2026-12-23 13:06｜迁移（第 9 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cb8269ab
