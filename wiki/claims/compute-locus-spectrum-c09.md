---
title: "程序化视频为光谱补\"离线逐帧端\"——同在本地 JS/GPU 涂像素，实时播放与离线导出的区别是时间源而非计算位置；渲染位置要与图形技术、操作入口分开判断"
id: compute-locus-spectrum-c09
tags:
  - wiki
  - claim
---

### Claim: 程序化视频为光谱补"离线逐帧端"——同在本地 JS/GPU 涂像素，实时播放与离线导出的区别是时间源而非计算位置；渲染位置要与图形技术、操作入口分开判断
- **ID**：compute-locus-spectrum-c09
- **关于**：[[compute-locus-spectrum]]、[[frame-driven-rendering]]、[[clock-driven-rendering]]、[[programmatic-video]]
- **关于关系**：[[frame-driven-rendering]] `extends` [[compute-locus-spectrum]]；[[clock-driven-rendering]] `extends` [[compute-locus-spectrum]]；[[programmatic-video]] `uses` [[compute-locus-spectrum]]；[[programmatic-video]] `uses` [[frame-driven-rendering]]；[[clock-driven-rendering]] `constrains` [[programmatic-video]]
- **来源**：[[Remotion系列02：快速上手]]、[[Remotion系列03：从洛杉矶飞到上海]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-14
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-13｜支持｜[[Remotion系列02：快速上手]]
  - 推断｜2026-10-13｜支持｜[[Remotion系列03：从洛杉矶飞到上海]]

> Remotion / HyperFrames 的画面计算落在第 ③ 层（本地 JS/GPU 涂像素：DOM、Canvas、WebGL），但目标不是实时显示而是导出文件——无头浏览器逐帧截图后由 FFmpeg 编码。这给光谱加了一个正交维度：**同一层内，实时播放用时钟、离线导出用帧号**（见 [[frame-driven-rendering]] / [[clock-driven-rendering]]），离线时单帧耗时不限，所以可拆帧段并行到云函数（Lambda）——计算位置可以从本机挪到云端而画面不变，这是第 ④ 层云端推流做不到的（推流必须实时）。判断渲染位置有两个易混点：① **图形技术不等于渲染位置**——WebGL/WebGPU 在服务端无头 Chromium 中同样可用，只是硬件加速取决于环境；② **操作入口不等于渲染位置**——在内置浏览器的 Studio 里点 Render on the server，实际是本机 Node.js + 无头 Chromium，属服务端；真正的客户端渲染是 WebCodecs 在用户浏览器里编码（仅支持部分 HTML 元素）。跨工具分工实例：Blender 只负责生成可编辑的 GLB 资产，主片 1080 帧的 3D 画面由浏览器经 MapLibre + Three.js 共享 WebGL context 实时光栅化后截图——与 Blender 系列"本地 DCC 离线渲染成片"是同一资产在不同位面的两种用法。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 04ffaa93
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 frame-driven-rendering `extends` comput…→frame-driven-rendering `extends` comput…｜不变｜补「关于关系」：这条 Claim 说明了 programmatic-video uses frame-driven-rendering｜校验 1fbdb06b
- 2026-12-25 14:23｜/edge-claims｜关于关系 frame-driven-rendering `extends` comput…→frame-driven-rendering `extends` comput…｜不变｜边 Claim 归位：实时播放与离线导出的区别是时间源（2026-12-25 第三轮，用户确认准则）｜校验 ce09127e
