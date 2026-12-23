---
title: "G2P 有三种实现方式，工程最常用 Hybrid 方案"
id: grapheme-to-phoneme-c01
tags:
  - wiki
  - claim
---

### Claim: G2P 有三种实现方式，工程最常用 Hybrid 方案
- **ID**：grapheme-to-phoneme-c01
- **关于**：[[grapheme-to-phoneme]]
- **来源**：[[Speech-Out深入：从G2P到SSML]]
- **首次出现**：2026-04-30
- **最近更新**：2026-04-30
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-30｜支持｜[[Speech-Out深入：从G2P到SSML]]
- **复核**：2026-11-07 长效——依据：库内无矛盾；查过 qmd/grep 关键词：G2P hybrid explicit implicit

> 显式 G2P（独立模块输出 phoneme，可控性强但增加延迟）、隐式 G2P（End-to-End TTS 内部完成，如 VITS/Tacotron，简单但发音不可控）、Hybrid（规则+字典+fallback G2P，最常见的工程选择）。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 23952a61
