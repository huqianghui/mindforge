---
title: "客户端防限流最容易犯三类错——本地账本窗口比服务端窄、账本只活在内存里跨不过刷新、把限流当成永久失败；限流应解析 Retry after 等满再试一次"
id: voice-live-agent-c26
tags:
  - wiki
  - claim
---

### Claim: 客户端防限流最容易犯三类错——本地账本窗口比服务端窄、账本只活在内存里跨不过刷新、把限流当成永久失败；限流应解析 Retry after 等满再试一次
- **ID**：voice-live-agent-c26
- **关于**：[[voice-live-agent]]
- **来源**：[[Voice-Live系列13：数字人配额与限流]]
- **首次出现**：2026-10-03
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-10-03｜支持｜[[Voice-Live系列13：数字人配额与限流]]
  - 官方文档｜2026-12-28｜支持｜[Quotas and limits for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits)｜Avatars used in Voice Live follow the quotas and limits described in Real-time text-to-speech avatar；S0 实时头像 2 new connections per minute，说话最长 30 分钟、空闲 5 分钟；Voice Live 每资源 100 个新连接 / 分钟、无单独并发会话配额。"Retry after 7.0s"报错文案官方未写
- **复核**：2026-12-28 确认——依据：[Quotas and limits for Azure Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits)

> ① 客户端自己记"每窗口最多 N 次"的账本思路对，但窗口长度若凭一次观测反推，就会比服务端的 60 秒窄：2 次/20 秒等于 6 次/分钟，账本会放行一个必然被拒的请求。会话关闭后过二三十秒再连，本地窗口已过、服务端窗口未过，正是现场那句 "Retry after 7.0s" 的来路；花同一份额度的路径有三条——自愈重新握手、主动切换媒体模式、全新会话，服务端看来完全一样。② 账本若是组件内状态，每次挂载都是空的；而配额是资源级的，跨页面、跨标签页、跨用户，"重新开始"、刷新、同一资源上第二个用户同时开始、管理员后台试听都会绕过保护；本地持久化也只护得住同一标签页，多人同时开始只能靠提并发或排队。③ 建连前的错误分支把"无效模型""不支持的区域"标成永久失败、不再重连是对的，但限流相反，服务端明确告诉你等多久就能成功；和永久错误归为一类，结果是等 7 秒就能看到数字人却被直接降级。另外要补一条限流专用日志，因为服务端侧观测不到被拒事件。

## 修改记录

- 2026-12-23 11:22｜迁移（第 1 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9cefa77b
- 2026-12-28 13:45｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Quotas and limits fo…；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：官方配额：Voice Live 头像沿用实时头像配额，S0 每分钟 2 个新连接、按资源计；支持"服务端窗口按分钟、配额是资源级"两个前提｜校验 1e1adee8
