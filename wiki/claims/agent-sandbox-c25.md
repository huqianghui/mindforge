---
title: "自己掌控的云上沙箱有两种用法——agent 在本机、只把命令送进去（墙只围住被送进去的那部分执行），或 agent 整个住进去（循环、工具调用、会话状态都在墙里，本机只是遥控器）"
id: agent-sandbox-c25
tags:
  - wiki
  - claim
---

### Claim: 自己掌控的云上沙箱有两种用法——agent 在本机、只把命令送进去（墙只围住被送进去的那部分执行），或 agent 整个住进去（循环、工具调用、会话状态都在墙里，本机只是遥控器）
- **ID**：agent-sandbox-c25
- **关于**：[[agent-sandbox]]、[[agent-in-sandbox-remote-control]]
- **关于关系**：[[agent-in-sandbox-remote-control]] `implements` [[agent-sandbox]]；[[agent-in-sandbox-remote-control]] `implements` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列15：几种沙箱的区分]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
  - 推断｜2026-11-28｜支持｜[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]

> 前一种由 agent 的 skill 教它调 `aca sandbox exec`，必须另外禁止它在本机执行，key 也在本机；后一种见 [[agent-in-sandbox-remote-control]]，在沙箱里可以跳过所有审批，因为墙在外面。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 63c95da6
- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜关于关系 agent-sandbox `part-of` agent-in-sandbo…→agent-in-sandbox-remote-control `implem…｜不变｜「关于关系」随边的方向修正一起改：关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 0e8edaa7
