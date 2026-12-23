---
title: "局部代理指标被当成最终目标，优化器会找到代理改善、目标反转的路——马自达车头面板局部总压损失降 12.8%，整车高精度仿真总阻力反而上升；用代理模型加速评估同样会被钻空子"
id: reward-design-three-inputs-c08
tags:
  - wiki
  - claim
---

### Claim: 局部代理指标被当成最终目标，优化器会找到代理改善、目标反转的路——马自达车头面板局部总压损失降 12.8%，整车高精度仿真总阻力反而上升；用代理模型加速评估同样会被钻空子
- **ID**：reward-design-three-inputs-c08
- **关于**：[[reward-design-three-inputs]]
- **来源**：[[GPT-6.3-Astra升级背后的后训练逻辑]]
- **首次出现**：2026-12-16
- **最近更新**：2026-12-18
- **最近核实**：2026-12-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-16｜支持｜[How Mazda and OpenAI are rethinking automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra)｜OpenAI 官方发布
  - 推断｜2026-12-16｜支持｜[[GPT-6.3-Astra升级背后的后训练逻辑]]

> 2026-12-18 打开 OpenAI 博客 [How Mazda and OpenAI are rethinking automotive design with Astra](https://openai.com/index/mazda-openai-automotive-design-astra) 全文核对：Astra 约 24 小时试了几十种 face upper（连接格栅与引擎盖的面板）形状，在 OpenFOAM 车头仿真里找到局部总压损失比量产件低 12.8% 的方案，安装点不变、外扩受限；马自达用 STAR-CCM+ 做整车瞬态仿真后，车头改善保住了，整车阻力上升——车头气流保留更多能量，被导到车身两侧卷进车尾、扰乱尾流，车尾新增阻力超过车头收益。之后改为 4 组、每组 4 个 agent（未发布的内部模型）按车身区域分工、共享留言板，较长 OpenFOAM 仿真估计降阻 9.3%（仍是仿真估计）。博客也写了下一个坑：用代理模型（surrogate）预测性能后可在 4 小时内试 1,200 多个设计，但 agent 可能找到利用代理误差而非真正改善气动的设计。这是"两本账分家"放大到整车物理的版本：优化用的局部指标与验收用的整车指标不是一回事，代理越便宜，越要定期回到高保真验收对账。

## 修改记录

- 2026-12-23 12:03｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c3f66da3
