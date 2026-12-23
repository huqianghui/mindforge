---
title: "ICE 两端对称——一条路径 = 我的候选 × 对端的候选，controlling 方 nominate；候选对优先级由 min(G, D) 主导，所以只要一端是 relay 整对就排后，但排序只决定\"都通时选谁\"，实测 UDP 通的网络上 relay 4 次胜出 3 次"
id: ice-nat-traversal-c04
tags:
  - wiki
  - claim
---

### Claim: ICE 两端对称——一条路径 = 我的候选 × 对端的候选，controlling 方 nominate；候选对优先级由 min(G, D) 主导，所以只要一端是 relay 整对就排后，但排序只决定"都通时选谁"，实测 UDP 通的网络上 relay 4 次胜出 3 次
- **ID**：ice-nat-traversal-c04
- **关于**：[[ice-nat-traversal]]
- **来源**：[[Voice-Live系列16：传输层概念对齐]]、[[Voice-Live系列10：ICE、STUN与TURN]]
- **首次出现**：2026-10-08
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-10-08｜支持｜[[Voice-Live系列16：传输层概念对齐]]｜n=4（同类开发网络里 relay 胜出 4 次，原因未查明）
  - 推断｜2026-10-08｜支持｜[[Voice-Live系列10：ICE、STUN与TURN]]
  - 规范｜2026-10-08｜支持｜[RFC 8445 ICE](https://www.rfc-editor.org/rfc/rfc8445)
- **复核**：2026-11-16 确认——依据：来源 [[Voice-Live系列16：传输层概念对齐]]（2026-10-14 修订），修订后原文仍含本条的数字与结论

> 完整过程：两端各自收集候选 → 经信令交换（我的成为对端的 remote candidates，反之亦然）→ 两端都把 local × remote 两两配成 candidate pair → 两端都发 STUN 检测 → controlling 一方 nominate，之后走 DTLS-SRTP。controlling 通常是发 offer 的一方，Voice Live 数字人上即浏览器。组合语义：host↔host 同局域网或双方公网；srflx/prflx↔host 我在 NAT 后、对端公网；srflx↔srflx 双方 NAT 后打洞成功；relay↔任意 我这边走 TURN。Voice Live 数字人上浏览器 host 是局域网地址，**host 必输**。优先级公式 `pair priority = 2^32 × min(G, D) + 2 × max(G, D) + (G > D ? 1 : 0)`（G = controlling 方候选优先级）——"直连优先、relay 保底"的数学体现。但实测：系列10 三次中两次 relay/udp 胜出、系列16 webrtc-internals 截图再一次 relay(udp) 胜出（local `0x37e1fff` 远低于 remote `0x64ffffff`），而浏览器到 TURN 走的就是 UDP，UDP 并未被封。**"保底"是排序语义，不等于很少用到**；排序靠后照样胜出与公式不矛盾，原因待查（检测完成先后 / nomination 时机 / srflx 那一对实际不通），且须把对端的检测与 nomination 一起算进去。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持、规范/支持｜等级 （无）→已验证；置信度 0.7（公式为 RFC 8445 原文；胜出统计 n=4 同类开发网络，relay 为何胜出原因未查明）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d07882ec
