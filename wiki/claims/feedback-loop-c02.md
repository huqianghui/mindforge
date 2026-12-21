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
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-12-13 确认——依据：[Meta-Harness: End-to-End Optimization of Model Harnesses（arXiv 2603.28052v1 全文）](https://arxiv.org/abs/2603.28052) Figure 2：读取全部历史候选的代码、trace、分数 → 提出新 harness → 评测 → 日志写回文件系统并重复；Table 3（online text classification）中位准确率 scores-only 34.6、scores+summary 34.9、完整 trace 50.0（best 41.3 / 38.7 / 56.7）

> Propose → Evaluate → Log → Repeat 搜索循环将手工 Harness 迭代自动化。完整执行 trace 是不可替代的诊断信号（50.0% vs 仅分数的 34.6%）。
