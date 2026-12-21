---
title: "选择顺序看画面跟着什么变——只跟状态变用 CSS / SVG，跟实时数据每帧变才上 Canvas，元素极多或 3D 再上 WebGL"
id: retained-vs-immediate-mode-c02
tags:
  - wiki
  - claim
---

### Claim: 选择顺序看画面跟着什么变——只跟状态变用 CSS / SVG，跟实时数据每帧变才上 Canvas，元素极多或 3D 再上 WebGL
- **ID**：retained-vs-immediate-mode-c02
- **关于**：[[retained-vs-immediate-mode]]
- **来源**：[[Canvas实践：从数字人到知识图谱]]、[[SVG实践：我和AI之间的视觉语言]]
- **首次出现**：2026-11-01
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> 音波球只区分"在听 / 在说"时 CSS 动画就够，浏览器自己播、JS 不用每帧参与；要让波形跟着真实音量起伏，就要每帧读 Web Audio 音量、每帧重画，这时才需要 Canvas（代价：JS 每秒约 60 次 + 远端 WebRTC 音频接入 Web Audio 多一条链路；不显示时 `cancelAnimationFrame` 停掉）。实践样本：演进页几百个点、每个都要响应鼠标、样式要与页面 CSS 一致 → SVG；知识图谱 150 节点 527 关系的力导向布局、还会增长 → Canvas 图谱库；地图与 3D 地标 → WebGL。只分析画面（黑屏检测、取色、截帧）用一块不显示的离屏 Canvas 读像素。
