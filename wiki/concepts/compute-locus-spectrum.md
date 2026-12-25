---
title: "Compute Locus Spectrum（计算位置光谱）"
created: "2026-09-12"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - rendering
  - frontend
  - avatar
  - dcc
aliases:
  - "计算位置光谱"
  - "画面计算发生在哪里"
related:
  - "[[voice-live-agent]]"
  - "[[online-learning]]"
  - "[[spatial-intelligence]]"
---

# Compute Locus Spectrum（计算位置光谱）

## 摘要

计算位置光谱回答一个选型问题：**一段动态画面的计算应该发生在哪里？** 判据是"内容复杂度 × 实时性来源"两个维度，答案落在一条四层光谱上：文档内（SVG，动画预先写死）→ 本地 JS 改文档（D3/ECharts，离散数据更新）→ 本地 JS/GPU 涂像素（Canvas/WebGL，本地实时数据流）→ 云端 GPU 渲染推流（数字人视频流，浏览器退化为显示器）。复杂度每上一个台阶，内容就离"文件"更远一步——SVG 是乐谱、Canvas 是舞台、云端推流是转播。

该框架于 2026-08-26 动态SVG上下篇首次成形（Foundry Voice Live 页面 Inspector 实探），2026-09-07 Blender 系列在独立批次中补齐了光谱的"本地重计算端"（本地 DCC 渲染 1536 帧成片）与跨位面组合形态（云端 viseme 事件驱动本地渲染载体），复核阈值命中后升格建页。与 [[online-learning]] 页内的 storage-locus 判据（学到的知识存哪）同属"位面判据"家族：一个问计算在哪发生，一个问状态在哪持久化。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[compute-locus-spectrum-c01]] 内容复杂度 × 实时性来源决定画面计算发生在哪里——四层光谱各配"内容存在哪/谁计算/实时性来源"判据（待验证 · active）
- [[compute-locus-spectrum-c02]] 复杂度每上一个台阶，内容离"文件"更远一步——乐谱/舞台/转播三隐喻（待验证 · active）
- [[compute-locus-spectrum-c03]] 本地 DCC 渲染是光谱的"本地重计算端"实例——像素由渲染器输出、模型负责规划操作修正（待验证 · active）
- [[compute-locus-spectrum-c04]] 跨位面组合形态——云端语音 API 的 viseme 事件流驱动本地渲染载体，时间轴是两个位面的耦合接口（可用 · active）
- [[compute-locus-spectrum-c05]] 云端渲染推流层的延迟成本首批实测量化——首帧固有成本=握手 RTT+渲染冷启动，媒体流直连不经后端、每场只付一次（已验证 · active）
- [[compute-locus-spectrum-c06]] 云端渲染推流层内部再分两条合成路线——素材回放+局部神经渲染 vs 单图逐帧生成；并发单位成本与资产结构是层内判据（待验证 · active）
- [[compute-locus-spectrum-c07]] 3D 内容生产为光谱补"离线生产端"实例——神经 3D 生成可端侧实时 vs Agent+Blender 云端高延迟；可参数化编辑的工程资产仍归传统工具路线（待验证 · active）
- [[compute-locus-spectrum-c08]] 云端渲染推流层的弱网判据是每帧 RTP 包数而非像素或码率——像素→比特→包数三步换算都不是线性的（8 倍像素→2.4 倍码率→5 包 vs 1~2 包/帧），多包帧在 RTT > 抖动缓冲时必死；照片数字人码率只低约 2.4 倍而非一个数量级，真正差异是可解码性（已验证 · active）
- [[compute-locus-spectrum-c09]] 程序化视频为光谱补"离线逐帧端"——同在本地 JS/GPU 涂像素，实时播放与离线导出的区别是时间源而非计算位置；渲染位置要与图形技术、操作入口分开判断（待验证 · active）

**说明本页关联的 Claim**

- [[clock-driven-rendering]] `extends` 本页：[[compute-locus-spectrum-c09]]
- [[frame-driven-rendering]] `extends` 本页：[[compute-locus-spectrum-c09]]
- [[programmatic-video]] `uses` 本页：[[compute-locus-spectrum-c09]]
- [[viseme]] `uses` 本页：[[compute-locus-spectrum-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-26：框架随动态SVG上下篇成形，loop-harvest 按"同系列同批成文、宁缺勿滥"挂候选，复核阈值定为"第三方独立引用"。
- 2026-08-30 / 2026-09-04：两轮 extract 维持挂候选；数字人三路线 Claim 先行注入 [[voice-live-agent]]。
- 2026-09-12：Blender 系列01/03/04（独立新批次）命中复核阈值——本地 DCC 渲染补齐光谱左端、viseme 路线提供跨位面组合形态，用户裁决升格建页。voice-live-agent 页的三路线 Claim 保留（该页视角是 avatar 选型），本页收判据框架本身。
- 2026-09-16：注入 Voice Live 系列03 首帧成本量化 Claim——第 ④ 层（云端渲染推流）获建页后首批生产实测数据续证。
- 2026-10-02：注入 Voice Live 系列12 三步换算 Claim——第 ④ 层层内判据新增"每帧包数决定可解码性"，修正"照片数字人码率低一个数量级"口径为约 2.4 倍；弱网降级实施归方法页 [[weak-network-adaptive-degradation]]。
- 2026-10-14：注入 Remotion 系列02/03 Claim——程序化视频补"离线逐帧端"：同层内时间源（时钟 vs 帧号）是与计算位置正交的维度，离线导出可把计算挪到云函数并行；渲染位置与图形技术、操作入口分开判断。工作流归方法页 [[programmatic-video]]。
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 5 条
- 2026-11-24：/revalidate——确认 5（四层光谱、三隐喻标为理论长效；DCC 本地端；viseme 跨位面 0.7 → 0.8，按官方文档核对 55 项系数 / 60 FPS / 100 ns tick；首帧延迟补 WebRTC 适用范围）。

## 关联概念

- [[voice-live-agent]] — `grounds` 数字人三条技术路线的选型判据（计算发生在哪里）由本光谱提供
- [[spatial-intelligence]] — `uses` 借空间智能的两条 3D 内容生产路线（神经 3D 生成 / Agent + DCC）补出光谱的离线生产端实例（候选）

## 来源日记

- [[浏览器动态内容的计算光谱]] — 框架来源：四层光谱表、三隐喻、数字人三路线、Inspector 实探
- [[动态SVG全景]] — 光谱第 ① 层的能力与边界（上篇）
- [[Blender系列01：为什么是Blender]] — "像素由渲染器输出"工作流
- [[Blender系列03：虎式坦克实战]] — 本地渲染 + 可移植播放实例
- [[Blender系列04：人物面试动画实战]] — viseme 跨位面组合形态
- [[Voice-Live系列03：数字人出场延迟优化]] — 云端渲染推流层的首帧成本量化实测
- [[Remotion系列02：快速上手]] — 渲染三维度（图形技术/渲染位置/输出方式）、客户端 vs 服务端渲染
- [[Remotion系列03：从洛杉矶飞到上海]] — Render on the server 实为本机渲染、Blender 资产 + 浏览器 WebGL 光栅化主片
- [[Voice-Live系列12：数字人弱网表现]] — 5.2.1 自适应调带宽而非包数、5.2.2 像素→比特→包数三步换算、照片数字人 2.4 倍修正

## 修改记录

- 2026-12-25 14:30｜人工（/edge-claims 确认）｜去掉关系 compute-locus-spectrum `contrasts` online-learning｜—｜退役关系 [[compute-locus-spectrum]] `contrasts` [[online-learning]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f3f26067
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[compute-locus-spectrum]] `grounds` [[voice-live-agent]]｜—｜批准关系 [[compute-locus-spectrum]] `grounds` [[voice-live-agent]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f3f26067
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜改回候选 compute-locus-spectrum `uses` spatial-intelligence｜—｜改为候选 [[compute-locus-spectrum]] `uses` [[spatial-intelligence]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0f228ee4
