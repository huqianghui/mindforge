---
title: "事件路径负责\"及时\"、定时扫描负责\"全\"——可靠性来自两路都读当前状态再比对修正；修复要幂等，调节器只自动修它能安全修的，其余交给人"
id: reconciliation-loop-c01
tags:
  - wiki
  - claim
---

### Claim: 事件路径负责"及时"、定时扫描负责"全"——可靠性来自两路都读当前状态再比对修正；修复要幂等，调节器只自动修它能安全修的，其余交给人
- **ID**：reconciliation-loop-c01
- **关于**：[[reconciliation-loop]]、[[feedback-loop]]、[[negative-feedback]]
- **关于关系**：[[reconciliation-loop]] `uses` [[negative-feedback]]；[[reconciliation-loop]] `is-a` [[feedback-loop]]
- **来源**：[[Azure资源标签守护：事件订阅与定时扫描的自动修复]]
- **首次出现**：2026-10-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-26｜支持｜[[Azure资源标签守护：事件订阅与定时扫描的自动修复]]
  - 官方文档｜2026-12-28｜支持｜[Azure Event Grid Delivery and Retry](https://learn.microsoft.com/en-us/azure/event-grid/delivery-and-retry)｜至少一次投递、不保证顺序、重试耗尽后事件丢弃或进死信——事件路径只保证及时，不保证全，需定时扫描兜底；也要求处理端幂等
- **复核**：2026-12-28 确认——依据：[Azure Event Grid Delivery and Retry](https://learn.microsoft.com/en-us/azure/event-grid/delivery-and-retry)

> Event Grid 事件让检查在资源变更后及时发生，定时扫描看到某一时刻的全量状态；两路都"读真实状态 → 比对规则 → 修偏差"。修复幂等：只提交需修正的键、已合规直接返回、写后再读、资源已删就结束不重建。被策略禁用的 Key 认证只检测并交接、不自动改回；告警改为状态型、持续未恢复才通知、恢复不发信。未知资源类型先报错而非静默跳过。原为 [[feedback-loop]] 的运维域实例 Claim，建页后归口本页。

> 合并自 feedback-loop-c04（2026-12-21）：这是负反馈在运维域的形态（期望状态调和）。告警只把自动化解决不了的问题交给人——一次 6 秒超时、9 秒后自愈，仍发了 Sev1 Fired + Resolved 两封邮件，所以改为状态型告警、持续未恢复才通知、恢复不发信。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 7697d7e2
- 2026-12-23 16:37｜Claude Code（用户授权）｜关于关系 reconciliation-loop `part-of` feedback-…→reconciliation-loop `part-of` feedback-…｜不变｜补「关于关系」：这条 Claim 说明了 reconciliation-loop uses negative-feedback｜校验 ac2fac56
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 reconciliation-loop `part-of` feedback-…→feedback-loop `uses` negative-feedback；…｜不变｜关系类型按用户裁决改写：reconciliation-loop part-of feedback-loop｜校验 1bdc139a
- 2026-12-28 10:12｜人工（用户裁决，Claude Code 执行）｜关于关系 feedback-loop `uses` negative-feedback；…→reconciliation-loop `uses` negative-fee…｜不变｜冲突检测边层面问题裁决（2026-12-28）：negative-feedback is-a feedback-loop 成立，父类 uses 子类读不通，删去｜校验 50a098d1
- 2026-12-28 15:39｜/revalidate｜最近更新 2026-12-21→2026-12-28；时效类别 产品与服务→理论与方法；复核 2026-12-21 合并——并入重复 Claim feedback-loop…→2026-12-28 确认——依据：[Azure Event Grid Del…；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Event Grid 官方文档明确是至少一次投递、会重试、重试用尽可丢弃、不保证顺序，正好说明为什么事件路径不能单独保证"全"、需要定时扫描兜底；调和与幂等的设计由 Kubernetes 文档同向支持。｜校验 af03ae13
