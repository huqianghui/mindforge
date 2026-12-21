---
title: "所有框架共享错误假设 context = state"
id: context-explosion-c05
tags:
  - wiki
  - claim
---

### Claim: 所有框架共享错误假设 context = state
- **ID**：context-explosion-c05
- **关于**：[[context-explosion]]
- **来源**：[[Vibe-Coding系列05：大项目落地困局|Vibe Coding系列05]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过：wiki/ paper/ Notes/ 中同主题页与来源文章 git log，2026-04 后仅有标题精简/链接格式类改动，无反向结论）

> 正确做法应是 state 外部存储 + context 按需投影（projection）。
