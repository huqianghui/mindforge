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
- **关于关系**：[[video-model-test-plan]] `part-of` [[video-generation-model]]；[[video-generation-model]] `part-of` [[video-model-test-plan]]
- **来源**：[[Media-Generation系列03：视频模型的测试方案]]、[[Media-Generation系列02：五个视频模型对比]]
- **首次出现**：2026-11-24
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 同为 1080p 的 10 秒视频单价差一倍多，但一次出可用片的比例不同，可用片成本的排序可能反过来；计时拆成推理、提交到完成、取结果、下载、端到端五段，选型对比只用端到端。和 [[cost-per-task]] 的"每成功任务成本"是同一个思路。
