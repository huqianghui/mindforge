---
title: "时钟驱动以\"已经过去多少真实时间\"为公共参照——主流网页动画库与 3D 渲染循环的默认时间源"
id: clock-driven-rendering-c01
tags:
  - wiki
  - claim
---

### Claim: 时钟驱动以"已经过去多少真实时间"为公共参照——主流网页动画库与 3D 渲染循环的默认时间源
- **ID**：clock-driven-rendering-c01
- **关于**：[[clock-driven-rendering]]
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **置信度**：0.8
- **状态**：active

> 进度 =（当前时钟 − 动画开始时刻）÷ 动画时长。GSAP 的补间与时间轴、CSS 动画 / transition、默认模式的 Lottie 都按此计算；Three.js 本质是渲染器而非动画库，不提供补间与时间轴，动画写在渲染循环里——每次 `requestAnimationFrame` 读 `THREE.Clock.getElapsedTime()` 更新物体变换后重绘，R3F 的 `useFrame()` 同样以每次刷新的时间差驱动。因此 Three.js 在这几类库中对时钟依赖最深，接入视频框架时要替换的正是这个渲染循环。
