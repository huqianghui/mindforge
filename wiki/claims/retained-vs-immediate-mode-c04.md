---
title: "保留模式对 AI 友好、立即模式对 AI 不友好——SVG 是 AI 能读能改、能 diff 的文本，Canvas 在 DOM 里只是空标签"
id: retained-vs-immediate-mode-c04
tags:
  - wiki
  - claim
---

### Claim: 保留模式对 AI 友好、立即模式对 AI 不友好——SVG 是 AI 能读能改、能 diff 的文本，Canvas 在 DOM 里只是空标签
- **ID**：retained-vs-immediate-mode-c04
- **关于**：[[retained-vs-immediate-mode]]
- **来源**：[[SVG实践：我和AI之间的视觉语言]]、[[Canvas实践：从数字人到知识图谱]]
- **首次出现**：2026-11-01
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> SVG 对人是图、对 AI 是文本：坐标写在 `<rect x y>`、`<path d>` 里，AI 读得懂改得动，人用 `git diff` 逐行审——"我看图提意见，AI 改文本，两边改同一个文件"。反向缺口：AI 写 SVG 时看不到渲染结果，中文字宽、字体替换、`text-anchor` 会让估算偏差，所以每张图写完先 `rsvg-convert` 成 PNG 让 AI 看图核对。Canvas 画出来只有像素，Computer Use / Browser Use 碰到 Canvas 页读不到结构只能退回截图识别；对策是把读像素与判断逻辑分开，判断写成吃像素数组的纯函数，不起画布、不接视频流就能单测。
