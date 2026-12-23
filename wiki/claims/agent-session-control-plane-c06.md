---
title: "会话分 Ephemeral 与 Durable 两种——Ephemeral 靠沙箱 TTL 兜底防泄漏但到期后静默换空白沙箱；Durable 每轮 checkpoint、空闲暂停、保留期到才删，空闲阈值不宜短于几分钟"
id: agent-session-control-plane-c06
tags:
  - wiki
  - claim
---

### Claim: 会话分 Ephemeral 与 Durable 两种——Ephemeral 靠沙箱 TTL 兜底防泄漏但到期后静默换空白沙箱；Durable 每轮 checkpoint、空闲暂停、保留期到才删，空闲阈值不宜短于几分钟
- **ID**：agent-session-control-plane-c06
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-12
- **最近更新**：2026-11-29
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-12｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列05：会话生命周期与回收]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> Ephemeral：一个沙箱用到底，OpenSandbox 侧 30 分钟 TTL，只在一轮执行中且离过期不到 10 分钟才续期。实测 TTL 到点即删；之后再发消息不报错——控制面连旧沙箱失败，1.2 秒从预热池换新沙箱把这一轮发过去，但文件与上下文全没了，用户侧没有任何"上下文已丢失"提示，渠道层不提示就像 agent 失忆。好处是控制面整个没了也不泄漏，适合一次性代码审查、批处理。Durable：每轮结束 checkpoint、空闲超 `pauseAfterIdle` 暂停拆 Pod、来消息恢复、最后活动后保留 `retention` 才清理，沙箱本身不设 TTL。每次恢复用户多等约 10 秒，阈值压得太短省下的 VM 时间换来频繁等待；交互式编码助手用 Durable 且阈值不短于几分钟。快照机制与耗时见 [[actor-snapshot-scheduling]]。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2ee73dd6
