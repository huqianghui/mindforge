---
title: "Video Production Route Selection (Remotion vs 3D vs Video Model)"
created: "2026-12-02"
updated: "2026-12-02"
tags:
  - wiki
  - decision
  - video-generation
  - programmatic-video
  - world-model
aliases:
  - "视频的三种生产方式怎么选"
  - "Remotion、Blender 与视频模型的选型"
decision_status: "active"
related_concepts:
  - "[[world-model]]"
  - "[[video-generation-model]]"
  - "[[frame-driven-rendering]]"
related_methods:
  - "[[programmatic-video]]"
  - "[[video-model-test-plan]]"
---

# Video Production Route Selection（视频的三种生产方式怎么选）

## 背景

做视频有三种完全不同的方式：用 Remotion 写代码，每一帧由帧号和参数算出来；让 agent 写 Blender 脚本，搭一个真实存在的 3D 场景再渲染；用视频模型按 Prompt 或参考图生成。三种我都有成片——一段洛杉矶飞上海的地图旅行片、一辆会开火的虎式坦克和一场四人面试动画、五个视频模型的九十条样片和一条十五秒《开经偈》短片。放在一起看，最先要定的不是用哪个工具，而是画面的主体是什么。

## 选项分析

### 选项 A: Remotion（程序化视频）

- **优势**：按帧号计算，同样的代码和输入导出同样的帧；数字、地名、经纬度一字不差；代码与参数可以复用成模板
- **劣势**：物理全靠自己写，代码里没写就没有；资源异步加载要显式等待，否则跳帧后会缺瓦片
- **适用条件**：主体是线条、文字、数据和地图

### 选项 B: Blender / 3D 渲染

- **优势**：场景真实存在，换机位几何不变、尺寸可以直接量；留下可编辑的 `.blend` 工程与资产
- **劣势**：写实人物靠资产，底模里没有的结构提高分辨率也生成不出来；渲染耗时（面试 1536 帧 720p 约 11 分 50 秒）；代码与工程不会双向同步
- **适用条件**：主体是有结构的物体、机械和多机位的过程

### 选项 C: 视频模型

- **优势**：最逼真，人、光、水、氛围一条 Prompt 就有；5 秒草稿约 0.2 美元
- **劣势**：长相、动作、终点会漂；同一条 Prompt 每次不一样；只留下成片
- **适用条件**：主体是真人、表情、自然和氛围，并且在自己的素材上验证过保得住长相

## 决策结论

- **选择**：先问画面里哪些必须精确、哪些只要好看——必须精确的（数字、文字、地理位置、物体结构）放进代码或 3D；只要好看的（人、光、水、氛围）交给视频模型，再用自己的素材验证它保得住关键约束。混用时，确定的部分交给确定的工具，需要真实感的部分才交给模型，最后汇到同一条时间线上
- **理由**：三种方式把"画面里的世界"放在不同的地方——代码、3D 场景、模型权重。放在代码和场景里的不会走样，放在权重里的最逼真也最容易漂
- **放弃理由**：不按"哪个工具最新、样片最漂亮"选；一个视频模型能不能进生产，看的是它在我的场景里漂不漂
- **前提假设**：视频模型的控制手段（首尾帧、参考图、参考视频、相机参数）仍不足以锁住结构和终点；3D 写实人物仍受资产质量限制。任何一条明显改善，分工边界要重看

## 影响范围

- **受影响的概念**：[[world-model]]、[[video-generation-model]]、[[frame-driven-rendering]]
- **受影响的方法**：[[programmatic-video]]、[[video-model-test-plan]]

## 验证状态

- **验证方式**：三种方式各自做成片，工程数字为实测
- **当前状态**：部分验证
- **验证证据**：三条路线都有成片和实测数字；两种组合（Blender 出资产给 Remotion、视频模型逐镜生成再剪）都做过；"关键帧当首尾帧交给视频模型"未试

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[video-production-route-selection-c01]] 选生产方式先看画面主体——线条、文字、数据、地图用 Remotion；结构、机械、多机位用 3D；真人、表情、自然、氛围用视频模型，并且还要在自己的素材上验长相（待验证 · active）
- [[video-production-route-selection-c02]] 写实人物在 3D 里的瓶颈是资产不是像素——底模里没有的结构，提高分辨率也生成不出来（待验证 · active）
- [[video-production-route-selection-c03]] 三条路线的工程差别——改一处的方式、出片成本与时延、能留下什么、主要的坑各不相同（待验证 · active）
- [[video-production-route-selection-c04]] 混用时确定的部分交给确定的工具——Blender 出资产给 Remotion，视频模型逐镜生成再剪辑；未试的一种是把渲染出的关键帧当首尾帧交给视频模型（待验证 · active）

**说明本页关联的 Claim**

- 本页 `uses` [[video-generation-model]]：[[video-production-route-selection-c01]]、[[video-production-route-selection-c04]]
<!-- CLAIMS:END -->

## 关联概念

- [[video-generation-model]] — `uses` 选项 C
- [[frame-driven-rendering]] — `uses` 选项 A 的确定性来源

## 关联方法

- [[programmatic-video]] — `uses` 选项 A 的工作流，以及 Blender 出资产给 Remotion 的组合
- [[video-model-test-plan]] — `uses` "真人用视频模型"之后那一步：在自己的素材上验证保得住长相

## 来源

- [[世界模型系列06：视频的三种生产方式]] — 先看画面主体、三种方式把世界放在哪、工程对比、两种组合、三条路线靠拢

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 video-production-route-selection `extends` world-model｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 411ffb55
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[video-production-route-selection]] `uses` [[frame-driven-rendering]]｜—｜批准关系 [[video-production-route-selection]] `uses` [[frame-driven-rendering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 411ffb55
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[video-production-route-selection]] `uses` [[programmatic-video]]｜—｜批准关系 [[video-production-route-selection]] `uses` [[programmatic-video]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 411ffb55
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[video-production-route-selection]] `uses` [[video-model-test-plan]]｜—｜批准关系 [[video-production-route-selection]] `uses` [[video-model-test-plan]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 411ffb55
