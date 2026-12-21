---
title: "保留模式记住图形、立即模式只记住像素——由此推出动画、交互、规模、清晰度、可携带性五项差别"
id: retained-vs-immediate-mode-c01
tags:
  - wiki
  - claim
---

### Claim: 保留模式记住图形、立即模式只记住像素——由此推出动画、交互、规模、清晰度、可携带性五项差别
- **ID**：retained-vs-immediate-mode-c01
- **关于**：[[retained-vs-immediate-mode]]
- **来源**：[[Canvas实践：从数字人到知识图谱]]、[[浏览器动态内容的计算光谱]]、[[动态SVG全景]]
- **首次出现**：2026-08-26
- **最近更新**：2026-11-04
- **置信度**：0.8
- **状态**：active

> ① 动画：SVG 改属性即可；Canvas 每帧擦掉重算重画，靠 `requestAnimationFrame` 约 60 次 / 秒。② 交互：SVG 元素自带 hover / click；Canvas 只知道点了哪个像素，点中谁要自己算（常用"影子画布"——每个对象画成独一无二的颜色，按鼠标位置读像素反查）。③ 规模：SVG 每个图形是一个 DOM 节点，几千个同时动就卡；Canvas 画一百个点与几万个点都是重画同一块画布，开销稳定，"整个画面每帧都变"时没有 DOM diff 开销。④ 清晰度：SVG 矢量放大不糊；Canvas 是位图，高分屏要按 2 倍分辨率画。⑤ 可携带性：SVG 能存成文件进文章、PPT、GitHub；Canvas 离开运行 JS 的页面就是空白，只能导出 PNG 或录视频。WebGL / WebGPU 也画在 `<canvas>` 上，只是 `getContext()` 换了更强的画笔。三篇独立定义、浏览器标准行为可核对。
