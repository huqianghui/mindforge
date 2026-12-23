---
title: "Meta-Harness 的四步闭环是自动化 Harness 优化的核心"
id: feedback-loop-c02
tags:
  - wiki
  - claim
---

### Claim: Meta-Harness 的四步闭环是自动化 Harness 优化的核心
- **ID**：feedback-loop-c02
- **关于**：[[feedback-loop]]、[[agent-harness]]、[[meta-harness]]
- **关于关系**：[[meta-harness]] `implements` [[feedback-loop]]
- **来源**：[[2026-04-16-Meta-Harness]]
- **首次出现**：2026-04-16
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 实验论文｜2026-12-13｜支持｜[Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052)｜论文原文；阅读笔记见来源
  - 推断｜2026-04-16｜支持｜[[2026-04-16-Meta-Harness]]
- **复核**：2026-12-13 确认——依据：[Meta-Harness: End-to-End Optimization of Model Harnesses（arXiv 2603.28052v1 全文）](https://arxiv.org/abs/2603.28052) Figure 2：读取全部历史候选的代码、trace、分数 → 提出新 harness → 评测 → 日志写回文件系统并重复；Table 3（online text classification）中位准确率 scores-only 34.6、scores+summary 34.9、完整 trace 50.0（best 41.3 / 38.7 / 56.7）

> Propose → Evaluate → Log → Repeat 搜索循环将手工 Harness 迭代自动化。完整执行 trace 是不可替代的诊断信号（50.0% vs 仅分数的 34.6%）。

## 修改记录

- 2026-12-23 12:15｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 实验论文/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c97cf0a9
