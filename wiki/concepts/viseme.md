---
title: "Viseme（视觉音素）"
created: "2026-09-25"
updated: "2026-11-23"
tags:
  - wiki
  - concept
  - voice
  - avatar
  - tts
aliases:
  - "视觉音素"
  - "口型单位"
related:
  - "[[speech-technology-stack]]"
  - "[[voice-live-agent]]"
  - "[[compute-locus-spectrum]]"
  - "[[grapheme-to-phoneme]]"
---

# Viseme（视觉音素）

## 摘要

Viseme（vis- = see）是**眼睛看到的最小口型单位**，与 phoneme（音素，耳朵听到的最小语音单位）构成 `-eme` 词族（还有 grapheme 字素、morpheme 语素——各领域的最小功能单位）。关键关系：**多个 phoneme 映射到同一个 viseme**——/p/ /b/ /m/ 听起来不同但口型都是"双唇闭合→打开"；人眼能区分的口型数量远少于人耳能区分的音素数量，Azure 为 en-US 定义了 22 个 viseme ID（0–21）。

viseme 是语音驱动动画领域的基础单位，跨 TTS、数字人、3D 动画三个子域：TTS 引擎在合成音频的同时输出 viseme 时间轴（Voice Live 事件 `response.animation_viseme.delta`：`viseme_id` + `audio_offset_ms`），下游渲染层（云端神经渲染或客户端 blendshape/骨骼动画）按时间轴驱动口型。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[viseme-c01]] viseme 序列比音素序列更接近渲染层——这是口型输出协议选 viseme 时间轴而非音素序列的原因（待验证 · active）
- [[viseme-c02]] viseme 是离散的驱动信号，渲染输出是连续的——"查表贴图"是误解，实际是协同发音条件下的神经渲染（待验证 · active）
- [[viseme-c03]] "viseme 是数字人准入闸门"约束的是"谁来出声"，不约束"头怎么动"（待验证 · active）
- [[viseme-c04]] viseme 时间轴是云端计算与本地渲染两个位面的耦合接口，客户端自渲染要守六条同步规则（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[compute-locus-spectrum-c04]] 跨位面组合形态——云端语音 API 的 viseme 事件流驱动本地渲染载体，时间轴是两个位面的耦合接口（可用 · active）
- [[voice-live-agent-c12]] 数字人 avatar=云端神经视频合成 + viseme 时间轴 + WebRTC 推流——浏览器退化为显示器（待验证 · stale）

**说明本页关联的 Claim**

- 本页 `uses` [[compute-locus-spectrum]]：[[compute-locus-spectrum-c04]]
- [[voice-live-agent]] `uses` 本页：[[voice-live-agent-c12]]
<!-- CLAIMS:END -->

## 冲突与演进

- **来源更正与降级（2026-11-23 /revalidate）**：1 条降级。客户端渲染那条 Claim 的来源原写作"Blender系列04：口型同步实战——从音量包络到viseme的渐进式改造与三维口型架构"，git 历史里没有这个标题，是 09-12 抽取时记错的出处；实际出处是 Blender 系列 04 与 Voice Live 系列 05。核对原文后：viseme 驱动的客户端渲染只核对了文档、没有接入，原文"实证"改为"方案"；正文按原文的六条同步规则重写；置信度 0.7 → 0.6。

- 08-26/09-12 两轮裁决为"Claim 分散注入"（voice-live-agent / compute-locus-spectrum / speech-technology-stack）；VL05 首篇定义性深入命中复评触发条件，2026-09-25 用户裁决升格建页。分散注入的 Claims 保留原页，本页收定义与词族框架。

## 关联概念

- [[speech-technology-stack]] — `part-of` TTS/Speech Out 环节的口型输出单位
- [[compute-locus-spectrum]] — `uses` viseme 时间轴是"云端计算 × 本地渲染"跨位面组合形态的耦合接口

## 来源日记

- [[2026-09-23-周三]] — Voice Live 两类数字人头像讨论与成文（VL05）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 viseme `extends` grapheme-to-phoneme｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 cfc4f563
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 viseme `part-of` speech-technology-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 cfc4f563
