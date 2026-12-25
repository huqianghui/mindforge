---
title: "Retained Mode vs Immediate Mode"
created: "2026-11-04"
updated: "2026-11-04"
tags:
  - wiki
  - concept
  - rendering
  - svg
  - canvas
  - frontend
aliases:
  - "保留模式 vs 立即模式"
  - "保留模式渲染"
  - "立即模式渲染"
  - "SVG vs Canvas"
related:
  - "[[compute-locus-spectrum]]"
  - "[[clock-driven-rendering]]"
  - "[[frame-driven-rendering]]"
---

# Retained Mode vs Immediate Mode（保留模式 vs 立即模式）

## 摘要

图形渲染的两种基本模式。**保留模式**（retained mode）由系统记住"画了什么"：SVG 的每个圆、每条线都是一个 DOM 节点，改一个属性浏览器就知道哪个元素变了。**立即模式**（immediate mode）只留下画出来的像素：Canvas 执行完 `ctx.arc()` 后浏览器并不记得那里有一个圆，要变化就擦掉整块画布、按新数据重画。

这一个区别推出了 SVG 与 Canvas 在动画方式、交互命中、元素规模、清晰度、离开网页能否显示这五方面的差别，也是在网页里选择动态画面技术的根据。它还多出一个和 AI 协作相关的维度：保留模式的产物是 AI 能读能改的文本，立即模式的产物只有像素。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[retained-vs-immediate-mode-c01]] 保留模式记住图形、立即模式只记住像素——由此推出动画、交互、规模、清晰度、可携带性五项差别（待验证 · active）
- [[retained-vs-immediate-mode-c02]] 选择顺序看画面跟着什么变——只跟状态变用 CSS / SVG，跟实时数据每帧变才上 Canvas，元素极多或 3D 再上 WebGL（待验证 · active）
- [[retained-vs-immediate-mode-c03]] 立即模式在数字人里的用法是"读画面"而不是"画画面"——连接层指标看不出帧里是什么，只能读像素（待验证 · active）
- [[retained-vs-immediate-mode-c04]] 保留模式对 AI 友好、立即模式对 AI 不友好——SVG 是 AI 能读能改、能 diff 的文本，Canvas 在 DOM 里只是空标签（待验证 · active）
- [[retained-vs-immediate-mode-c05]] 不能跑 JS 的环境只剩保留模式的声明式动画——GitHub README 与 PPT 的两种处理（待验证 · active）
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-01 harvest 倾向先作 Claim 注入 [[compute-locus-spectrum]]，2026-11-04 用户裁决单独建页：三篇独立定义（08-26 与 11-01 两个批次），且由它推出的选型判据与 AI 协作维度已超出"计算位置"光谱的范围。

## 关联概念

- [[compute-locus-spectrum]] — `extends` 计算光谱讲画面在哪里算，本页补"算完是图形对象还是像素"这一维
- [[clock-driven-rendering]] — `uses` 立即模式的实时动画默认由 `requestAnimationFrame` 的真实时钟驱动
- [[frame-driven-rendering]] — `uses` 立即模式内容进视频要按帧号重画（Remotion 无头浏览器逐帧截图）

## 来源日记

- [[2026-11-01-周日]] — SVG 实践、Canvas 实践两篇成文
- [[Canvas实践：从数字人到知识图谱]] — 根本区别与五项差别、数字人读像素、音波球与知识图谱的选择、Canvas 对 AI 不友好
- [[SVG实践：我和AI之间的视觉语言]] — SVG 是人与 AI 共用的媒介、渲染 PNG 核对、README 与 PPT 的处理
- [[浏览器动态内容的计算光谱]] — 首次以保留模式 / 立即模式命名 SVG 与 Canvas 的区别
- [[动态SVG全景]] — 保留模式导致几千元素同时动画卡顿

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 retained-vs-immediate-mode `extends` compute-locus-spectrum｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 41c94da0
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[retained-vs-immediate-mode]] `uses` [[clock-driven-rendering]]｜—｜批准关系 [[retained-vs-immediate-mode]] `uses` [[clock-driven-rendering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 41c94da0
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[retained-vs-immediate-mode]] `uses` [[frame-driven-rendering]]｜—｜批准关系 [[retained-vs-immediate-mode]] `uses` [[frame-driven-rendering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 41c94da0
