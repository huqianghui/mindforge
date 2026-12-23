---
title: "多租户平台上 harness 自身也当不可信——编码 harness 连同工具与工作区整个放进 Kata、沙箱内免确认运行；判断标准不按命令分，而按\"内容是否由模型 / 不可信数据决定 + 能碰到什么\""
id: agent-sandbox-c09
tags:
  - wiki
  - claim
---

### Claim: 多租户平台上 harness 自身也当不可信——编码 harness 连同工具与工作区整个放进 Kata、沙箱内免确认运行；判断标准不按命令分，而按"内容是否由模型 / 不可信数据决定 + 能碰到什么"
- **ID**：agent-sandbox-c09
- **关于**：[[agent-sandbox]]、[[agent-harness]]、[[kata-containers]]
- **关于关系**：[[agent-harness]] `constrains` [[agent-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]、[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]
- **首次出现**：2026-11-09
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-09｜支持｜[[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]
  - 推断｜2026-11-09｜支持｜[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> harness 读模型输出、网页、README、用户上传文件，都可能带 prompt injection，被劫持后手里正好有 shell 和文件工具。Claude Code / Codex / Copilot CLI 的"调用前确认"和进程级沙箱（bubblewrap、seatbelt、landlock）在多租户平台上只能当第二层：平台上的 agent 多由 Teams 消息或定时任务叫起、没人点确认，进程级沙箱与宿主共享内核。编码 harness 拆不成"loop 在外、bash 在内"——Read / Edit / Grep 默认操作本地文件系统，拆开就得把每个文件工具改成远程调用，那是改造 harness 而非部署 harness。必须留在沙箱外的四类：模型 key / Git token / 云凭据；授权决策；模型路由、配额、计费；checkpoint 与恢复控制、保留期、审计、人工审批。默认做法：第三方编码 harness 一律整体进沙箱（拓扑 A）；自写 loop 先问"是否处理大量不可信内容且握高权限工具"，是则同样进沙箱，否则放外面、代码执行进沙箱（拓扑 B，注意 confused deputy，见 [[credential-out-of-sandbox]]）；两者可组合为外层 loop + 受控子会话。成本差别：拓扑 A 每会话独占一个 VM，拓扑 B 的 loop 可跨租户共享。一个参考实现在 AKS Kata 上实测。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f8a0dbf5
