---
title: "渲染要分三个维度看——图形技术、渲染位置、输出方式；WebGL/WebGPU 不等于客户端渲染，在浏览器界面里点渲染也不等于客户端渲染"
id: programmatic-video-c04
tags:
  - wiki
  - claim
---

### Claim: 渲染要分三个维度看——图形技术、渲染位置、输出方式；WebGL/WebGPU 不等于客户端渲染，在浏览器界面里点渲染也不等于客户端渲染
- **ID**：programmatic-video-c04
- **关于**：[[programmatic-video]]
- **来源**：[[Remotion系列02：快速上手]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-13｜支持｜[[Remotion系列02：快速上手]]

> 图形技术回答"画面怎么画"（DOM/CSS、SVG、Canvas 2D、WebGL、WebGPU）；渲染位置回答"在哪里算出每一帧"（用户浏览器 vs 本机/服务器/云函数）；输出方式回答"如何编码"（Studio、CLI、Node API、Lambda）。服务端渲染时 Chromium 同样能用 WebGL 绘制，只是硬件加速取决于运行环境。服务端用 FFmpeg 编码、功能完整；客户端用 WebCodecs、无需服务器但仅支持部分 HTML 元素。系列03 实证：在内置浏览器的 Studio 里点 **Render on the server**，实际渲染位置是本机 Node.js + 无头 Chromium，属于服务端路径——不能因为"在浏览器里点击"就称为客户端渲染。普通文字、图片、图表、转场用 React + CSS 即可，只有 3D 场景或大规模粒子才值得引入 WebGL/WebGPU。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d0f4bf83
