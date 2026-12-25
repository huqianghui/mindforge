---
title: "数字人 avatar=云端神经视频合成 + viseme 时间轴 + WebRTC 推流——浏览器退化为显示器"
id: voice-live-agent-c12
tags:
  - wiki
  - claim
---

### Claim: 数字人 avatar=云端神经视频合成 + viseme 时间轴 + WebRTC 推流——浏览器退化为显示器
- **ID**：voice-live-agent-c12
- **关于**：[[voice-live-agent]]、[[viseme]]
- **关于关系**：[[voice-live-agent]] `uses` [[viseme]]
- **来源**：[[浏览器动态内容的计算光谱]]
- **首次出现**：2026-08-26
- **最近更新**：2026-09-25
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-26｜支持｜[[浏览器动态内容的计算光谱]]

> Foundry Voice Live 页面 Inspector 实探：数字人形象不在本地渲染——云端 GPU 做神经视频合成（口型由 TTS 输出的 viseme 时间轴驱动），WebRTC 把视频流推给浏览器，`<video>` 元素只是显示器。三条技术路线对照：① 云端视频合成（效果最真、延迟与 GPU 成本最高，Voice Live avatar 属此路）；② 客户端 3D blendshape（Three.js 本地渲染，viseme 驱动表情骨骼，成本低可离线）；③ Live2D 纸片人（2D 变形，最轻量）。选型判据是"计算发生在哪里"：内容复杂度 × 实时性来源决定画面在文档内/本地 JS/本地 GPU/云端 GPU 哪一层生成。音波球一类可视化则是本地 Canvas 四环节驱动链（Web Audio AnalyserNode → 几何映射 → 涂像素 → rAF 帧循环）——同为"语音驱动画面"，两者的计算位置相距整个光谱。
>
> 2026-09-25 精确化（Voice Live 系列05）："口型由 viseme 时间轴驱动"**仅对 video 头像成立**——photo 头像由 VASA-1 直接消费音频波形逐帧生成整头，中间无显式 viseme 表示；见下方两类头像 Claim 与 [[viseme]] 页。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ac442b74
- 2026-12-25 14:23｜/edge-claims｜关于 voice-live-agent→voice-live-agent、viseme；关于关系 （无）→voice-live-agent `uses` viseme｜不变｜边 Claim 归位：数字人 = 神经视频合成 + viseme 时间轴 + WebRTC（2026-12-25 第三轮，用户确认准则）｜校验 6f8b6808
