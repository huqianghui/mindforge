---
title: "controller 的周期复查也是调和——Agent CRD controller 每 20 秒按 tag 重新解析 skills 包 digest，tag 被挪动时 Pinned 只在 status 告警、Track 生成新 revision"
id: reconciliation-loop-c05
tags:
  - wiki
  - claim
---

### Claim: controller 的周期复查也是调和——Agent CRD controller 每 20 秒按 tag 重新解析 skills 包 digest，tag 被挪动时 Pinned 只在 status 告警、Track 生成新 revision
- **ID**：reconciliation-loop-c05
- **关于**：[[reconciliation-loop]]
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-13｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 往同一个 `reviewer:v1` 推新内容后 28 秒内两个 agent 都有反应：Pinned 的 revision 仍指向原 digest，status 多一条 `bundleTagMoved` 写明钉住哪个、tag 现在指向哪个；Track 自动生成新 revision 指向新 digest，旧 revision 保留、在用的会话不受影响。期望状态（spec + 策略）与真实状态（registry 里 tag 当前指向）的比对是同一结构；区别在于修偏差的动作由策略决定是"告警交给人"还是"自动跟随"——与标签守护"只自动修能安全修的"同一判断。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 24818537
