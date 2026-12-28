---
title: "同平台五个模型的参数与价格并不按\"快 / 精\"线性排列——LTX Fast 的分辨率与时长上限比 Pro 大但 20 秒与 4K 不能同时取，同为 1080p 的 10 秒视频从 0.8 到 1.7 美元"
id: video-generation-model-c03
tags:
  - wiki
  - claim
---

### Claim: 同平台五个模型的参数与价格并不按"快 / 精"线性排列——LTX Fast 的分辨率与时长上限比 Pro 大但 20 秒与 4K 不能同时取，同为 1080p 的 10 秒视频从 0.8 到 1.7 美元
- **ID**：video-generation-model-c03
- **关于**：[[video-generation-model]]
- **来源**：[[Media-Generation系列02：五个视频模型对比]]
- **首次出现**：2026-11-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-24｜支持｜[[Media-Generation系列02：五个视频模型对比]]
  - 官方文档｜2026-12-28｜支持｜[Fal models on Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/how-to/fal-ai-models/enable-fal-models)｜Fast 2160p / 20 秒、Pro 1080p / 10 秒；仅 H3 Max 支持 reference-to-video
  - 官方文档｜2026-12-28｜支持｜[fal in Microsoft Foundry 公告](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/building-the-next-generation-of-multimodal-ai-experiences-with-fal-in-microsoft-/4570032)｜10 秒 1080p：Turbo 0.80、LTX Fast 1.30、H3 Max 1.60、LTX Pro 1.70 美元
- **复核**：2026-12-28 确认——依据：[Fal models on Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/how-to/fal-ai-models/enable-fal-models)、[fal in Microsoft Foundry 公告](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/building-the-next-generation-of-multimodal-ai-experiences-with-fal-in-microsoft-/4570032)

> H3 Max 是唯一有 Reference-to-Video 的模型，参考素材是身份和动作约束，而不是首帧或原片；同一个模型在厂商、fal、Foundry 有三份能力清单。厂商公布的出片速度多是推理时间，不能当端到端延迟。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a0ae4322
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Fal models on Micros…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Learn 的参数表与微软公告的价格表都与正文一致：Fast 上限 2160p / 20 秒，Pro 为 1080p / 10 秒；10 秒 1080p 的价格 0.80、1.30、1.60、1.70 美元；H3 Max 是唯一有参考生视频的模型。｜校验 7e1278b8
