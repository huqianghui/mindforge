---
title: "自动驾驶与具身智能两条产业线在世界模型层交汇——L2→L4 数据飞轮的裂缝必须靠 World Model + Simulation + RL 补"
id: world-model-c07
tags:
  - wiki
  - claim
---

### Claim: 自动驾驶与具身智能两条产业线在世界模型层交汇——L2→L4 数据飞轮的裂缝必须靠 World Model + Simulation + RL 补
- **ID**：world-model-c07
- **关于**：[[world-model]]、[[embodied-ai]]
- **关于关系**：[[world-model]] `part-of` [[embodied-ai]]
- **来源**：[[落地实践系列02：自动驾驶与世界模型]]
- **首次出现**：2026-09-20
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-20｜支持｜[[落地实践系列02：自动驾驶与世界模型]]

> 五代演进轴：Driving Model → Driving World Model → Physical World Model → WM+Policy+RL → General Physical Intelligence。L2 量产数据学的是 human driving distribution 而非"我该怎么开"，两分布不同——这是飞轮的裂缝，必须插入 WM+Simulation+RL 环节再由 L4 运营数据回流。驾驶数据的独特价值是天然自带 action（observation→action→consequence 三元组齐全，是训练 action-conditioned world model 的理想形态；对照 VITRA 需伪标注 action），但统计规律不等于因果理解——planning 级世界模型必须能做反事实推演。"懂世界"要拆三层：视觉语义/物理规律可迁移，action→consequence 绑定 embodiment——Cosmos 把适配层产品化为 pretrain→post-train 两段式。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 579877dc
