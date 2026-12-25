---
title: "在 AKS 上自建 agent runtime 的理由只剩三类，前提是团队愿意长期维护控制面；A、C 类放 Foundry、只把 B 类放 AKS 的混合布局可共用同一租户与 agent 身份"
id: foundry-agent-type-selection-c12
tags:
  - wiki
  - claim
---

### Claim: 在 AKS 上自建 agent runtime 的理由只剩三类，前提是团队愿意长期维护控制面；A、C 类放 Foundry、只把 B 类放 AKS 的混合布局可共用同一租户与 agent 身份
- **ID**：foundry-agent-type-selection-c12
- **关于**：[[foundry-agent-type-selection]]、[[agent-runtime]]
- **关于关系**：[[agent-runtime]] `grounds` [[foundry-agent-type-selection]]
- **来源**：[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-11-13｜旁证｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]｜步骤：AKS 系列实测（控制面单副本删 Pod 5 秒恢复、100 并发逐请求授权），只支撑"自建要维护控制面"
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]｜选型建议
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列10：为什么在AKS上自建]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 三类理由：① 直接跑现成编码 CLI——Hosted 要求容器实现 Responses 或 Invocations，这些 CLI 不说这些协议，要用就得自己包一层（参考实现的适配器做的正是这件事）；② 沙箱规格——Hosted 最大 2 vCPU / 4 GiB，编码 agent 快照镜像就 1.46 GB，大仓库构建与全量测试 2 vCPU 常不够，GPU 更不用说，AKS 由节点池定规格；③ 出站粒度——Hosted 可走客户 VNet、工具经 Toolbox，但"某 agent 只能读某仓库不能推、撤销 1 秒多生效"这一级要自己搭。代价清单（几天 PoC 就撞上）：单副本 + SQLite 发版即停、多副本要自加 lease 与 fencing；回收只从状态库往外做；突发下逐请求授权先垮（51 个 503、0 个 429）；一项申请缺批准整个应用新会话 503；Claude Code root 下要 `IS_SANDBOX=1`；令牌服务要自写、代表用户要管理员同意；再加订阅策略（Key Vault 创建即关公网、Service Bus SAS 被禁、PostgreSQL 两区开不了、集群每天半夜停机）。不愿意长期维护控制面，三个理由再充分也应先想能否在 Hosted 那侧绕过去。十篇 PoC 的总结判断，选型本身未在真实项目验证。

## 修改记录

- 2026-12-23 11:16｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 本人实测/旁证、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c9a6a952
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-runtime `grounds` foundry-agent-t…｜不变｜边 Claim 归位：论断说明 [[agent-runtime]] `grounds` [[foundry-agent-type-selection]]（2026-12-25 用户确认按预判写回）｜校验 95aebeef
