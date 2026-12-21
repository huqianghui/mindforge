---
title: "时钟驱动的库可以被收编为帧号驱动——前提是库内部本就是\"给定时间点算画面\"，两条收编范式是原生帧号 API 与暂停时钟后按帧 seek"
id: frame-driven-rendering-c03
tags:
  - wiki
  - claim
---

### Claim: 时钟驱动的库可以被收编为帧号驱动——前提是库内部本就是"给定时间点算画面"，两条收编范式是原生帧号 API 与暂停时钟后按帧 seek
- **ID**：frame-driven-rendering-c03
- **关于**：[[frame-driven-rendering]]
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **置信度**：0.75
- **状态**：active

> GSAP、Lottie、Three.js 内部都是"根据给定时间点计算画面"，该时间点既可取自系统时钟，也可由外部指定，这是收编可行的原因。**Remotion 范式**：自有帧号 API + 主流库官方集成包——`@remotion/gsap` 内部创建暂停的时间轴按当前帧 seek，`@remotion/lottie` 按帧号控制，`@remotion/three` 基于 R3F 的 `<ThreeCanvas />` 让 `useCurrentFrame()` 在三维画布内可用（动画应以帧号计算而非写在 `useFrame()`）；其余库需自写"帧号 → seek"衔接。**HyperFrames 范式**：不规定动画写法，adapter 层统一接管各库时间轴——GSAP 时间轴以 `paused: true` 创建并注册到 `window.__timelines`，Lottie 实例注册到 `window.__hfLottie`，GPU adapter 监听 `hf-seek` 事件按 seek 时间重绘，自定义运行时实现 `FrameAdapter`（`getDurationFrames()` / `seekFrame()`）。后者与"面向 agent"的定位一致：LLM 本就熟悉 GSAP 与 CSS 常规写法，无需掌握帧号编程模型。证据边界：依据官方文档与运行时类型定义，adapter 对各库的支持完整度未实测。
