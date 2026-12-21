---
title: "路由粒度是任务不是 input——升降级不对称，Jev 回答的是\"当前情况是否值得打破绑定\"而非\"这条消息属哪一档\""
id: decision-policy-executor-split-c04
tags:
  - wiki
  - claim
---

### Claim: 路由粒度是任务不是 input——升降级不对称，Jev 回答的是"当前情况是否值得打破绑定"而非"这条消息属哪一档"
- **ID**：decision-policy-executor-split-c04
- **关于**：[[decision-policy-executor-split]]、[[system-one-model]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **置信度**：0.75
- **状态**：active

> Codex 请求自带 `thread_id` / `turn_id` / `context_window_id`，网关以 thread 为绑定范围、用 turn_id 阻止同回合重复判断；任务可跨多 turn，绑定在任务开始时建立，只有明确事件（新任务、要求重评、能力缺口）才重判。原因是缓存账：缓存不跨模型共享，切换后新模型冷启动；算例——留在 A 读历史 10 万 token 按缓存价 10% 等价 1 万，切到 B 无缓存按普通价（A 的 20%）等价 2 万，B 单价便宜五倍这一次仍贵一倍。所以升级看能力缺口/关键验证反复失败/任务范围扩大，降级等任务结束或明确新任务且价格与预测齐全；最小保持 300 秒、冷却 120 秒、只改 effort 也刷新保持时间否则保持期被绕过。effort 规则：请求里的 `reasoning.effort: low` 无来源标记分不清用户手选还是客户端默认，靠显式策略头 `X-Jev-Effort-Policy: auto|fixed` 传意图并在出站前剥离；max/ultra 不进自动池。已实测：同回合第二次请求读取 15,995 与约 17,400 个缓存 token；Jev 首选 gpt-5.6-terra 下一回合保持、手动 Astra 直通。
