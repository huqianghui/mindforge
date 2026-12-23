---
title: "不能跑 JS 的环境只剩保留模式的声明式动画——GitHub README 与 PPT 的两种处理"
id: retained-vs-immediate-mode-c05
tags:
  - wiki
  - claim
---

### Claim: 不能跑 JS 的环境只剩保留模式的声明式动画——GitHub README 与 PPT 的两种处理
- **ID**：retained-vs-immediate-mode-c05
- **关于**：[[retained-vs-immediate-mode]]
- **来源**：[[SVG实践：我和AI之间的视觉语言]]、[[Canvas实践：从数字人到知识图谱]]
- **首次出现**：2026-11-01
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-01｜支持｜[[SVG实践：我和AI之间的视觉语言]]
  - 推断｜2026-11-01｜支持｜[[Canvas实践：从数字人到知识图谱]]

> GitHub 显示 README 时去掉 JS，Canvas 图谱是空白——把坐标提前算好写进 SVG，"镜头巡游"用 SMIL `<animate>` 实现（约 120 KB、66 个动画元素），外包链接跳到可交互版本。PowerPoint / Keynote 插入 SVG 只显示静态图形，SMIL 与 CSS 动画都不播：静态图按 2 倍分辨率转 PNG；动画逐帧渲染成 MP4（暂停全部动画、按帧设时间后截图，见 [[clock-driven-rendering]]）。只用 SMIL 与 CSS、不写 JS 的动态 SVG 在 Obsidian 与 GitHub 上都能直接播放。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 670580b1
