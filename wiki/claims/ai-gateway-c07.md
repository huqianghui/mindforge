---
title: "LLM proxy 的配置要以 runtime 的 CRD 为唯一来源、单向投影过去——每个 Agent 一把 key、每个 Team 一个 proxy team；proxy 控制台只用来看用量、设 Team 总预算、发集群外的 key"
id: ai-gateway-c07
tags:
  - wiki
  - claim
---

### Claim: LLM proxy 的配置要以 runtime 的 CRD 为唯一来源、单向投影过去——每个 Agent 一把 key、每个 Team 一个 proxy team；proxy 控制台只用来看用量、设 Team 总预算、发集群外的 key
- **ID**：ai-gateway-c07
- **关于**：[[ai-gateway]]
- **来源**：[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
- **首次出现**：2026-11-17
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
- **复核**：2026-12-27 待定——依据：[LiteLLM Virtual Keys](https://docs.litellm.ai/docs/proxy/virtual_keys) 只能印证 key 挂单个 team_id；operator 单向投影、控制台改动被调和覆盖等是自建 runtime 的行为，本轮没有新的实测，无法复核

> 常驻实现里 Portal 只把操作写成 CRD，operator 用 master key 调 LiteLLM 管理 API：Agent → 一把 Virtual Key（别名含 Agent 名加 UID，模型 = 共享访问组 + 自己的路由，月度预算、并发、RPM、TPM）；Team → 一个 LiteLLM team（模型列表留空，权限放在 key 上）；owner → team 成员（不发 key）；Team 上的智能路由 → 一个内部名注册的路由模型。operator 只写不读，三种在控制台改东西的后果：key 限额下次调和被改回；路由修改 operator 不监听，要等 Team 有改动才被覆盖，中间两边不一致；共享模型在控制台改任何一项会把整块设置写进数据库，此后 Helm 里的值悄悄失效、界面无提示。Team 映射的坑：每把 key 只能挂一个 team，两个团队选了同一个 Team 就共用花费与总预算——一个团队一个 Team，可复用的规格放在 Policy 与 Sandbox。控制台和管理 API 同端口，嵌入 Portal 后会二次登录，能挡住的只有前面那层 Entra；按路径第一段做 owner 检查的 ingress 会把挂载前缀当成 Agent 名返回 403，要单独放行并把浏览器的 `Authorization` 头还给 LiteLLM。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bfa332f9
- 2026-12-27 19:31｜Loop⑥｜复核 （无）→2026-12-27 待定——依据：[LiteLLM Virtual Keys…｜不变｜待定：按官方规范与文档复核（2026-12-27）｜校验 a49f12d5
