---
title: "跨位面组合形态——云端语音 API 的 viseme 事件流驱动本地渲染载体，时间轴是两个位面的耦合接口"
id: compute-locus-spectrum-c04
tags:
  - wiki
  - claim
---

### Claim: 跨位面组合形态——云端语音 API 的 viseme 事件流驱动本地渲染载体，时间轴是两个位面的耦合接口
- **ID**：compute-locus-spectrum-c04
- **关于**：[[compute-locus-spectrum]]、[[viseme]]
- **关于关系**：[[viseme]] `uses` [[compute-locus-spectrum]]
- **来源**：[[Blender系列04：人物面试动画实战]]、[[浏览器动态内容的计算光谱]]
- **首次出现**：2026-09-07
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Get facial position with viseme](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)
  - 推断｜2026-09-07｜支持｜[[Blender系列04：人物面试动画实战]]
  - 推断｜2026-09-07｜支持｜[[浏览器动态内容的计算光谱]]
- **复核**：2026-11-24 确认——依据：[Get facial position with viseme](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)（blend shapes 每帧 60 FPS、每帧 55 项面部位置，`Audio offset` 单位为 100 纳秒 tick）；官方文档是新的独立来源，置信度 +0.1

> 光谱不只有"纯本地"和"纯云端"两类：Azure Speech 的 viseme 路线是**声音在云端合成、画面在本地渲染**的跨位面组合——55 项面部系数按 60 FPS 从云端事件流输出，驱动本地渲染载体（three.js blendshape、Live2D 部件、或 Blender 形态键 60FPS→24fps 时间换算）。耦合接口是时间轴：事件时间用 100 纳秒 tick、必须与最终音频同一时间映射，**不能用网络回调到达时间当动画时间**（事件在音频数据可用时触发，可能远早于播放）。这类组合的判据仍是同一条：哪部分内容复杂度高、实时性来自哪里，哪部分计算就落在对应位面——语音合成（生成式、重算力）留云端，形变渲染（结构已知、轻计算）留本地。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 74bef108
- 2026-12-25 14:23｜/edge-claims｜关于 compute-locus-spectrum→compute-locus-spectrum、viseme；关于关系 （无）→viseme `uses` compute-locus-spectrum｜不变｜边 Claim 归位：viseme 事件流驱动本地渲染，时间轴是两个位面的耦合接口（2026-12-25 第三轮，用户确认准则）｜校验 000bcd2e
