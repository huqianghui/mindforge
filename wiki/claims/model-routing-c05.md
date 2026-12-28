---
title: "路由粒度应是任务不是 input——任务级绑定 + 缓存总账决定升降级不对称，Jev 回答的是\"是否值得打破绑定\""
id: model-routing-c05
tags:
  - wiki
  - claim
---

### Claim: 路由粒度应是任务不是 input——任务级绑定 + 缓存总账决定升降级不对称，Jev 回答的是"是否值得打破绑定"
- **ID**：model-routing-c05
- **关于**：[[model-routing]]、[[decision-policy-executor-split]]、[[system-one-model]]
- **关于关系**：[[decision-policy-executor-split]] `implements` [[model-routing]]；[[decision-policy-executor-split]] `implements` [[system-one-model]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]、[[Notes/tool/codex/jev-router/README|jev-router README]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **最近核实**：2026-09-27
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 本人实测｜2026-09-27｜旁证｜[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]｜步骤：网关实测同回合缓存读取，只支撑"缓存总账"一点
  - 推断｜2026-09-27｜支持｜[[Notes/tool/codex/jev-router/README|jev-router README]]
  - 推断｜2026-09-27｜支持｜[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]

> 本页 CodexSaver 范式是 agent 主动把子任务派给廉价模型；Codex 系列07 走另一条路：provider 层透明路由（目录别名 auto-jev + 本机回环网关），Codex 本身不知道后面换了谁。核心修正是粒度：按每次 input 换模型看似最省，但缓存不跨模型共享——算例：留在 A 读 10 万 token 历史按缓存价 10% 等价 1 万 token，切到 B 无缓存按普通价（A 的 20%）等价 2 万，B 单价便宜五倍这一次仍贵一倍。所以以 thread 为绑定范围、turn_id 防同回合重判，只有新任务/要求重评/能力缺口才重判；升级看能力缺口与关键验证反复失败，降级等任务结束且价格与预测齐全（价格字段为 null 时禁止纯成本降档、不报告节省）；最小保持 300 秒、冷却 120 秒。effort 与模型进同一个 Choice（28 个合法组合），`X-Jev-Effort-Policy: auto|fixed` 显式策略头区分用户手选与客户端默认。已实测：同回合第二次请求读取 15,995 与约 17,400 个缓存 token；已实现未启用：分层兜底与联合 effort（离线 62 项测试）。

> 2026-12-23 合并重复 Claim：decision-policy-executor-split-c04 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 12:04｜迁移（第 6 批）｜时效类别 （无）→理论与方法；新增证据 本人实测/旁证、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c74bfa3b
- 2026-12-23 12:58｜Claude Code（合并重复）｜关于 model-routing→model-routing、decision-policy-exe…；新增证据 推断/支持；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 e9c95a3e
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 （无）→decision-policy-executor-split `extends…｜不变｜补「关于关系」：这条 Claim 说明了 decision-policy-executor-split extends model-routing｜校验 ce4a048e
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 decision-policy-executor-split `extends…→decision-policy-executor-split `impleme…｜不变｜关系类型按用户裁决改写：decision-policy-executor-split extends model-routing｜校验 7b6aee6d
- 2026-12-25 14:23｜/edge-claims｜关于关系 decision-policy-executor-split `impleme…→decision-policy-executor-split `impleme…｜不变｜边 Claim 归位：Jev 回答的是是否值得打破绑定——判断与执行分开（2026-12-25 第三轮，用户确认准则）｜校验 69b95b47
- 2026-12-28 10:11｜人工（用户裁决，Claude Code 执行）｜关于关系 decision-policy-executor-split `impleme…→decision-policy-executor-split `impleme…｜不变｜冲突检测边层面问题裁决（2026-12-28）：system-one-model produces 三分模式删去，反方向 implements 已表达｜校验 29c5065e
