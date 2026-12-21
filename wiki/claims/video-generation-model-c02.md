---
title: "部署时有三种不同约束——部署类型、模型级区域白名单、附属资源区域；调用是提交、轮询、取结果、下载四步的异步任务，Playground 与 API 不一定一致"
id: video-generation-model-c02
tags:
  - wiki
  - claim
---

### Claim: 部署时有三种不同约束——部署类型、模型级区域白名单、附属资源区域；调用是提交、轮询、取结果、下载四步的异步任务，Playground 与 API 不一定一致
- **ID**：video-generation-model-c02
- **关于**：[[video-generation-model]]
- **来源**：[[Media-Generation系列01：Foundry上的视频模型为什么经过fal]]、[[Media-Generation系列03：视频模型的测试方案]]
- **首次出现**：2026-11-24
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 实测资源 Key 放 `api-key` 请求头即可鉴权，带 `v1` 的路由五个模型都能提交、查询、取结果，Kling 的首尾帧图生能绕过 Playground 的提示直接调通；配额 2 RPM，不能一次把所有组合铺开。
