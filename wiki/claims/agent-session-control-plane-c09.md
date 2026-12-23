---
title: "fencing 挡住的是写入、挡不住执行——token 要一路带到真正产生副作用的出站网关，校验\"Pod 绑定的是不是当前 token\""
id: agent-session-control-plane-c09
tags:
  - wiki
  - claim
---

### Claim: fencing 挡住的是写入、挡不住执行——token 要一路带到真正产生副作用的出站网关，校验"Pod 绑定的是不是当前 token"
- **ID**：agent-session-control-plane-c09
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列06：会话管理与高可用]]、[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列06：会话管理与高可用]]
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]

> fencing token：lease 每被抢一次递增，写结果时带条件校验，旧主醒来后写入被拒。实测让持有者在主线程阻塞 45 秒（PID 1 收不到 SIGSTOP，改用 SIGUSR1）：新主 30 多秒后以 token=2 重做第一轮，旧主解冻后接着执行，两边同时跑第一轮重叠 11 秒多。fencing 开：旧主带 token=1 写入被拒，三轮各写一次；fencing 关：旧主在新主开始第二轮后又写一次第一轮，重复且乱序，随后确认消息才收到 `SessionLockLostError`——队列知道它丢了锁，但副作用已发生。真实 agent 的副作用（推代码、建 PR、回 Teams、调内部 API）几乎不经过控制面数据库，若沙箱里直接 `git push` 两边都会推。统一校验点只能是出站网关与授权决策点（见 [[credential-out-of-sandbox]]）：本来就核对"Pod 是否绑定在准备好的会话上"，再加一条"绑定是不是当前 token"；换主后沙箱重新绑定，旧主驱动的执行流在网关被拒。网关校验部分是设计推论，未实现。`fencing-token` 作为原子概念暂不单独建页（HOLD）。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2d21c835
