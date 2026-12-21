---
title: "拿到会话锁却发现 lease 被占时不能 abandon——每次 abandon 消耗投递次数，lease 过期前消息就进死信、会话卡死；写入被拒要按原因分流"
id: agent-session-control-plane-c08
tags:
  - wiki
  - claim
---

### Claim: 拿到会话锁却发现 lease 被占时不能 abandon——每次 abandon 消耗投递次数，lease 过期前消息就进死信、会话卡死；写入被拒要按原因分流
- **ID**：agent-session-control-plane-c08
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列06：会话管理与高可用]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-14
- **置信度**：0.8
- **状态**：active

> 第一版"lease 被占就 abandon、过会儿再来"：硬杀后 Service Bus 4 秒放出会话锁，但 lease 还要 10 秒过期，三个副本轮流拿锁、abandon，第 1、2 轮耗光 10 次投递进了死信；第 3 轮被序号检查拒绝（没有乱序写入，但会话卡死）。修法：拿到会话锁就说明队列已确认只有自己在处理，lease 被占只能是旧主死了或卡住，守住锁边续边等旧 lease 过期再接手——改后 15 秒接管、三轮全落地。写入被拒时：token 被抢说明自己是旧主，放手不确认交给新主；序号接不上送死信并写明原因，不能悄悄确认。踩坑实测。
