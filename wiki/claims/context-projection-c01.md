---
title: "Context 不等于 State——这是所有 Context 爆炸的根因"
id: context-projection-c01
tags:
  - wiki
  - claim
---

### Claim: Context 不等于 State——这是所有 Context 爆炸的根因
- **ID**：context-projection-c01
- **关于**：[[context-projection]]、[[context-explosion]]
- **关于关系**：[[context-projection]] `addresses` [[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局]]
- **首次出现**：2026-03-22
- **最近更新**：2026-04-17
- **置信度**：0.9
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 所有 GSD / Superpowers / OpenSpec 系统都有一个隐含错误假设：context = state。正确做法：state → 外部存储（结构化），context → 按需投影（projection）。
