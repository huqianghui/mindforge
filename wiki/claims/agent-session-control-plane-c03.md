---
title: "控制面靠每个 harness 一个适配器驱动多种编码 CLI——拼命令行、解析输出成统一事件流、记住原生会话 ID；弹出确认即判本轮失败"
id: agent-session-control-plane-c03
tags:
  - wiki
  - claim
---

### Claim: 控制面靠每个 harness 一个适配器驱动多种编码 CLI——拼命令行、解析输出成统一事件流、记住原生会话 ID；弹出确认即判本轮失败
- **ID**：agent-session-control-plane-c03
- **关于**：[[agent-session-control-plane]]、[[agent-harness]]
- **关于关系**：[[agent-session-control-plane]] `uses` [[agent-harness]]
- **来源**：[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]、[[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]
- **首次出现**：2026-11-10
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-10｜支持｜[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
  - 推断｜2026-11-10｜支持｜[[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]（2026-11-15 修订）、[[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> Claude Code、Codex、Copilot CLI、OpenCode、Pi 五种 CLI 的非交互免确认参数、输出格式、续接方式各不相同，适配器抹平差异。harness 一旦弹"要不要允许"就直接判失败——沙箱里没人点确认，这是免确认运行的另一面。原生会话 ID 不存控制面数据库，而是写进工作区小文件、与 harness 本地会话文件放一起随 checkpoint 走；新沙箱从快照恢复后先读它再决定新建还是续接。解析出的事件带稳定事件 ID 逐条入库，再经带游标的 SSE 推给渠道，断线从游标续读，渠道不需要知道背后是哪个 harness。harness 不只是"装个二进制"：版本由平台钉死并关自动更新、离线模式不连厂商服务、模型只走平台网关。多协议适配见 [[harness-portability-spectrum]]。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 55b0b74b
