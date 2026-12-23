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
- **最近更新**：2026-10-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-20｜支持｜[[A2UI协议解析]]

> 三层逻辑划分：Protocol Runtime（解析、校验、Surface 生命周期、按序增量更新）、Component Adapter（协议组件映射到框架组件、数据绑定、操作转 action）、View Library（企业 Design System 真正绘制）。官方 Web 实现把前两层共性抽成 `@a2ui/web_core`，React / Angular / Lit 复用——协议逻辑共享、UI 适配分开，减少 Renderer 间行为差异。已有 React 组件库的企业：选定协议版本 → 挑适合动态组合的组件定义自有 Catalog → 基于 web_core 写适配 → 建测试。A2UI 不要求重做组件，要求一层能理解协议的 Renderer。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 331d0988
