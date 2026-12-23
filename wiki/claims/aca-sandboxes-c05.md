---
title: "挂起恢复在 Memory 模式下进程原样还在，但挂起期间 guest 时钟是冻结的；默认自动挂起实测为 600 秒（文档写 300 秒）"
id: aca-sandboxes-c05
tags:
  - wiki
  - claim
---

### Claim: 挂起恢复在 Memory 模式下进程原样还在，但挂起期间 guest 时钟是冻结的；默认自动挂起实测为 600 秒（文档写 300 秒）
- **ID**：aca-sandboxes-c05
- **关于**：[[aca-sandboxes]]
- **来源**：[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **最近核实**：2026-11-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-27｜支持｜[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]｜步骤：Memory 模式挂起后恢复，进程仍在，guest 时钟在挂起期间冻结；默认自动挂起时长实测
  - 官方文档｜2026-11-27｜支持｜[Sandbox lifecycle in ACA Sandboxes](https://learn.microsoft.com/en-us/azure/container-apps/sandboxes-snapshots-state-management)

> 后台计数进程挂起 35 秒再恢复，PID 不变、计数接着走，但 guest 开机时长只走了 3 秒——沙箱里的代码感觉不到自己睡过，恢复后 token、租约可能已经过期。stop 约 4 秒、resume 约 2 秒；最后一次活动十多分钟后沙箱确实自己停了。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 794dd6bc
