---
title: "method-agnostic 的定义是「换方法只换槽位，agent 与 reward 不改」"
id: method-agnostic-c01
tags:
  - wiki
  - claim
---

### Claim: method-agnostic 的定义是「换方法只换槽位，agent 与 reward 不改」
- **ID**：method-agnostic-c01
- **关于**：[[method-agnostic]]
- **来源**：[[Agent-Lightning系列02：框架全景]]
- **首次出现**：2026-06
- **最近更新**：2026-07-02
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：method-agnostic

> Agent Lightning 是一个 method-agnostic 的 agent 优化训练框架：换优化方法（APO↔SFT↔RL）只换 `algorithm` 槽位，agent 代码与 reward grader 一行不改。这把「升级优化能力」从"换框架/重写"降级为"换槽位"，是 method-agnostic 的核心承诺。
