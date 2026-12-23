---
title: "候选是\"接收地址\"不是源地址；host 与 srflx 共用同一个本地 socket（base）；prflx 是对端从检测包学到的地址；STUN 与 TURN 候选同时收集——\"直连优先、relay 保底\"是选择顺序而非时间顺序"
id: ice-nat-traversal-c03
tags:
  - wiki
  - claim
---

### Claim: 候选是"接收地址"不是源地址；host 与 srflx 共用同一个本地 socket（base）；prflx 是对端从检测包学到的地址；STUN 与 TURN 候选同时收集——"直连优先、relay 保底"是选择顺序而非时间顺序
- **ID**：ice-nat-traversal-c03
- **关于**：[[ice-nat-traversal]]
- **来源**：[[Voice-Live系列16：传输层概念对齐]]
- **首次出现**：2026-10-08
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-08｜支持｜[[Voice-Live系列16：传输层概念对齐]]
  - 规范｜2026-10-08｜支持｜[RFC 8445 ICE](https://www.rfc-editor.org/rfc/rfc8445)
- **复核**：2026-11-16 确认——依据：来源 [[Voice-Live系列16：传输层概念对齐]]（2026-10-14 修订），修订后原文仍含本条的数字与结论

> 候选写在 SDP 里告诉对端"往这里发，我收得到"。srflx 只是 host 那个 socket 经 NAT 后在外面"看起来"的地址；relay 的 base 在 TURN 服务器上，数据先封装交给 TURN 代发。**prflx（peer reflexive）**：对称 NAT 下发往不同目的地址会分配不同外网端口，STUN 服务器看到的地址对对端没用；对端收到检测包后把实际看到的源地址记为新候选——这是"不配 STUN 服务器也能通"的原因之一。STUN 与 TURN 不是二选一：ICE 一开始同时收集各类候选、配对后并行检测，不是 STUN 失败才试 TURN；TURN 是 STUN 的扩展，Allocate 应答本身带公网映射，配 TURN 通常顺带拿到 srflx——这正是 Azure 只下发一台 TURN 的原因。离不开 TURN 的情形：两端都在对称 NAT 后、出站 UDP 被封（企业网 / 部分 VPN / 酒店，TURN 走 TCP 或 TLS 443）、只允许 HTTP 代理出网。连 Azure 这类公网媒体服务器时，真正离不开 TURN 的主要是"出站 UDP 被封"（推断）。STUN 与 TURN 的代价不对称：STUN 回答一个小请求后不参与，TURN 全程转发所有媒体、带宽成本高所以要凭据。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.8（RFC 8445 查证；对称 NAT 下靠 prflx 连公网服务器为推断）→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d7d6dabd
