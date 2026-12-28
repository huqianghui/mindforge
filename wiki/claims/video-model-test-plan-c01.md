---
title: "视频模型的成本要按抽卡率折算成\"每条可用视频的成本\"再比，时间只用端到端——单价与推理时间都会误导选型"
id: video-model-test-plan-c01
tags:
  - wiki
  - claim
---

### Claim: 视频模型的成本要按抽卡率折算成"每条可用视频的成本"再比，时间只用端到端——单价与推理时间都会误导选型
- **ID**：video-model-test-plan-c01
- **关于**：[[video-model-test-plan]]、[[video-generation-model]]
- **关于关系**：[[video-model-test-plan]] `part-of` [[video-generation-model]]
- **来源**：[[Media-Generation系列03：视频模型的测试方案]]、[[Media-Generation系列02：五个视频模型对比]]
- **首次出现**：2026-11-24
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-24｜支持｜[[Media-Generation系列03：视频模型的测试方案]]
  - 推断｜2026-11-24｜支持｜[[Media-Generation系列02：五个视频模型对比]]
  - 官方文档｜2026-12-28｜支持｜[fal in Microsoft Foundry 公告](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/building-the-next-generation-of-multimodal-ai-experiences-with-fal-in-microsoft-/4570032)｜同为 1080p 的 10 秒视频单价差约 2.1 倍（0.80 对 1.70 美元），说明单价会误导选型
  - 官方文档｜2026-12-28｜支持｜[MiniMax H3 Max | fal](https://fal.ai/minimax-h3-max)｜厂商出片速度（5 秒 768p 不足 3 秒）是推理口径，不能当端到端延迟
- **复核**：2026-12-28 确认——依据：[fal in Microsoft Foundry 公告](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/building-the-next-generation-of-multimodal-ai-experiences-with-fal-in-microsoft-/4570032)、[MiniMax H3 Max | fal](https://fal.ai/minimax-h3-max)

> 同为 1080p 的 10 秒视频单价差一倍多，但一次出可用片的比例不同，可用片成本的排序可能反过来；计时拆成推理、提交到完成、取结果、下载、端到端五段，选型对比只用端到端。和 [[cost-per-task]] 的"每成功任务成本"是同一个思路。

## 修改记录

- 2026-12-23 12:05｜迁移（第 6 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 67a71756
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-11-29→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 确认——依据：[fal in Microsoft Fou…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：这是评测方法（按可用片折算成本、计时拆五段只比端到端），不随产品版本过期；其中引用的价格差已核到（10 秒 1080p 从 0.80 到 1.70 美元，相差一倍多）；"可用片成本的排序可能反过来"是推演，库内样本里没有给出完整抽卡率。｜校验 3016dda4
