---
title: "调用的单位是会话、结果是流式产出且先在沙箱外落库、回收归会话层而不是沙箱 TTL——这是 agent 调用与普通 API 调用的三处根本差别"
id: agent-session-control-plane-c01
tags:
  - wiki
  - claim
---

### Claim: 调用的单位是会话、结果是流式产出且先在沙箱外落库、回收归会话层而不是沙箱 TTL——这是 agent 调用与普通 API 调用的三处根本差别
- **ID**：agent-session-control-plane-c01
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]、[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-09
- **最近更新**：2026-11-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 一个编码 agent 从被 Teams @ 到被回收走十步，只有分配沙箱、放配置、启动 harness 三步在沙箱里。第一条消息建会话，之后同线程的每条消息是会话里的一轮；两天后追问时原 Pod 多半已不在，但会话还在，harness 凭原生会话文件接上下文。harness 每输出一段先在沙箱外持久化再推给渠道，渠道订阅输出流而不是阻塞等返回，沙箱中途挂掉已产出内容不丢。固定 TTL 会在长任务或 checkpoint 做到一半时删沙箱，合理做法是空闲超阈值先 checkpoint 再暂停、超保留期才删除，并另有按标签对账的兜底（见 [[reconciliation-loop]]）。运行时分四层：编排 / 会话层（平台，沙箱外）、harness（第三方、版本平台固定，沙箱内）、agent 逻辑（AGENTS.md / skills / 现场生成的代码，沙箱内）、治理（平台，沙箱外）；应用作者只写第三层。
