---
title: "快慢两层循环 + 三个 split——step 级接受门用 D_sel，epoch 末诊断用 D_tr"
id: skillopt-c02
tags:
  - wiki
  - claim
---

### Claim: 快慢两层循环 + 三个 split——step 级接受门用 D_sel，epoch 末诊断用 D_tr
- **ID**：skillopt-c02
- **关于**：[[skillopt]]
- **来源**：[[2026-07-01-SkillOpt]]
- **首次出现**：2026-07-01
- **最近更新**：2026-07-01
- **最近核实**：2026-07-01
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-01｜支持｜[[2026-07-01-SkillOpt]]
  - 实验论文｜2026-07-01｜支持｜[SkillOpt: A Systematic Controllable Text-Space Optimizer for Agent Skills](https://arxiv.org/html/2605.23904v2)｜论文原文；阅读笔记见来源
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：SkillOpt 快慢循环

> SkillOpt 是一快一慢两层嵌套循环。**快层（step）**：每步 propose ≤`L_t` 条编辑 → 在 held-out `D_sel` 过接受门 → 收/退。**慢层（epoch 末）**：在 `D_tr` 重采样上对比"上一版 skill vs 当前版 skill"做四分类纵向诊断（improvements/regressions/persistent failures/stable successes）→ 写 slow-field / meta → **该候选仍要过 `D_sel` 接受门**才落地。两个关键澄清：① 慢层读的是"快层的净结果"（新旧 skill 行为差），不是"快层的编辑过程"；② gate 在两层都有，慢层不是"绕过验证的特权写入"，而是"换个信息源再 propose 一次，纪律照旧"。三个 split：`D_tr`（跑 rollout/反射提编辑）、`D_sel`（held-out 接受门）、`D_test`（最终评测不参与优化）。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、实验论文/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4f54eb6a
