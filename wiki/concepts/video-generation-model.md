---
title: "Video Generation Model"
created: "2026-11-29"
updated: "2026-12-02"
tags:
  - wiki
  - concept
  - media-generation
  - video-generation
  - microsoft-foundry
aliases:
  - "视频生成模型"
  - "视频模型"
  - "text-to-video"
  - "Media Generation"
related:
  - "[[diffusion-model]]"
  - "[[programmatic-video]]"
  - "[[video-model-test-plan]]"
  - "[[world-model]]"
---

# Video Generation Model（视频生成模型）

## 摘要

视频生成模型从文字、图片、参考视频或音频直接生成一段视频。头部模型的能力正在趋同，旗舰模型把文字、图片、视频、声音融进同一个上下文，生成与编辑合一，更贴近人的创作方式，复杂度随之转移到素材组织与 API 参数上。

用在工程里，要分清四个角色：模型研发方、后训练方、推理服务方、接入平台。以 Microsoft Foundry 为例，Sora 2 退役后视频生成换成 fal 提供的五个模型（Kling v3 Pro、LTX 2.5 Fast / Pro、MiniMax H3 Max / Turbo），fal 一段在 Microsoft 设施之外运行。它和用代码合成视频（[[programmatic-video]]）、用 3D 软件渲染是三条不同的视频生产路线。

## Claims

### Claim: 研发方、后训练方、推理服务方、接入平台是四个不同角色——Foundry 上的视频模型由 fal 推理，fal 一段在 Microsoft 设施之外，Microsoft 的产品条款与 DPA 不覆盖它

- **来源**：[[Media-Generation系列01：Foundry上的视频模型为什么经过fal]]
- **首次出现**：2026-11-24
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 分发路线也分开了：MiniMax 缺内容分发体系而走开放权重，字节把 Seedance 留在自家产品里；这决定了 H3 能经 fal 进入 Foundry，而同样开放权重的 MAGI-2 Preview 在 fal 上没有端点——开放权重只是进平台的前提之一。

### Claim: 部署时有三种不同约束——部署类型、模型级区域白名单、附属资源区域；调用是提交、轮询、取结果、下载四步的异步任务，Playground 与 API 不一定一致

- **来源**：[[Media-Generation系列01：Foundry上的视频模型为什么经过fal]]、[[Media-Generation系列03：视频模型的测试方案]]
- **首次出现**：2026-11-24
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 实测资源 Key 放 `api-key` 请求头即可鉴权，带 `v1` 的路由五个模型都能提交、查询、取结果，Kling 的首尾帧图生能绕过 Playground 的提示直接调通；配额 2 RPM，不能一次把所有组合铺开。

### Claim: 同平台五个模型的参数与价格并不按"快 / 精"线性排列——LTX Fast 的分辨率与时长上限比 Pro 大但 20 秒与 4K 不能同时取，同为 1080p 的 10 秒视频从 0.8 到 1.7 美元

- **来源**：[[Media-Generation系列02：五个视频模型对比]]
- **首次出现**：2026-11-24
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> H3 Max 是唯一有 Reference-to-Video 的模型，参考素材是身份和动作约束，而不是首帧或原片；同一个模型在厂商、fal、Foundry 有三份能力清单。厂商公布的出片速度多是推理时间，不能当端到端延迟。

### Claim: 用真人照片做图生视频时，保住长相的能力差别很大——H3 与 Kling 能保住，两个 LTX 只保住衣着；auto 比例会把方图裁成 16:9 丢掉五官

- **来源**：[[Media-Generation系列03：视频模型的测试方案]]
- **首次出现**：2026-11-25
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 一张真人半身照做舞蹈，六个请求都被受理；放大人脸比，H3 Turbo 最稳，Kling 后半段走样。LTX 第一次是参数问题（首帧丢了眼睛），补边重跑修掉裁切后，长相仍只保住开头——参考原图的能力本身弱。

### Claim: 做短片时人声是主体、要先定来源再谈参数；逐镜生成再剪辑，比一次生成分镜可控

- **来源**：[[Media-Generation系列04：十五秒开经偈短片]]
- **首次出现**：2026-11-24
- **最近更新**：2026-11-29
- **置信度**：0.5
- **状态**：active

> 一条 15 秒《开经偈》短片，从系统语音配佛殿推镜的初版，到真人读诵配四镜头剪辑的成片：试听比看音色名字更能做决定；氛围之后，靠景别、动作和切点表达经文。单一案例。

### Claim: 结构和动作在视频模型里只能当大致方向——参考视频迁移动作会走样，长镜头会越过 Prompt 写的终点；能不能进生产不看样片多漂亮，看它在自己的场景里漂不漂

- **来源**：[[世界模型系列06：视频的三种生产方式]]
- **首次出现**：2026-11-29
- **最近更新**：2026-12-02
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验

> 用参考视频让 H3 Max 迁移一个"单手挥动"，三条都成了"双手举起"；LTX Fast 的 12 秒长镜头越过了终点。与"保住长相差别很大"那条合起来，就是选型时视频模型只接"只要好看"的部分，必须精确的交给代码或 3D（见 [[video-production-route-selection]]）。

## 冲突与演进

- 2026-11-29：新建，作为 Media-Generation 系列四篇的上层概念；测试方法归口 [[video-model-test-plan]]。

## 关联概念

- [[diffusion-model]] — `extends` 主流视频模型是扩散模型在时间维上的延伸
- [[programmatic-video]] — `contrasts` 用代码与时间线确定性合成 vs 模型概率生成
- [[world-model]] — `contrasts` 生成像素的视频模型不等于对世界状态建模
- [[video-model-test-plan]] — `part-of` 视频模型的选型与评估做法

## 来源日记

- [[Media-Generation系列01：Foundry上的视频模型为什么经过fal]] — 格局、分发路线、四个角色、部署约束与异步调用
- [[Media-Generation系列02：五个视频模型对比]] — 参数边界、价格、输入方式、速度口径
- [[Media-Generation系列03：视频模型的测试方案]] — 测试方案、实测记录、真人照片舞蹈
- [[Media-Generation系列04：十五秒开经偈短片]] — 声音来源、逐镜生成与剪辑
- [[世界模型系列06：视频的三种生产方式]] — 动作迁移与终点越界、按画面主体分工
