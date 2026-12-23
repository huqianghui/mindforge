---
title: "常驻实现在\"能装什么、能花多少\"上做得扎实，出站逐请求授权、高风险动作审批、容量配额、跨日志追溯四块，Portal 与 LiteLLM 两个控制台都没有"
id: agent-runtime-c08
tags:
  - wiki
  - claim
---

### Claim: 常驻实现在"能装什么、能花多少"上做得扎实，出站逐请求授权、高风险动作审批、容量配额、跨日志追溯四块，Portal 与 LiteLLM 两个控制台都没有
- **ID**：agent-runtime-c08
- **关于**：[[agent-runtime]]
- **来源**：[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]、[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]
- **首次出现**：2026-11-17
- **最近更新**：2026-12-21
- **最近核实**：2026-12-21
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]
- **复核**：2026-12-21 修订（冲突 #9）——依据：来源系列 13 里的"两边"指 Portal（operator）与 LiteLLM 两个控制台；会话调度形态的逐请求授权与撤销已实测（[[agent-sandbox-c15]]、[[resident-vs-session-agent-runtime-c02]]），标题主语改正

> 按系列 11 的清单逐项对照常驻实现：harness 白名单、skill 白名单与按 Team 发布、模型白名单、每个 Agent 的预算与限流、Kata 与 Sandbox 的资源边界，都由 CRD 声明、operator 执行，规则执行不了一律不放行（Policy 读不到或无效则挂起 Agent、吊销 key，拿到执行证据才标为已生效）。两边都缺的四块：① 出站只到 Cilium 的"公网黑名单、内网白名单、按域名封禁"，做不到"某 agent 对某资源的某动作"，也没有撤销后秒级生效；② push、建 PR、部署、调外部系统都在 agent 手里，没有人工审批点——对人下线后还在自主推进的常驻 agent 更要紧；③ 一个 Team 或一个人最多几个 Agent、共占多少 Kata 容量没有上限；④ 日志之间没有共同的会话或轮次 ID，Portal 自己不记操作审计。LiteLLM 已自带、operator 未接的 Guardrails、MCP 网关、Tool Policies、Agents 模块可以复用，但接法应与 key、team 一样从 CRD 单向投影。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b792ca1a
