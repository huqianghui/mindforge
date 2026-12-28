---
title: "研发方、后训练方、推理服务方、接入平台是四个不同角色——Foundry 上的视频模型由 fal 推理，fal 一段在 Microsoft 设施之外，Microsoft 的产品条款与 DPA 不覆盖它"
id: video-generation-model-c01
tags:
  - wiki
  - claim
---

### Claim: 研发方、后训练方、推理服务方、接入平台是四个不同角色——Foundry 上的视频模型由 fal 推理，fal 一段在 Microsoft 设施之外，Microsoft 的产品条款与 DPA 不覆盖它
- **ID**：video-generation-model-c01
- **关于**：[[video-generation-model]]
- **来源**：[[Media-Generation系列01：Foundry上的视频模型为什么经过fal]]
- **首次出现**：2026-11-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-24｜支持｜[[Media-Generation系列01：Foundry上的视频模型为什么经过fal]]
  - 官方文档｜2026-12-28｜支持｜[Fal models on Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/how-to/fal-ai-models/enable-fal-models)｜fal 服务运行在 Microsoft 设施之外，Product Terms 与 DPA 不适用
  - 官方文档｜2026-12-28｜支持｜[MiniMax H3 Max | fal](https://fal.ai/minimax-h3-max)｜H3 Max 是 fal 在开放权重 H3 上后训练的版本
  - 官方文档｜2026-12-28｜限定｜[fal 模型目录](https://api.fal.ai/v1/models?q=magi)｜MAGI-2 现已在 fal 上有三个活跃端点，"开放权重不等于进平台"的反例需要更新
- **复核**：2026-12-28 修订——依据：[Fal models on Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/how-to/fal-ai-models/enable-fal-models)、[MiniMax H3 Max | fal](https://fal.ai/minimax-h3-max)、[fal 模型目录](https://api.fal.ai/v1/models?q=magi)

> 分发路线也分开了：MiniMax 缺内容分发体系而走开放权重，字节把 Seedance 留在自家产品里；这决定了 H3 能经 fal 进入 Foundry，而同样开放权重的 MAGI-2 在 2026-11-24 时 fal 上还没有端点（2026-11-30 起已上线，但 Foundry 目录里仍是原来五个模型）——开放权重只是进平台的前提之一。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3734ea02
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Fal models on Micros…；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：核心判断被 Learn 官方页原文逐字证实（fal 运行在 Microsoft 设施之外，Product Terms 与 DPA 不适用）；H3 Max 是 fal 在开放权重 H3 上做的后训练版本也在 fal 官网核到。但正文里"MAGI-2 Preview 在 fal 上没有端点"已过期：fal 目录里现在有 sand-ai/magi-2 的文生、图生、参考生视频三个活跃端点（2026-11-30 上线）。｜校验 b6d46f81
