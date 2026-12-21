---
title: "时钟驱动的动态 SVG 可以改造成逐帧渲染——暂停 SMIL 与 CSS 动画、按帧设定时间后截图，解决录屏掉帧、首尾手剪与循环接缝"
id: clock-driven-rendering-c04
tags:
  - wiki
  - claim
---

### Claim: 时钟驱动的动态 SVG 可以改造成逐帧渲染——暂停 SMIL 与 CSS 动画、按帧设定时间后截图，解决录屏掉帧、首尾手剪与循环接缝
- **ID**：clock-driven-rendering-c04
- **关于**：[[clock-driven-rendering]]、[[frame-driven-rendering]]
- **关于关系**：[[clock-driven-rendering]] `contrasts` [[frame-driven-rendering]]；[[frame-driven-rendering]] `contrasts` [[clock-driven-rendering]]
- **来源**：[[SVG实践：我和AI之间的视觉语言]]
- **首次出现**：2026-11-01
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> PPT 不播放 SVG 动画，只能插视频。录屏按真实时间拍，掉帧取决于当时电脑忙不忙，开头结尾要剪，循环接缝会跳。SVG 的两种动画都能用脚本控制时间：SMIL 由根元素统一计时，`pauseAnimations()` + `setCurrentTime(t)`；CSS `@keyframes` 用 `document.getAnimations()` 全取出逐个 `pause()` 再设 `currentTime`。Playwright 打开 SVG、按 2 倍设备像素比逐帧截图、ffmpeg 合成，脚本不到 30 行。本质是把时钟驱动的内容在导出时换成帧号驱动（见 [[frame-driven-rendering]]），正好绕开本页第三条 Claim 所说的离线导出失效。
