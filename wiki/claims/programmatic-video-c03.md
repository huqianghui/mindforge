---
title: "PPT 是在时间轴上配置动画，程序化视频是用代码定义画面随帧号变化的规律——由此得到数据驱动、参数化复用、AI 可生成、可版本管理四项优势"
id: programmatic-video-c03
tags:
  - wiki
  - claim
---

### Claim: PPT 是在时间轴上配置动画，程序化视频是用代码定义画面随帧号变化的规律——由此得到数据驱动、参数化复用、AI 可生成、可版本管理四项优势
- **ID**：programmatic-video-c03
- **关于**：[[programmatic-video]]
- **来源**：[[Remotion系列02：快速上手]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **置信度**：0.7
- **状态**：active

> 概念可直接映射：飞入/浮入 → `translateX/Y`，放大 → `scale`，淡入 → `opacity`，持续/开始时间 → 帧区间（`durationInFrames`、`from`），平滑开始结束 → `Easing`，弹跳 → `spring()`，动画顺序 → `<Sequence>`，幻灯片切换 → `<TransitionSeries>`。区别在本质：100 根柱子的图表一个循环即可依次错开入场；同一模板换文案数据配色批量产出；动画就是代码，agent 可直接生成、修改、复查；工程进 Git 改动可追溯可评审。易混点：CSS `transition` 按真实时间过渡不应使用，场景转场由 `@remotion/transitions` 实现。
