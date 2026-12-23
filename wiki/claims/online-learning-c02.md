---
title: "区分 Harness 与学习的硬标准——有没有改模型参数"
id: online-learning-c02
tags:
  - wiki
  - claim
---

### Claim: 区分 Harness 与学习的硬标准——有没有改模型参数
- **ID**：online-learning-c02
- **关于**：[[online-learning]]、[[agent-harness]]
- **关于关系**：[[online-learning]] `contrasts` [[agent-harness]]
- **来源**：[[控制论相关概念澄清]]
- **首次出现**：2026-04-17
- **最近更新**：2026-06-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-17｜支持｜[[控制论相关概念澄清]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 区分一个操作属于 harness 还是 learning 用一条非常硬的标准：**改没改模型参数**？prompt 改写、tool retry、memory/RAG、scratchpad/context injection、self-reflection 全是「❌不改参数 → harness（控制）」；LoRA 动态更新、online policy gradient、weight editing 才是「✅改参数 → learning」。由此推出 LLM Agent 里的「伪在线学习」：Memory+RAG / Scratchpad / Self-reflection 都只改输入上下文不改权重，本质是高级 harness 而非真学习。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.9→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 994974c6
