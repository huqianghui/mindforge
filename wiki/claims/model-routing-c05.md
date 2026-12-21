---
title: "路由粒度应是任务不是 input——任务级绑定 + 缓存总账决定升降级不对称，Jev 回答的是\"是否值得打破绑定\""
id: model-routing-c05
tags:
  - wiki
  - claim
---

### Claim: 路由粒度应是任务不是 input——任务级绑定 + 缓存总账决定升降级不对称，Jev 回答的是"是否值得打破绑定"
- **ID**：model-routing-c05
- **关于**：[[model-routing]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]、[[Notes/tool/codex/jev-router/README|jev-router README]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> 本页 CodexSaver 范式是 agent 主动把子任务派给廉价模型；Codex 系列07 走另一条路：provider 层透明路由（目录别名 auto-jev + 本机回环网关），Codex 本身不知道后面换了谁。核心修正是粒度：按每次 input 换模型看似最省，但缓存不跨模型共享——算例：留在 A 读 10 万 token 历史按缓存价 10% 等价 1 万 token，切到 B 无缓存按普通价（A 的 20%）等价 2 万，B 单价便宜五倍这一次仍贵一倍。所以以 thread 为绑定范围、turn_id 防同回合重判，只有新任务/要求重评/能力缺口才重判；升级看能力缺口与关键验证反复失败，降级等任务结束且价格与预测齐全（价格字段为 null 时禁止纯成本降档、不报告节省）；最小保持 300 秒、冷却 120 秒。effort 与模型进同一个 Choice（28 个合法组合），`X-Jev-Effort-Policy: auto|fixed` 显式策略头区分用户手选与客户端默认。已实测：同回合第二次请求读取 15,995 与约 17,400 个缓存 token；已实现未启用：分层兜底与联合 effort（离线 62 项测试）。
