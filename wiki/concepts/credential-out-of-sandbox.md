---
title: "Credential Out of Sandbox"
created: "2026-11-14"
updated: "2026-11-29"
tags:
  - wiki
  - concept
  - agent
  - agent-runtime
  - sandbox
  - security
  - egress
  - credential-injection
aliases:
  - "凭据不进沙箱"
  - "出口注入凭据"
  - "egress credential injection"
  - "宿主中介沙箱"
related:
  - "[[agent-runtime]]"
  - "[[agent-sandbox]]"
  - "[[copilot-managed-runtime]]"
  - "[[agent-session-control-plane]]"
  - "[[entra-agent-id]]"
  - "[[ai-gateway]]"
  - "[[relationship-based-access-control]]"
---

# Credential Out of Sandbox（凭据不进沙箱）

## 摘要

凭据不进沙箱是 agent 沙箱"门怎么管"的核心做法：沙箱里的代码（harness、模型生成的脚本）拿不到任何原始密钥，也拿不到"读取密钥"所用的身份；它访问外部资源只能走沙箱外的一条出站路，由可信的中介组件认出请求来自哪个会话、判定能不能放行，放行之后才把真实凭据加到请求上。harness 需要的 API key 只是一个占位符。

前提是把沙箱里的一切当作不可信：harness 读的是模型输出、网页、仓库 README，随时可能被 prompt injection 劫持，所以请求里的任何头都可能是它自己写的。这一思路已在多个平台独立出现（2026-12-28 起计入 ACA Sandboxes 的出站代理）：Copilot Managed Runtime 的宿主中介（两层 iframe + CSP + JSON-RPC 唯一出口）、OpenSandbox Credential Vault、Agent Substrate 的 `atenet-egress`、AKS 上 agentgateway + 凭据代理。凭据并没有从系统里消失，只是被移到了可信计算基里，授权规则仍要按资源和动作收窄。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[credential-out-of-sandbox-c01]] 多个独立平台的同一做法——沙箱只有一个受控出口，凭据由出口处的可信中介注入；机制可以是 egress 代理，也可以是浏览器宿主中介（可用 · active）
- [[credential-out-of-sandbox-c02]] 网关认证书不认请求头——身份只从 mTLS 连接取，沙箱带来的认证头与身份头一律剥掉；授权请求体由网关填写，动作由命中的路由决定而不是 agent 声称要做什么（已验证 · active）
- [[credential-out-of-sandbox-c03]] 凭据在授权通过之后的最后一跳才出现——凭据代理只被放行的请求调用、只看到 host 头看不到请求内容、每请求一次不缓存；按资源换短期凭据就放在这里（可用 · active）
- [[credential-out-of-sandbox-c04]] 令牌只在控制面与网关之间流转、沙箱里一张都没有——凭据代理按"证书 → Pod → 会话 → owner"链向令牌服务取该会话对下游的令牌，下游身份可以是平台、用户（OBO）或 agent 自己（可用 · active）
- [[credential-out-of-sandbox-c05]] 拆到沙箱外不自动更安全——loop 在外、沙箱当工具时，loop 读的沙箱输出同样可能被注入，若 loop 手握长期凭据就成了 confused deputy；对策是 loop 调外部资源也走同一网关与按会话授权（待验证 · active）
- [[credential-out-of-sandbox-c06]] 出口限制要有兜底——请求级的出站策略漏带一次就等于没有；沙箱命名空间要有一条封 169.254.0.0/16 的兜底策略，或在节点上限制元数据访问（已验证 · active）
- [[credential-out-of-sandbox-c07]] 沙箱里的 agent 默认连委托连接的存储都碰不到——broker 只在"不在沙箱"或"开了沙箱委托连接集成"时被授权，报错看起来像配置坏了（已验证 · active）
- [[credential-out-of-sandbox-c08]] 托管沙箱也能做到"key 不进沙箱"——ACA 把模型 token 存进 sandbox group 的 secret，由出站代理对模型端点 Transform 改写 Authorization，沙箱里只配假 token；而经 Dev Tunnel 接 VS Code 的交互模式做不到这一点（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[actor-snapshot-scheduling-c04]] 恢复时出站白名单按应用当前权限重新下发——撤销对暂停会话在恢复那一刻生效；而带内存的快照会把暂停时的凭据与身份一起冻住（已验证 · active）
- [[agent-sandbox-c05]] 凭据不进沙箱、由沙箱外的中介在出站时注入——多个独立平台的同一做法；注入点仍在可信计算基内，且不等于不能滥用授权（可用 · active）
- [[copilot-managed-runtime-c03]] 宿主中介沙箱——应用被装进两层 iframe、放在独立 usercontent 子域名下，CSP 把 fetch / 外部 iframe / Worker / CDN 全部限制为 self，唯一出口是交给宿主的 JSON-RPC `http/send`（已验证 · active）

**说明本页关联的 Claim**

- [[aca-sandboxes]] `implements` 本页：[[credential-out-of-sandbox-c08]]
- [[actor-snapshot-scheduling]] `constrains` 本页：[[actor-snapshot-scheduling-c04]]
- [[copilot-managed-runtime]] `implements` 本页：[[copilot-managed-runtime-c03]]
- 本页 `part-of` [[agent-sandbox]]：[[agent-sandbox-c05]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：摘要"四个平台"同步为"多个平台"，补 ACA Sandboxes
- 2026-12-28：/revalidate——复核 1 条：修订 1（c01）
- 2026-12-28：/revalidate——复核 2 条：修订 1（c03）、确认 1（c04）
- 2026-11-23：/extract-knowledge 收入系列 14，新增"沙箱 agent 默认拿不到委托连接存储"一条（单一参考实现，0.65）。

- 2026-10-29：`host-mediated-sandbox` 因三处来源同一产品 HOLD，作 [[copilot-managed-runtime]] Claim 收入。
- 2026-11-04：Agent 基础设施系列 02/03 出现两个非 Microsoft 低代码平台的同类实现，泛化为 `credential-out-of-sandbox`，作 [[agent-sandbox]] Claim 收入（0.75），仍不建页。
- 2026-11-14：两条复核阈值都满足——AKS Agent Runtime 系列 02 是第四个平台实现，系列 04 是专讲凭据代理与出口注入的实测文章。用户裁决建页，[[agent-sandbox]] 原 Claim 精简为指向本页，置信度 0.75 → 0.85。
- 2026-11-15：本轮 /extract-knowledge 收入 AKS Agent Runtime 系列补充篇与 03 / 05 / 07 / 10 / 11 的改动：新增"出口限制要有兜底"一条；出站网关的角色划分归口 [[ai-gateway]]，授权判断归口 [[relationship-based-access-control]]。

## 关联概念

- [[workload-identity]] — `uses` 网关只认连接上的证书（SAN）、不认请求头
- [[agent-runtime]] — `part-of` agent runtime 治理平面的凭据注入
- [[agent-sandbox]] — `part-of` 沙箱三件事中"门怎么管"一件的核心做法
- [[entra-agent-id]] — `uses` 下游身份是平台、用户还是 agent 自己，由令牌服务按会话换取
- [[relationship-based-access-control]] — `uses` "授权通过"由关系判断给出
- [[resident-vs-session-agent-runtime]] — `constrains` 令牌不进沙箱是两种运行形态共同的底线
- [[ai-gateway]] — `uses` 凭据由出口处的可信中介注入，AI 网关的出站网关角色是一种实现

## 来源日记

- [[Agent基础设施系列13：把coding-agent装进ACA沙箱]] — ACA 出站代理注入模型 token、沙箱里只有假值的实测
- [[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]] — 对照：交互模式下沙箱磁盘上有隧道登录 token
- [[2026-11-11-周三]] — AKS Agent Runtime 系列 04 出站治理 PoC + 成文
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] — 出站四个可信组件、八种请求实测、凭据代理日志
- [[AKS-Agent-Runtime系列02：Harness放在沙箱内还是沙箱外]] — 四类共享物中"凭据不共享"、拓扑 B 的 confused deputy
- [[AKS-Agent-Runtime系列09：Agent以谁的身份行事]] — 令牌服务与凭据代理的接法
- [[Agent基础设施系列02：Kubernetes上的Agent沙箱]] — OpenSandbox Credential Vault
- [[Agent基础设施系列03：kagent与Agent-Substrate]] — Agent Substrate 沙箱外注入
- [[AKS-Agent-Runtime系列03补充：沙箱后端agent-sandbox与OpenSandbox]] — OpenSandbox 不带策略时出站不受限
- [[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]] — 兜底在命名空间策略与节点元数据限制
- [[AKS-Agent-Runtime系列14：让PoC能交给别人部署]] — 沙箱 agent 的委托连接要显式开集成

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 credential-out-of-sandbox `constrains` resident-vs-session-agent-runtime｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 627da55c
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 credential-out-of-sandbox `uses` ai-gateway｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 8582c238
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 credential-out-of-sandbox `part-of` agent-runtime；批准关系 credential-out-of-sandbox `part-of` agent-sandbox｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 8582c238
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[credential-out-of-sandbox]] `uses` [[entra-agent-id]]｜—｜批准关系 [[credential-out-of-sandbox]] `uses` [[entra-agent-id]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8582c238
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[credential-out-of-sandbox]] `uses` [[relationship-based-access-control]]｜—｜批准关系 [[credential-out-of-sandbox]] `uses` [[relationship-based-access-control]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8582c238
- 2026-12-25 14:32｜人工（/edge-claims 确认）｜批准关系 [[credential-out-of-sandbox]] `uses` [[workload-identity]]｜—｜批准关系 [[credential-out-of-sandbox]] `uses` [[workload-identity]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 8582c238
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 credential-out-of-sandbox `contrasts` copilot-managed-runtime｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 e070ff58
