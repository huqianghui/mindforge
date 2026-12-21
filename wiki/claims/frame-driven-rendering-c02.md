---
title: "任意帧可独立计算推出两项工程性质——帧段并行渲染与确定性输出"
id: frame-driven-rendering-c02
tags:
  - wiki
  - claim
---

### Claim: 任意帧可独立计算推出两项工程性质——帧段并行渲染与确定性输出
- **ID**：frame-driven-rendering-c02
- **关于**：[[frame-driven-rendering]]
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **置信度**：0.8
- **状态**：active

> 每一帧只依赖帧号（和输入参数），不依赖前一帧何时生成，所以可以把不同帧段分配给多台机器并行渲染——Remotion Lambda 与 `@hyperframes/aws-lambda` 都基于这一性质；时钟驱动的动画必须从头顺序播放，无法拆分。同一性质也给出确定性（HyperFrames 文档："same input, same frames, same output"），使渲染结果可以进入 CI 与回归测试。
