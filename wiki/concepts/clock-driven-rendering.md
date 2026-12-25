---
title: "Clock-Driven Rendering"
created: "2026-10-14"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - rendering
  - animation
  - realtime
aliases:
  - "时钟驱动渲染"
  - "时钟驱动动画"
  - "delta time 驱动"
related:
  - "[[frame-driven-rendering]]"
  - "[[compute-locus-spectrum]]"
  - "[[programmatic-video]]"
---

# Clock-Driven Rendering（时钟驱动渲染）

## 摘要

时钟驱动渲染是以**系统时钟**为时间源计算每一帧画面的方式：动画进度 =（当前时钟 − 动画开始时刻）÷ 动画时长。浏览器每次屏幕刷新回调（`requestAnimationFrame`）时读一次时钟，算出"此刻应该是什么样"再绘制。GSAP、CSS 动画 / transition、默认模式下的 Lottie、Three.js 的渲染循环（`THREE.Clock`）与 React Three Fiber 的 `useFrame()` 都属于这一类。

它是**实时渲染**（网页、App 界面、游戏）的正确选择——保证动画在真实时间中的时长在所有设备上一致；但在**离线导出**视频时失效，因为截图引擎生成一帧的耗时远大于一帧的视频时长。程序化视频框架因此必须把时钟驱动的库收编为 [[frame-driven-rendering]]（帧号驱动）。两者不是优劣之分，而是对"正确"的定义不同：实时场景要求时长正确，离线场景要求每帧正确。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[clock-driven-rendering-c01]] 时钟驱动以"已经过去多少真实时间"为公共参照——主流网页动画库与 3D 渲染循环的默认时间源（待验证 · active）
- [[clock-driven-rendering-c02]] 时钟驱动是实时场景的正确解——设备帧率不统一、没有"总帧数"、必须与真实世界同步三条理由（待验证 · active）
- [[clock-driven-rendering-c03]] 时钟驱动在离线导出时失效——单帧生成耗时远大于帧时长，导致动画提前完成、速度随画面复杂度波动、结果不可复现且无法拆分并行（已验证 · active）
- [[clock-driven-rendering-c04]] 时钟驱动的动态 SVG 可以改造成逐帧渲染——暂停 SMIL 与 CSS 动画、按帧设定时间后截图，解决录屏掉帧、首尾手剪与循环接缝（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[compute-locus-spectrum-c09]] 程序化视频为光谱补"离线逐帧端"——同在本地 JS/GPU 涂像素，实时播放与离线导出的区别是时间源而非计算位置；渲染位置要与图形技术、操作入口分开判断（待验证 · active）

**说明本页关联的 Claim**

- 本页 `constrains` [[programmatic-video]]：[[compute-locus-spectrum-c09]]
- 本页 `contrasts` [[frame-driven-rendering]]：[[clock-driven-rendering-c04]]
- 本页 `extends` [[compute-locus-spectrum]]：[[compute-locus-spectrum-c09]]
- [[frame-driven-rendering]] `contrasts` 本页：[[clock-driven-rendering-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-10-14：建页。Remotion 系列01~03（2026-10-13 成文）提供素材；系列01 给出定义、三条存在理由与导出失效机制，系列02（CSS transition 禁用）、系列03（地图 `flyTo()` 改为逐帧算状态）为同一失效在不同库上的实例。按用户裁决与 [[frame-driven-rendering]] 分为两个原子概念，互为对照。

## 关联概念

- [[frame-driven-rendering]] — `contrasts` 同一个"给定时间点算画面"的库，时间点取自系统时钟还是外部指定的帧号；实时场景要时长正确、离线场景要每帧正确
- [[programmatic-video]] — `constrains` 网页动画库与 3D 渲染循环默认时钟驱动，进入视频框架前必须暂停时钟、改为按帧 seek，限定了程序化视频的动画写法与库接入方式
- [[compute-locus-spectrum]] — `extends` 为计算位置光谱补上"时间源"这一维：同在本地 GPU 涂像素，实时播放用时钟（本页）、离线导出用帧号

## 来源日记

- [[2026-10-13-周二]] — Remotion 系列01~03 成文（hyperframe 对比 Remotion 任务）
- [[Remotion系列01：Agent-Skills与帧号驱动渲染]] — 时钟驱动定义、为何存在的三条理由、导出失效示意
- [[Remotion系列02：快速上手]] — CSS transition 与场景转场两种 "transition" 的区分
- [[Remotion系列03：从洛杉矶飞到上海]] — 地图 `flyTo()` 不可用、改为每帧先算状态再绘制
- [[2026-11-01-周日]] — SVG 实践成文：动态 SVG 逐帧渲染成 MP4
- [[SVG实践：我和AI之间的视觉语言]] — 暂停 SMIL / CSS 动画后按帧设时间截图

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 clock-driven-rendering `extends` compute-locus-spectrum｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 7932de0b
