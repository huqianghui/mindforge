---
title: "GDN（Gated DeltaNet）= delta rule + 指数门控，仍属线性注意力家族"
id: hybrid-linear-attention-architecture-c02
tags:
  - wiki
  - claim
---

### Claim: GDN（Gated DeltaNet）= delta rule + 指数门控，仍属线性注意力家族
- **ID**：hybrid-linear-attention-architecture-c02
- **关于**：[[hybrid-linear-attention-architecture]]
- **来源**：[[线性注意力时代的推理架构系列01：Hybrid架构]]
- **首次出现**：2026-06-22
- **最近更新**：2026-06-22
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-22｜支持｜[[线性注意力时代的推理架构系列01：Hybrid架构]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：Gated DeltaNet GDN

> GDN = DeltaNet（用预测误差更新状态：`S_t = g_t·S_{t-1} + k_t⊗[β_t·(v_t − (g_t·S_{t-1})ᵀk_t)]`）+ 指数门控（gating/decay 控制旧状态保留多少）。delta rule 改善"写入什么"、gating 改善"遗忘多少"，提升记忆质量。但对推理框架而言，GDN 与 Mamba 共享同一关键属性：**循环状态、原地更新、无 token 级 KV**——这正是缓存难题的根源。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9cadaf5d
