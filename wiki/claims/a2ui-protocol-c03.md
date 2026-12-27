---
title: "Renderer 是协议运行时而非组件库——有组件库 ≠ 有 A2UI Renderer，协议追求交互语义互操作而非像素一致"
id: a2ui-protocol-c03
tags:
  - wiki
  - claim
---

### Claim: Renderer 是协议运行时而非组件库——有组件库 ≠ 有 A2UI Renderer，协议追求交互语义互操作而非像素一致
- **ID**：a2ui-protocol-c03
- **关于**：[[a2ui-protocol]]
- **来源**：[[A2UI协议解析]]
- **首次出现**：2026-10-20
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]
  - 官方文档｜2026-12-27｜支持｜[A2UI SDKs](https://a2ui.org/concepts/sdks/)｜官方 SDK 分 Core、Agent、Renderer 三层；TypeScript Core 包 `@a2ui/web_core` 支持 v0.8、v0.9.1、v1.0，Renderer SDK 覆盖 Flutter、React、Lit、Angular、SwiftUI、Jetpack Compose；社区 React、Ember 渲染器也基于 web_core
- **复核**：2026-12-27 确认——依据：[A2UI SDKs](https://a2ui.org/concepts/sdks/)、[A2UI 渲染器生态](https://a2ui.org/ecosystem/renderers/)

> 三层逻辑划分：Protocol Runtime（解析、校验、Surface 生命周期、按序增量更新）、Component Adapter（协议组件映射到框架组件、数据绑定、操作转 action）、View Library（企业 Design System 真正绘制）。官方 Web 实现把前两层共性抽成 `@a2ui/web_core`，React / Angular / Lit 复用——协议逻辑共享、UI 适配分开，减少 Renderer 间行为差异。已有 React 组件库的企业：选定协议版本 → 挑适合动态组合的组件定义自有 Catalog → 基于 web_core 写适配 → 建测试。A2UI 不要求重做组件，要求一层能理解协议的 Renderer。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 331d0988
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 确认——依据：[A2UI SDKs](https://a…；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 ecd00333
