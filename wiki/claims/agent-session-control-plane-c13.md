---
title: "harness 弹出的确认不转发到渠道——先分清是 harness 自带的交互提示（配置关掉）还是真缺能力（授能力后重跑），再用权限档位、计划阶段一次性审批、预检和带检查点的失败把权限问题挪到执行前"
id: agent-session-control-plane-c13
tags:
  - wiki
  - claim
---

### Claim: harness 弹出的确认不转发到渠道——先分清是 harness 自带的交互提示（配置关掉）还是真缺能力（授能力后重跑），再用权限档位、计划阶段一次性审批、预检和带检查点的失败把权限问题挪到执行前
- **ID**：agent-session-control-plane-c13
- **关于**：[[agent-session-control-plane]]、[[agent-harness]]
- **关于关系**：[[agent-session-control-plane]] `uses` [[agent-harness]]
- **来源**：[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
  - 官方文档｜2026-12-28｜支持｜[Codex Configuration Reference](https://developers.openai.com/codex/config-reference)｜approval_policy 可设 never（use ... never for non-interactive runs）或 granular 按类别（sandbox_approval、rules、mcp_elicitations、request_permissions、skill_approval）放行或自动拒绝；只支持"配置关掉交互提示"一点
- **复核**：2026-12-28 确认——依据：[Codex Configuration Reference](https://developers.openai.com/codex/config-reference)

> 不转发的原因：卡着等人时沙箱、凭证、会话空耗，人可能几小时后才回；渠道那头看不到工作区无从判断；沙箱内容不可信，原样转发 harness 提示等于让注入内容借 agent 之口向真人要批准。做法：按任务类型配权限档位；超出档位先只读跑一轮产出计划与所需能力清单，控制面按结构化动作生成审批消息、批准人鉴权留审计、人只确认一次；启动前预检凭证与出口；失败时返回结构化的缺失能力并照常保存快照，同一权限原因不自动重试、按原因汇总反调档位。设计推论，未实测。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.6→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 620d4966
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-session-control-plane `uses` agen…｜不变｜边 Claim 归位：论断说明 [[agent-session-control-plane]] `uses` [[agent-harness]]（2026-12-25 用户确认按预判写回）｜校验 b782bad6
- 2026-12-28 14:48｜/revalidate｜最近更新 2026-11-15→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Codex Configuration …；新增证据 官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Codex 的 approval_policy 可设 never 或按类别自动拒绝，支持"harness 自带的交互提示用配置关掉"；其余权限档位、计划阶段审批、预检仍是未实测的设计｜校验 3b450115
