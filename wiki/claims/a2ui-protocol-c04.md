---
title: "展示 ≠ 授权——UI 的 Data Model 不是业务数据的权威来源，客户端回传的数据不可信"
id: a2ui-protocol-c04
tags:
  - wiki
  - claim
---

### Claim: 展示 ≠ 授权——UI 的 Data Model 不是业务数据的权威来源，客户端回传的数据不可信
- **ID**：a2ui-protocol-c04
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
  - 规范｜2026-12-27｜支持｜[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)｜sendDataModel 为 true 时，renderer 在发给 agent 的每条消息元数据里带上整个 Surface 的数据模型（默认 false）；授权与回传数据校验是本条的设计推论，规范未单独规定
- **复核**：2026-12-27 确认——依据：[A2UI Protocol v1.0](https://a2ui.org/specification/v1.0-a2ui/)（createSurface 的 sendDataModel 说明）

> 要分清三件事：Agent 能不能展示这个按钮、当前用户能不能看到它、当前用户能不能真正执行操作。点击按钮只证明用户触发了一个 UI 操作，"按钮不显示"也不能当授权机制；Data Model 里带回来的客户 ID 后端要重新校验。`sendDataModel` 开启后整个 Surface 数据模型随 action 发给 Agent 及中间编排层，不该让 Agent 看到的数据不要放进去。A2UI 限制了组件与交互能力，但不单独解决 Prompt Injection；Catalog 里若放了 `ExecuteCommand` 这类组件，协议也救不了。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8d4875f4
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-10-24→2026-12-27；复核 （无）→2026-12-27 确认——依据：[A2UI Protocol v1.0](…；新增证据 规范/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按官方规范与文档复核（2026-12-27）｜校验 e33c89f6
