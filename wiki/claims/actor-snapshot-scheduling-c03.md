---
title: "快照耗时决定空闲阈值的下限——每轮结束 checkpoint 与暂停各 commit 一次、各约 30~40 秒，恢复约 10 秒；阈值短于 checkpoint 时暂停只能排队"
id: actor-snapshot-scheduling-c03
tags:
  - wiki
  - claim
---

### Claim: 快照耗时决定空闲阈值的下限——每轮结束 checkpoint 与暂停各 commit 一次、各约 30~40 秒，恢复约 10 秒；阈值短于 checkpoint 时暂停只能排队
- **ID**：actor-snapshot-scheduling-c03
- **关于**：[[actor-snapshot-scheduling]]
- **来源**：[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-12
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列05：会话生命周期与回收]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 控制面阶段记录：领预热沙箱 1.1 秒 + 初始化 0.1 秒；checkpoint 31~41 秒（4 次）；暂停 29~35 秒；恢复 9.5~11.2 秒（含重新下发出站白名单）。空闲阈值设为最小值 30 秒时，到点 checkpoint 还没做完，暂停排在它后面，一轮结束到 Pod 消失共 79 秒——两次 commit 内容几乎一样。阈值越短 Pod 释放越快、恢复越频繁。集群每天半夜自动停机重启后，暂停会话照常恢复。单环境实测。
