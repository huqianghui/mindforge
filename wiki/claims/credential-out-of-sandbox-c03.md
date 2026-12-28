---
title: "凭据在授权通过之后的最后一跳才出现——凭据代理只被放行的请求调用、只看到 host 头看不到请求内容、每请求一次不缓存；按资源换短期凭据就放在这里"
id: credential-out-of-sandbox-c03
tags:
  - wiki
  - claim
---

### Claim: 凭据在授权通过之后的最后一跳才出现——凭据代理只被放行的请求调用、只看到 host 头看不到请求内容、每请求一次不缓存；按资源换短期凭据就放在这里
- **ID**：credential-out-of-sandbox-c03
- **关于**：[[credential-out-of-sandbox]]
- **来源**：[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
- **首次出现**：2026-11-11
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 推断｜2026-11-11｜支持｜[[AKS-Agent-Runtime系列04：出站治理与逐请求授权]]
  - 官方文档｜2026-12-28｜支持｜[Agentgateway v1.2.0 blog](https://agentgateway.dev/blog/2026-05-11-agentgateway-v1.2.0)｜外部授权可作后端策略，在选定后端后调令牌交换服务并把凭据放进 header / query / cookie
  - 官方文档｜2026-12-28｜支持｜[Generating an installation access token for a GitHub App](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app)｜安装令牌 1 小时过期，可用 repositories 参数限定到具体仓库
  - 官方文档｜2026-12-28｜限定｜[agentgateway External authorization](https://agentgateway.dev/docs/standalone/latest/documentation/configuration/security/authorization/external-authz)｜网关支持缓存授权结果（示例 5 分钟），"每请求一次不缓存"取决于配置
- **复核**：2026-12-28 修订——依据：[Agentgateway v1.2.0 blog](https://agentgateway.dev/blog/2026-05-11-agentgateway-v1.2.0)、[Generating an installation access token for a GitHub App](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app)、[agentgateway External authorization](https://agentgateway.dev/docs/standalone/latest/documentation/configuration/security/authorization/external-authz)

> 凭据代理是网关后端策略里的一个 extAuth 服务（十几行 Python），返回的 `authorization` 头加到发往上游的请求上。代理日志：被拒的请求没有对应调用；收到的请求只有 `host`，沙箱的假认证头与请求内容都没传过来——代理只负责给凭据，看不到 agent 在做什么；4 次放行对应 4 次调用。PoC 用的是权限很大的个人 CLI token，靠网关路由把用途限制在两个仓库的 GET 上，但 token 本身没这个限制；生产应换 GitHub App installation token（只授权所需仓库、一小时过期、由代理按资源换取）——代理拿得到资源是哪个，就能按资源选不同权限的凭据。（agentgateway 本身支持缓存授权结果，PoC 里没开，所以每请求调用一次；开缓存会改变这一点。）

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 dab42350
- 2026-12-28 16:18｜/revalidate｜最近更新 2026-11-29→2026-12-28；时效类别 产品与服务→实测经验；复核 （无）→2026-12-28 修订——依据：[Agentgateway v1.2.0 …；新增证据 官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：agentgateway 现有"后端外部授权（backend external auth）"能在选定后端后调用令牌交换服务并把返回凭据放进 header/query/cookie；GitHub App 安装令牌 1 小时过期、可限定仓库，均读到官方原句；但官方文档同时提供授权结果缓存（可缓存 5 分钟），"每请求一次不缓存"只对本 PoC 的配置成立，需限定。｜校验 e38ce2e5
