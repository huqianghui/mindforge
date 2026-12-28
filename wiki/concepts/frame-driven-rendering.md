---
title: "Frame-Driven Rendering"
created: "2026-10-14"
updated: "2026-12-02"
tags:
  - wiki
  - concept
  - rendering
  - animation
  - programmatic-video
aliases:
  - "帧号驱动渲染"
  - "帧号驱动动画"
  - "frame-based rendering"
related:
  - "[[clock-driven-rendering]]"
  - "[[compute-locus-spectrum]]"
---

# Frame-Driven Rendering（帧号驱动渲染）

## 摘要

帧号驱动渲染是以**帧号**为时间源计算每一帧画面的方式：动画进度 =（帧号 ÷ fps）÷ 动画时长。它不读系统时钟，引擎请求第 N 帧时，画面直接定位到视频时间 N/fps 应有的状态——这一帧截图花 0.2 秒还是 2 秒都不影响结果。整段视频因此可以理解为一个**从帧号到画面的纯函数**，类似定格动画：两次拍摄之间可以从容调整，但每一格的位移严格按分镜。

它是**离线渲染**（视频导出、电影特效、Blender 渲染）的时间源，与面向实时场景的 [[clock-driven-rendering]] 相对。Remotion 让开发者直接以帧号编写动画（`useCurrentFrame()` + `interpolate()` / `spring()`），HyperFrames 则先暂停各动画库的时钟、再由 adapter 按帧 seek。由"任意帧可独立计算"推出两项工程性质：可拆帧段**并行渲染**，以及**确定性**（同一输入同一输出，可用于 CI 与回归测试）。代价是约束外溢：实时交互状态、按真实时间播放的 API、异步加载的资源都必须先改造成"给定帧号能算出状态"。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[frame-driven-rendering-c01]] 实时渲染与离线渲染对"正确"的定义不同，决定了各自的时间源——实时要时长正确用时钟，离线要每帧正确用帧号（待验证 · active）
- [[frame-driven-rendering-c02]] 任意帧可独立计算推出两项工程性质——帧段并行渲染与确定性输出（待验证 · active）
- [[frame-driven-rendering-c03]] 时钟驱动的库可以被收编为帧号驱动——前提是库内部本就是"给定时间点算画面"，两条收编范式是原生帧号 API 与暂停时钟后按帧 seek（已验证 · active）
- [[frame-driven-rendering-c04]] 帧号驱动的约束会外溢到交互、真实时间 API 与异步资源三处——交互状态不能直接导出，按真实时间播放的 API 要改成逐帧算状态，异步资源要显式阻塞导出截图（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[clock-driven-rendering-c04]] 时钟驱动的动态 SVG 可以改造成逐帧渲染——暂停 SMIL 与 CSS 动画、按帧设定时间后截图，解决录屏掉帧、首尾手剪与循环接缝（已验证 · active）
- [[compute-locus-spectrum-c09]] 程序化视频为光谱补"离线逐帧端"——同在本地 JS/GPU 涂像素，实时播放与离线导出的区别是时间源而非计算位置；渲染位置要与图形技术、操作入口分开判断（待验证 · active）

**说明本页关联的 Claim**

- [[clock-driven-rendering]] `contrasts` 本页：[[clock-driven-rendering-c04]]
- 本页 `extends` [[compute-locus-spectrum]]：[[compute-locus-spectrum-c09]]
- [[programmatic-video]] `uses` 本页：[[compute-locus-spectrum-c09]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-10-14：建页。Remotion 系列01~03（2026-10-13 成文）提供素材：系列01 深入定义（公式、实时/离线对照表、并行与确定性推论、两框架的收编方式），系列02 以五层功能把帧号 API 落到上手路径，系列03 在真实地图 + 3D 地标案例中实证约束外溢。按用户裁决与 [[clock-driven-rendering]] 分为两个原子概念，工具与工作流另立方法页 [[programmatic-video]]。

## 关联概念

- [[compute-locus-spectrum]] — `extends` 为计算位置光谱补上"时间源"这一维：同在本地 GPU 涂像素，实时播放用时钟、离线导出用帧号

## 来源日记

- [[2026-10-13-周二]] — Remotion 系列01~03 成文（hyperframe 对比 Remotion 任务）
- [[Remotion系列01：Agent-Skills与帧号驱动渲染]] — 帧号驱动定义、实时 vs 离线对照、并行与确定性、两框架动画库收编方式
- [[Remotion系列02：快速上手]] — 五层功能中的时间层与动画计算层（`useCurrentFrame` / `interpolate` / `spring`）
- [[Remotion系列03：从洛杉矶飞到上海]] — 地图相机逐帧计算、`delayRender` 只约束导出不暂停预览
- [[世界模型系列06：视频的三种生产方式]] — 确定性的三个前提：固定种子、不用系统时间、等资源加载完

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 frame-driven-rendering `extends` compute-locus-spectrum｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 ee116624
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 frame-driven-rendering `contrasts` clock-driven-rendering｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 3234306b
