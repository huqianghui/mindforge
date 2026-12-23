---
title: "编排接入别家 agent 的镜像两式——dsh \"loop 内挂 sub-agent\" vs OpenHands \"loop 外包住执行体\""
id: agent-harness-c07
tags:
  - wiki
  - claim
---

### Claim: 编排接入别家 agent 的镜像两式——dsh "loop 内挂 sub-agent" vs OpenHands "loop 外包住执行体"
- **ID**：agent-harness-c07
- **关于**：[[agent-harness]]
- **来源**：[[Agent-Harness五平台对比]]
- **首次出现**：2026-08-31
- **最近更新**：2026-09-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-31｜支持｜[[Agent-Harness五平台对比]]
- **复核**：2026-11-07 待定——依据：dsh 与 OpenHands ACP 能力为产品细节，本轮未查

> 把别家 harness 纳入自己编排的两条对称路线：**dsh 在 loop 内挂**——sub-agent seam 有五个 provider（in-process spawn、fork、ACP、Codex、Claude Code），把整个外部 harness 挂为 sub-agent 是配置项而非改代码，dsh 的定位因此更像"编排层/胶水"而非直接竞品；**OpenHands 在 loop 外包**——经 ACP 把 Claude Code/Codex/Gemini CLI 接为后端 agent，用自己的编排、持久化、自动化外壳包住别家 harness（订阅额度 session 启动时注入，云端跑完为止）。选平台的核心判据由此明确：不是功能清单，而是"你要对 harness 拥有多大控制权、控制发生在哪一层"——loop 内（能力件级）还是 loop 外（架构层级）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2dc0720a
