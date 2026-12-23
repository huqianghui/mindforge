---
title: "音量包络驱动是\"简化口型同步\"与\"精细口型同步\"的分界——只认音量不认发音"
id: speech-technology-stack-c08
tags:
  - wiki
  - claim
---

### Claim: 音量包络驱动是"简化口型同步"与"精细口型同步"的分界——只认音量不认发音
- **ID**：speech-technology-stack-c08
- **关于**：[[speech-technology-stack]]
- **来源**：[[Blender系列04：人物面试动画实战]]
- **首次出现**：2026-09-07
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-07｜支持｜[[Blender系列04：人物面试动画实战]]｜步骤：Blender 动画里用音量包络驱动口型实现，并与 viseme 方案逐项对比局限
  - 官方文档｜2026-11-29｜支持｜[Get facial position with viseme](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)
  - 官方文档｜2026-11-29｜支持｜[语言支持表](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts)
- **复核**：2026-11-29 确认——依据：[[Blender系列04：人物面试动画实战]] 自 09-12 后只有 10-14 改名、内容无修订；精细口型一侧依赖的 Azure 数据仍成立：[Get facial position with viseme](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme)"Each frame (in 60 FPS) contains an array of 55 facial positions"，[语言支持表](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts) zh-CN 支持 Viseme ID + Blend shapes

> 简化口型同步的可复用实现：对每句音频按 60 Hz 计算音量包络（48 kHz 采样、每窗 800 采样求 RMS），用**第 88 百分位做自适应参考值**（不同声音音量不同，不能用固定阈值），减底噪门限归一到 0–1，再做 `**0.75` 幂次压缩（让小音量也有可见开口）；渲染端在每个视频帧对 60 Hz 包络线性插值驱动嘴部形态键（60 Hz → 24 fps）。效果与局限都清晰：说话张合、停顿回落、各角色各随自己的台词——但**只认音量不认发音**，"b/p/m"的闭唇、"哦"的圆唇它都不知道，强音不一定张大嘴。这就是分界线：精细口型必须走 viseme/面部系数路线（与最终音频对齐的时间轴数据），且渲染端要有对应控制面——只有三个形态键的角色接 55 项 BlendShapes 不叫精细同步。工程验收口径：24 fps 一帧约 41.7 毫秒，先把关键闭唇与可听辅音的偏移控制在 1–2 帧内（这是验收目标，不是人类感知阈值，也不是 API 精度保证）。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.75（实测实现 + 局限逐项分析）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 69abff1d
