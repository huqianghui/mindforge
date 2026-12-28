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
- **关于关系**：[[clock-driven-rendering]] `contrasts` [[frame-driven-rendering]]
- **来源**：[[SVG实践：我和AI之间的视觉语言]]
- **首次出现**：2026-11-01
- **最近更新**：2026-11-04
- **最近核实**：2026-11-01
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-01｜支持｜[[SVG实践：我和AI之间的视觉语言]]｜步骤：暂停 SMIL 与 CSS 动画、按帧号设置时间，把动态 SVG 改为逐帧渲染

> PPT 不播放 SVG 动画，只能插视频。录屏按真实时间拍，掉帧取决于当时电脑忙不忙，开头结尾要剪，循环接缝会跳。SVG 的两种动画都能用脚本控制时间：SMIL 由根元素统一计时，`pauseAnimations()` + `setCurrentTime(t)`；CSS `@keyframes` 用 `document.getAnimations()` 全取出逐个 `pause()` 再设 `currentTime`。Playwright 打开 SVG、按 2 倍设备像素比逐帧截图、ffmpeg 合成，脚本不到 30 行。本质是把时钟驱动的内容在导出时换成帧号驱动（见 [[frame-driven-rendering]]），正好绕开本页第三条 Claim 所说的离线导出失效。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 304f4a0a
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 clock-driven-rendering `contrasts` fram…→clock-driven-rendering `contrasts` fram…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 fa0c361c
