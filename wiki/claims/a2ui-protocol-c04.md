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
- **最近更新**：2026-10-24
- **置信度**：0.75
- **状态**：active

> 要分清三件事：Agent 能不能展示这个按钮、当前用户能不能看到它、当前用户能不能真正执行操作。点击按钮只证明用户触发了一个 UI 操作，"按钮不显示"也不能当授权机制；Data Model 里带回来的客户 ID 后端要重新校验。`sendDataModel` 开启后整个 Surface 数据模型随 action 发给 Agent 及中间编排层，不该让 Agent 看到的数据不要放进去。A2UI 限制了组件与交互能力，但不单独解决 Prompt Injection；Catalog 里若放了 `ExecuteCommand` 这类组件，协议也救不了。
