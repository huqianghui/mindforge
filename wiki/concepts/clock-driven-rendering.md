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

### Claim: 时钟驱动以"已经过去多少真实时间"为公共参照——主流网页动画库与 3D 渲染循环的默认时间源
- **ID**：clock-driven-rendering-c01
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **置信度**：0.8
- **状态**：active

> 进度 =（当前时钟 − 动画开始时刻）÷ 动画时长。GSAP 的补间与时间轴、CSS 动画 / transition、默认模式的 Lottie 都按此计算；Three.js 本质是渲染器而非动画库，不提供补间与时间轴，动画写在渲染循环里——每次 `requestAnimationFrame` 读 `THREE.Clock.getElapsedTime()` 更新物体变换后重绘，R3F 的 `useFrame()` 同样以每次刷新的时间差驱动。因此 Three.js 在这几类库中对时钟依赖最深，接入视频框架时要替换的正是这个渲染循环。

### Claim: 时钟驱动是实时场景的正确解——设备帧率不统一、没有"总帧数"、必须与真实世界同步三条理由
- **ID**：clock-driven-rendering-c02
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **置信度**：0.75
- **状态**：active

> ① **设备帧率不统一且不稳定**：刷新率 60/120/144Hz 不等，负载高时还会掉帧；若规定"60 帧完成淡入"，同一动画在 120fps 设备上缩短为 0.5 秒、30fps 设备上延长为 2 秒。时钟驱动保证总时长不变，性能只影响流畅度。早期游戏把速度绑定 CPU 循环次数、在快机器上失控，是帧数绑定速度的典型教训，此后游戏引擎普遍改用 delta time。② **实时场景不存在总帧数**：动画由用户操作随时触发、可并行、可被打断，不共享一条从第 0 帧开始的时间轴。③ **需要与真实世界同步**：音频、视频播放与用户输入按真实时间发生，动画要与之对齐只能共享同一时钟。

### Claim: 时钟驱动在离线导出时失效——单帧生成耗时远大于帧时长，导致动画提前完成、速度随画面复杂度波动、结果不可复现且无法拆分并行
- **ID**：clock-driven-rendering-c03
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **置信度**：0.8
- **状态**：active

> 导出 30fps 视频时第 N 帧应对应第 N/30 秒，但截图引擎"渲染 → 截图 → 编码"单帧可达 200ms 以上，远大于 33ms。以 1 秒淡入为例，时钟驱动下动画在第 5 帧（视频时间约 0.17 秒）即已完成。单帧耗时随画面复杂度波动，动画速度随之忽快忽慢，每次导出结果也不一致；且时钟驱动的动画必须从头顺序播放，无法把帧段分给多台机器并行渲染。同类失效在 Remotion 实践中出现在多个层面：CSS `transition` 由浏览器按真实时间过渡（不应使用）；地图库的 `flyTo()` 按真实时钟播放相机动画（须改为每帧算出相机状态再绘制）。

### Claim: 时钟驱动的动态 SVG 可以改造成逐帧渲染——暂停 SMIL 与 CSS 动画、按帧设定时间后截图，解决录屏掉帧、首尾手剪与循环接缝
- **ID**：clock-driven-rendering-c04
- **来源**：[[SVG实践：我和AI之间的视觉语言]]
- **首次出现**：2026-11-01
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> PPT 不播放 SVG 动画，只能插视频。录屏按真实时间拍，掉帧取决于当时电脑忙不忙，开头结尾要剪，循环接缝会跳。SVG 的两种动画都能用脚本控制时间：SMIL 由根元素统一计时，`pauseAnimations()` + `setCurrentTime(t)`；CSS `@keyframes` 用 `document.getAnimations()` 全取出逐个 `pause()` 再设 `currentTime`。Playwright 打开 SVG、按 2 倍设备像素比逐帧截图、ffmpeg 合成，脚本不到 30 行。本质是把时钟驱动的内容在导出时换成帧号驱动（见 [[frame-driven-rendering]]），正好绕开本页第三条 Claim 所说的离线导出失效。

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
