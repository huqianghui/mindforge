---
title: "按 Agent 的月度美元预算同样是软上限——花费在响应后才知道，超了之后拒绝下一次，挡不住单次超支；对人不在时自主运行的常驻 agent 影响更大"
id: ai-gateway-c08
tags:
  - wiki
  - claim
---

### Claim: 按 Agent 的月度美元预算同样是软上限——花费在响应后才知道，超了之后拒绝下一次，挡不住单次超支；对人不在时自主运行的常驻 agent 影响更大
- **ID**：ai-gateway-c08
- **关于**：[[ai-gateway]]
- **来源**：[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]、[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
- **首次出现**：2026-11-16
- **最近更新**：2026-12-27
- **最近核实**：2026-12-27
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列12：常驻实例与会话调度]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
  - 官方文档｜2026-12-27｜支持｜[Budgets and spend limits（LiteLLM）](https://docs.litellm.ai/docs/proxy/users)｜调用前按数据库里已记的花费检查预算，超了才拒绝；budget reservation“reduces concurrent overspend without making the cap a hard ceiling”
- **复核**：2026-12-27 修订（细节）——依据：[Budgets and spend limits（LiteLLM）](https://docs.litellm.ai/docs/proxy/users)；更新状态码与预算预留说明，软上限的判断不变

> 与上面"token 限流在响应后结算"是同一机制在美元维度上的表现：放行还是拒绝由 key 上的规则决定，超限流返回 429；预算用完的状态码随版本变化，当前官方文档默认 422 `budget_exceeded`、路由层预算返回 429。LiteLLM 新增的预算预留（budget reservation）会先扣住请求的估算花费，能减少并发超支，官方说明仍不是硬上限。常驻 agent 可能在人下线后跑满一整晚，单次与夜间的超支都挡不住。Team 总预算只能在 LiteLLM 控制台手工设，CRD 里没有声明式写法。要硬上限，仍需请求进来时先做预算检查或把 max_tokens 纳入策略。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 文档 + 配置核对→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 86bbe1a9
- 2026-12-27 19:31｜Loop⑥｜最近更新 2026-11-29→2026-12-27；复核 （无）→2026-12-27 修订（细节）——依据：[Budgets and spen…；新增证据 官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订（细节）：按官方规范与文档复核（2026-12-27）｜校验 3c4e1613
