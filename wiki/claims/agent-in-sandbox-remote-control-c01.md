---
title: "agent 住进沙箱后，同一个修 bug 任务端到端约 35 秒，本地 agent 驱动沙箱要 2~4 分钟——差距主要来自每一步的 aca 往返，不是模型"
id: agent-in-sandbox-remote-control-c01
tags:
  - wiki
  - claim
---

### Claim: agent 住进沙箱后，同一个修 bug 任务端到端约 35 秒，本地 agent 驱动沙箱要 2~4 分钟——差距主要来自每一步的 aca 往返，不是模型
- **ID**：agent-in-sandbox-remote-control-c01
- **关于**：[[agent-in-sandbox-remote-control]]
- **来源**：[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **最近核实**：2026-11-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-27｜支持｜[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]｜n=1（同一个修 bug 任务，agent 住进沙箱端到端约 35 秒，对照本地驱动）
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]

> up 4.2 秒、push 2.8 秒、run 17.2 秒（4 轮、0.026 美元）、pull 4.2 秒、down 6.5 秒；本地 Copilot CLI 131 秒、Claude Code 229 秒（模型调用只占 51 秒）、VS Code Copilot 4 分 35 秒（含 15 次审批）。四次模型不完全一样，只能看量级。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持｜等级 （无）→已验证；置信度 0.6→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8039461f
