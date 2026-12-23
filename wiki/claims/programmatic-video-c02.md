---
title: "\"交互式视频\"要先拆成参数化与实时交互两类——视频文件本身不能响应输入，实时交互本质是\"以视频形态呈现的网页\"，靠嵌入式播放器实现"
id: programmatic-video-c02
tags:
  - wiki
  - claim
---

### Claim: "交互式视频"要先拆成参数化与实时交互两类——视频文件本身不能响应输入，实时交互本质是"以视频形态呈现的网页"，靠嵌入式播放器实现
- **ID**：programmatic-video-c02
- **关于**：[[programmatic-video]]
- **来源**：[[Remotion系列01：Agent-Skills与帧号驱动渲染]]
- **首次出现**：2026-10-13
- **最近更新**：2026-10-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-13｜支持｜[[Remotion系列01：Agent-Skills与帧号驱动渲染]]

> 参数化视频：用户先提交输入，系统据此生成定制视频，视频不可交互（Remotion `inputProps` + 服务端批量渲染，HyperFrames 数据驱动生成 HTML，能力相当）。实时交互：画面随操作即时变化，必须在浏览器实时运行。播放器对比——Remotion Player 是 React 组件，composition 直接渲染在宿主页面，`inputProps` 实时传入有文档保障；HyperFrames Player 是 Web Component，composition 在 Shadow DOM 内的沙箱 iframe 中运行，宿主不限框架，有 `play/pause/seek`、区间播放与 `disable-click-to-play`，但传入用户输入的 `setRuntimeData()` 文档只列名称、无参数与示例，跨域只能用播放器 API。结论：由宿主控制播放两者都行（HyperFrames 更轻）；用户输入实时改画面 Remotion 更确定；交互状态都无法直接导出，需记录为参数再做一次参数化渲染。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 73fb93a9
