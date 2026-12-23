---
title: "Remotion 与 HyperFrames 的差异在编写方式、动画库接入与嵌入播放器，不在渲染原理——前者让开发者写帧号，后者让 adapter 收编常规写法"
id: programmatic-video-c01
tags:
  - wiki
  - claim
---

### Claim: Remotion 与 HyperFrames 的差异在编写方式、动画库接入与嵌入播放器，不在渲染原理——前者让开发者写帧号，后者让 adapter 收编常规写法
- **ID**：programmatic-video-c01
- **关于**：[[programmatic-video]]
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-13｜支持｜[[Remotion系列01：Agent-Skills与帧号驱动渲染]]

> 两者产物都是视频文件，渲染都是无头浏览器逐帧截图 + FFmpeg（Remotion 用无头 Chromium，HyperFrames 用基于 Puppeteer 的可 seek 页面捕获引擎），分布式渲染各有 Lambda 方案。Remotion 是"视频是帧号的函数"的 React 组件，自带帧号动画 API；HyperFrames 的 composition 是带数据属性的 HTML 文件，无需构建即可在浏览器预览，不规定动画写法。两套 skills 都遵循 Agent Skills 开放标准，可同时安装给 Claude Code、Codex、Cursor 等 agent。证据：两者官方文档与仓库说明（2026-10-13），未做同任务对照实测。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0ec78e3e
