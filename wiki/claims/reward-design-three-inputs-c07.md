---
title: "FinOps 语境下两本账同样成立：接收方验收分作历史可比业务口径不动，中圈优化 reward = 成功率 / 成本单设；RLVR 式客观分要尽可能多接，延迟稀疏处用规则校验 / PRM / 抽样复核作近端代理"
id: reward-design-three-inputs-c07
tags:
  - wiki
  - claim
---

### Claim: FinOps 语境下两本账同样成立：接收方验收分作历史可比业务口径不动，中圈优化 reward = 成功率 / 成本单设；RLVR 式客观分要尽可能多接，延迟稀疏处用规则校验 / PRM / 抽样复核作近端代理
- **ID**：reward-design-three-inputs-c07
- **关于**：[[reward-design-three-inputs]]、[[cost-per-task]]、[[process-reward-model]]、[[rlvr]]
- **关于关系**：[[cost-per-task]] `uses` [[reward-design-three-inputs]]；[[reward-design-three-inputs]] `constrains` [[rlvr]]
- **来源**：[[FinOps系列01：从token价格到任务花费]]、[[FinOps系列02：数据飞轮与RSI]]
- **首次出现**：2026-09-26
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-26｜支持｜[[FinOps系列01：从token价格到任务花费]]
  - 推断｜2026-09-26｜支持｜[[FinOps系列02：数据飞轮与RSI]]

> [[cost-per-task]] 的 success 字段由接收方判定（生产方不得自评），这份验收分逐字节不动作业务口径与历史比较基准；用于训练/优化的 reward 单独设计——可拆 judge、约束饱和分量、加确定性规则。不分家的后果是 Goodhart：把 cost per task 直接当优化目标，agent 学到省钱但降质（少验证、缩输出、模糊情况直接宣告完成），生产方看 cost 在降接收方看错误成本在升。三份输入之外补一条 FinOps 侧纪律：先把 reward 做稳再让轮子转快——客户侧 APO 摆动主因是评估噪声，同一 reward 进 RL/RSI 后噪声仍是第一大不稳定源，扩大评估集、同 prompt 多次采样取均值、拆 judge 降分母噪声要在加速内圈前完成。RLVR 式信号（对源单据规则校验、测试结果、对账结论）是"确定性规则分白送零噪声"的业务侧来源；其延迟与稀疏用 [[process-reward-model]] / 规则校验 / 抽样人工复核作近端代理。左栏桶（无 ground truth）只能 LLM judge + 抽样人工校准。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f44170b2
- 2026-12-25 14:23｜/edge-claims｜关于关系 cost-per-task `uses` reward-design-thre…→cost-per-task `uses` reward-design-thre…｜不变｜边 Claim 归位：RLVR 式客观分要尽可能多接（2026-12-25 第三轮，用户确认准则）｜校验 75c387d9
