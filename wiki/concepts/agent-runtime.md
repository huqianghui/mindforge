---
title: "Agent Runtime"
created: "2026-11-16"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - agent-runtime
  - kubernetes
  - aks
aliases:
  - "Agent 运行时"
  - "agent runtime"
  - "AKS Agent Runtime"
  - "agent 运行环境"
related:
  - "[[agent-protocol-stack]]"
  - "[[agent-sandbox]]"
  - "[[agent-session-control-plane]]"
  - "[[ai-gateway]]"
  - "[[credential-out-of-sandbox]]"
  - "[[relationship-based-access-control]]"
  - "[[a2a-protocol]]"
  - "[[entra-agent-id]]"
  - "[[durable-execution]]"
  - "[[agent-harness]]"
  - "[[agent-framework]]"
  - "[[agent-platform]]"
  - "[[agent-infra-three-layers]]"
  - "[[resident-vs-session-agent-runtime]]"
  - "[[agent-memory-lifecycle]]"
  - "[[llm-serving]]"
  - "[[skill-runtime]]"
  - "[[actor-snapshot-scheduling]]"
  - "[[reconciliation-loop]]"
  - "[[foundry-agent-service]]"
  - "[[foundry-agent-type-selection]]"
  - "[[copilot-managed-runtime]]"
---

# Agent Runtime（Agent 运行时）

## 摘要

Agent Runtime 回答"agent 在哪跑、怎么隔离、怎么扩缩、崩了怎么续"。智能来自模型，可靠性来自 harness，**可运维性来自 runtime**。它把 harness 当成一个被托管、可替换的进程（[[agent-harness]]），给 framework 定义好的状态逻辑提供可靠的设施（[[agent-framework]]）；托管形态是 Foundry Hosted Agent，自建形态是 AKS 上的 Kata + 沙箱编排 + 控制面。

三层里新问题几乎都出在这一层。framework 和 platform 大多能沿用已有的软件工程与企业治理，runtime 则引出一整组新概念——它们各自有页：

- **执行**：隔离原语与沙箱编排（[[agent-sandbox]]）、actor 与执行单元分离（[[actor-snapshot-scheduling]]）
- **会话**：会话身份、收件箱、状态机、lease 与 fencing、回收对账（[[agent-session-control-plane]]、[[durable-execution]]、[[reconciliation-loop]]）
- **模型接入**：harness 的模型请求经网关认会话、转协议、限流（[[ai-gateway]]、[[harness-portability-spectrum]]）
- **治理**：凭据不进沙箱（[[credential-out-of-sandbox]]）、逐请求授权（[[relationship-based-access-control]]）
- **agent 之间**：A2A 调用、子会话只允许一跳（[[a2a-protocol]]）
- **身份**：agent 以谁的身份行事（[[entra-agent-id]]）

这一层有两种切法：按技术组件分四个子层（隔离、沙箱编排、持久执行、调度与生命周期），按一次调用经过的职责分三个平面（执行、会话、治理）。AKS 原生只覆盖执行和部分治理，会话平面一格都填不上。

在 AKS 上自建时，runtime 本身又有两种形态，两种都做过初步实验：**会话调度**（状态跟着会话走，按会话领沙箱、checkpoint、空闲回收，参考实现）和**常驻实例**（状态跟着人走，每人一个 StatefulSet 单副本 + HOME 盘，暂停即缩到 0，常驻实现）。两者共用"harness 关进 Kata、凭据不进沙箱、模型只走网关"的底线，分歧在状态、出站默认和记忆放在哪；会走向"轻量常驻入口 + 会话执行池"。怎么选、往下怎么对比、哪些客户场景对应哪种形态，见 [[resident-vs-session-agent-runtime]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-runtime-c01]] Runtime 内部有四个子层——隔离原语、沙箱编排、持久执行、调度与生命周期，各自不互相替代（待验证 · active）
- [[agent-runtime-c02]] Runtime 内部再按三个平面拆——执行、会话、治理，外加横切的定义与发现；AKS 原生只覆盖执行与部分治理，会话平面一格都填不上（待验证 · active）
- [[agent-runtime-c03]] 先问两个问题再决定要不要沙箱平台——执行不执行模型生成的代码、Runtime 要不要自主可控（待验证 · active）
- [[agent-runtime-c04]] 逐请求授权是突发流量下最先撑不住的一环——常态 p50 约 105 毫秒、大头是身份解析不是 OpenFGA；100 并发时决策点撞上超时返回 503，限流一次 429 都没触发（已验证 · active）
- [[agent-runtime-c05]] Kubernetes 原生机制守底线、L7 组件做判断——RBAC 只在 API server 上看主体与动词、NetworkPolicy 只认 IP 与端口；会话、终端用户、资源动作、模型和不可信的决策要另外补，社区组件提供底座、agent 语义这一层要自己写（待验证 · active）
- [[agent-runtime-c06]] Hosted Agent 替你做的每一项，自建都有开源对应；多承担的是运维——控制面升级、节点容量与预热池、会话数据库、冷启动调优、身份映射、网关策略、按 agent 归集 trace（可用 · active）
- [[agent-runtime-c07]] 同叫"暂停"，三种后端留下的东西不同——Substrate 留内存与文件、OpenSandbox + BatchSandbox 留整个 rootfs、agent-sandbox 只留 PVC；有状态连接在哪一种之后都要重建，重连归控制面（已验证 · active）
- [[agent-runtime-c08]] 常驻实现在"能装什么、能花多少"上做得扎实，出站逐请求授权、高风险动作审批、容量配额、跨日志追溯四块，Portal 与 LiteLLM 两个控制台都没有（待验证 · active）
- [[agent-runtime-c09]] 自建 runtime 交给别人部署时，最先坏的是"手工做过、仓库里没有"的东西——值按三类放：平台约定留在代码、环境值进配置、集群事实部署时现查（已验证 · active）
- [[agent-runtime-c10]] operator 代管的 Helm 升级会被同一次部署里 operator 自己的滚动更新打断——release 锁在 pending-upgrade，回滚到最后一个 deployed 版本再重跑（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-harness-c03]] Harness 面向 model，Agent Runtime 面向 infra——runtime 是同心圆外侧的正交承载层（待验证 · active）
- [[agent-platform-c02]] 在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与"协议到会话 API"的适配要自己写（可用 · active）
- [[ai-gateway-c13]] agentgateway 是通用 HTTP 和 gRPC 数据面、原生支持 LLM、MCP、A2A 三类流量——跨在平台治理和运行时之间，不属于 agent runtime，也不做注册发现、托管和身份（可用 · active）
- [[autoresearch-c05]] AutoResearch 结构映射到 Agent Runtime（待验证 · active）
- [[foundry-agent-service-c06]] Hosted Agents 已包了自建 agent runtime 里最费劲的几块——每会话 VM 沙箱、空闲释放与带状态恢复、会话与对话分开、部署即建 agent identity、按用户隔离会话（可用 · active）
- [[foundry-agent-type-selection-c01]] 选型主线唯一——是否需要自己控制 Agent Runtime（待验证 · active）
- [[foundry-agent-type-selection-c08]] Hosted Agent 运行时经济学——Session/Conversation 双 ID 生命周期脱节、per-session 计费无摊薄、冷启动无 benchmark（可用 · active）
- [[foundry-agent-type-selection-c12]] 在 AKS 上自建 agent runtime 的理由只剩三类，前提是团队愿意长期维护控制面；A、C 类放 Foundry、只把 B 类放 AKS 的混合布局可共用同一租户与 agent 身份（待验证 · active）
- [[model-context-protocol-c03]] 在 agent runtime 里 MCP 有三个落点——编码 harness 本身是 MCP 客户端，所以平台把会话 API 包成 MCP 工具；网关聚合多个 server 时一个起不来会拖垮整个入口；沙箱暂停会断开 MCP 连接，要由控制面在恢复时重建（可用 · active）

**说明本页关联的 Claim**

- [[agent-harness]] `contrasts` 本页：[[agent-harness-c03]]
- 本页 `contrasts` [[agent-platform]]：[[agent-platform-c02]]
- 本页 `grounds` [[foundry-agent-type-selection]]：[[foundry-agent-type-selection-c01]]、[[foundry-agent-type-selection-c08]]、[[foundry-agent-type-selection-c12]]
- [[agent-sandbox]] `part-of` 本页：[[agent-platform-c02]]
- [[agent-session-control-plane]] `part-of` 本页：[[agent-runtime-c02]]、[[agent-runtime-c06]]
- [[durable-execution]] `part-of` 本页：[[agent-runtime-c01]]
- [[foundry-agent-service]] `implements` 本页：[[foundry-agent-service-c06]]
- [[model-context-protocol]] `constrains` 本页：[[model-context-protocol-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c06）
- 2026-11-23：/extract-knowledge 收入系列 14，新增"交接时最先坏的是手工做过的事、值分三类"与"operator 代管的 Helm 升级被自身滚动打断"两条；期望状态与调和范围两条归 [[reconciliation-loop]]，入站报错定位归 [[agent-sandbox]]，沙箱 agent 的委托连接授权归 [[credential-out-of-sandbox]]。

- 2026-11-18：/extract-knowledge 收入系列 12、13。两种自建形态（会话调度、常驻实例）都已做过初步实验，形态选择单独建决策页 [[resident-vs-session-agent-runtime]]（harvest 原建议先作 Claim 注入，因两种形态均已实测而改为建页）；本页摘要补两种形态，新增治理覆盖一条。

- 2026-11-16：/revalidate（漂移复核）——1 条确认、1 条修订（Substrate 成熟度）；新增"三种暂停语义"一条，跨后端的判断放在本页，各后端细节仍归 [[agent-sandbox]] 与 [[actor-snapshot-scheduling]]。
- 2026-11-16：从 [[agent-infra-three-layers]] 拆出独立建页。四子层、三平面、两个问题、授权开销、原生机制守底线 5 条 Claim 原在三层页，原文搬来；新增"自建多承担运维"一条。AKS Agent Runtime 系列整个以本页为主题，系列各篇的细节分别归口上面列出的概念页，本页只放跨这些概念的判断。
- `agent-runtime-three-planes` 维持不单独建页（三平面作本页 Claim）。
- 同名不同物：[[copilot-managed-runtime]] 是 M365 的企业 SPA 托管平台，[[skill-runtime]] 是 skill 脚本的执行环境，都不是本页意义上的 agent runtime。
- 2026-12-21：[[agent-runtime-c08]] 按冲突 #9 改标题主语："两种形态都没有"改为"Portal 与 LiteLLM 两个控制台都没有"

## 关联概念

- [[a2a-protocol]] — `uses` agent 调 agent 的协议面，在 runtime 里落成子会话（候选）
- [[entra-agent-id]] — `uses` agent 身份：runtime 里 agent 以谁的身份行事
- [[agent-platform]] — `contrasts` runtime 在数据路径上执行，platform 管台账与合规
- [[agent-infra-three-layers]] — `part-of` 三层中的 Runtime 层
- [[foundry-agent-type-selection]] — `grounds` Prompt / Hosted 的分水岭正是 runtime 归属
- [[agent-memory-lifecycle]] — `uses` 常驻形态多出的长期记忆层
- [[llm-serving]] — `contrasts` runtime 里的模型网关在前，推理服务在网关后面
- [[skill-runtime]] — `contrasts` 同名不同物：skill 脚本的执行环境
- [[reconciliation-loop]] — `uses` 回收与对账靠调和循环兜底

## 来源日记

- [[Agent基础设施系列01：三层划分与自建路线]] — 四子层、两个问题、Hosted Agent 与自建对照
- [[Agent基础设施系列02：Kubernetes上的Agent沙箱]] / [[Agent基础设施系列03：kagent与Agent-Substrate]] — 沙箱编排与调度子层
- [[AKS-Agent-Runtime系列00：导读]] — 系列全景与术语
- [[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]] — 三个平面
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] / [[AKS-Agent-Runtime系列08：模型接入层]] — 授权开销与突发
- [[AKS-Agent-Runtime系列14：让PoC能交给别人部署]] — 平台登记现查、值分三类、交接前检查、Helm 锁
- [[AKS-Agent-Runtime系列10：为什么在AKS上自建]] — 每一层用什么、自建的代价
- [[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]] — 原生机制守底线
- [[AKS-Agent-Runtime系列12：常驻实例与会话调度]] — 常驻实例与会话调度两种形态
- [[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]] — 常驻实现的治理覆盖与缺口

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 agent-runtime `uses` reconciliation-loop｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c286e19b
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-runtime `part-of` agent-infra-three-layers｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c286e19b
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[agent-runtime]] `uses` [[entra-agent-id]]｜—｜批准关系 [[agent-runtime]] `uses` [[entra-agent-id]]：runtime 给 agent 配身份（2026-12-25 第三轮）｜校验 c286e19b
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜改回候选 agent-runtime `uses` a2a-protocol｜—｜改为候选 [[agent-runtime]] `uses` [[a2a-protocol]]：A2A 流量由网关承载，runtime 是否直接用 A2A 存疑（2026-12-25 第三轮）｜校验 0018cfca
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-runtime]] `contrasts` [[agent-framework]]｜—｜批准关系 [[agent-runtime]] `contrasts` [[agent-framework]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0018cfca
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜去掉关系 agent-runtime `contrasts` copilot-managed-runtime｜—｜退役关系 [[agent-runtime]] `contrasts` [[copilot-managed-runtime]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 60b7ee33
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-runtime]] `contrasts` [[llm-serving]]｜—｜批准关系 [[agent-runtime]] `contrasts` [[llm-serving]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 60b7ee33
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-runtime]] `contrasts` [[skill-runtime]]｜—｜批准关系 [[agent-runtime]] `contrasts` [[skill-runtime]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 60b7ee33
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-runtime]] `uses` [[agent-memory-lifecycle]]｜—｜批准关系 [[agent-runtime]] `uses` [[agent-memory-lifecycle]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 60b7ee33
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 agent-runtime `contrasts` agent-framework；去掉关系 agent-runtime `contrasts` agent-harness｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 b460ec26
