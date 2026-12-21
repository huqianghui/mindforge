---
title: "ROI 必须站在接收方算——\"成功\"的判定归接收方，验收口径与优化口径分开"
id: cost-per-task-c03
tags:
  - wiki
  - claim
---

### Claim: ROI 必须站在接收方算——"成功"的判定归接收方，验收口径与优化口径分开
- **ID**：cost-per-task-c03
- **关于**：[[cost-per-task]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> 生产方视角："返回了结果、没报错、token 很少"=完成得很便宜；接收方视角："能不能直接用、改的时间是否比自己写还长"才是完成。slide 把 Slop/Spam 放在 Too good to be true 栏正是警告：站生产方它最便宜，站接收方价值为负。工程含义两条：① 成功判定归接收方不归生成方——与 [[generation-evaluation-separation]] 同一原则；② 验收分逐字节不动作历史可比业务口径，优化用 reward 单独设计——[[reward-design-three-inputs]] 的"两本账"在 FinOps 语境同样成立；不分家的后果是 Goodhart（cost per task 直接当 RSI 目标会学到省钱但降质：少验证、缩输出、模糊情况直接宣告完成，错误暴露有延迟）。
