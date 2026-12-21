---
title: "校准是相对参照物的统计性质——proper scoring rule 在群体上让\"报告真实概率\"成为唯一最优，单条样本上不存在\"自信\""
id: confidence-calibration-c01
tags:
  - wiki
  - claim
---

### Claim: 校准是相对参照物的统计性质——proper scoring rule 在群体上让"报告真实概率"成为唯一最优，单条样本上不存在"自信"
- **ID**：confidence-calibration-c01
- **关于**：[[confidence-calibration]]
- **来源**：[[TypeSafe-Jev：可校准的决策原语]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.8
- **状态**：active

> "训模型对答案的自信"与"和结果对比"不是两条路——前者是通过后者在群体上实现的。用 log loss / Brier score 对大量样本优化，最小化损失的唯一办法就是报告真实概率；报 0.99 而实际只有九成对会被惩罚，报 0.9 才最优。所以问题从来不是"训自信还是比 ground truth"，而是"拿什么当结果来比"。同一句 "I don't want this subscription" 的真实结果只有一个（cancellation），但正确的概率不是 1.0，因为相似句子里有一部分其实是要退款——校准的对象是"大量相似样本的频率"，单个硬标签给不出概率。（经典统计结论，文章为讨论整理，与公开资料一致）
