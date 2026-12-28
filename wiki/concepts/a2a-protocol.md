---
title: "A2A Protocol"
created: "2026-10-24"
updated: "2026-12-27"
tags:
  - wiki
  - concept
  - agent
  - protocol
  - microservices
aliases:
  - "A2A 协议"
  - "A2A"
  - "Agent2Agent"
  - "Agent 互操作层"
related:
  - "[[agent-protocol-stack]]"
  - "[[agent-platform]]"
  - "[[agent-runtime]]"
  - "[[ag-ui-protocol]]"
  - "[[a2ui-protocol]]"
  - "[[mcp-vs-cli]]"
  - "[[entra-agent-id]]"
  - "[[foundry-agent-type-selection]]"
  - "[[orchestrator-pattern-multi-agent]]"
  - "[[agent-framework]]"
---

# A2A Protocol（A2A 协议）

## 摘要

A2A（Agent2Agent）是 **Agent ↔ Agent** 方向的开放协议：一个独立的 Agent（内部框架、模型、工具都不暴露，opaque）通过 Agent Card 声明能力，调用方用 Message 提交工作、以 Task 跟踪生命周期、以 Artifact 拿回产物。Google 于 2025 年 4 月发布，同年 6 月捐赠给 Linux Foundation，现归属 Agentic AI Foundation（与 MCP 同一基金会）。在 Agent 协议栈里，MCP 向下连工具与数据、AG-UI 向上连前端、A2A 横向连其他 Agent；A2A 与 MCP 可以嵌套（被委派的 Agent 内部再用 MCP 调工具）。

A2A 和微服务治理要解决的问题高度同构（发现、契约、调用、认证、追踪），所以企业里它**不是一套平行的新基础设施**，而是叠在注册中心、网关、IAM、OpenTelemetry 之上的 **Agent 互操作层**。它真正新增的是 Agent 语义的标准化——能力描述、带中断态的任务生命周期、多模态内容——而不是传输能力。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[a2a-protocol-c01]] A2A 补的是语义层，协议层与治理层复用微服务——它是互操作层而非新基础设施（待验证 · active）
- [[a2a-protocol-c02]] Agent Card 描述"能做什么"而非"有哪些 endpoint"——Skill 不是函数签名，Well-Known URI 不是发现算法（可用 · active）
- [[a2a-protocol-c03]] Task 的意义是生命周期与发起它的 HTTP 请求解耦——三个 ID 不能混，`GetTask` 是权威状态来源（可用 · active）
- [[a2a-protocol-c04]] A2A Task 不是工作流引擎，Agent Registry 不是服务实例发现——两组最容易混的边界（可用 · active）
- [[a2a-protocol-c05]] 协议层已成型、中间件层还在拼装——官方无统一 Registry API，企业应自定义一层薄 Registry 抽象防锁定（可用 · active）
- [[a2a-protocol-c06]] 读旧资料必看 0.3→1.0 的破坏性改名——0.3 客户端解析不了 1.0 的 Agent Card（可用 · active）
- [[a2a-protocol-c07]] 跨 Agent 调用至少三种身份——不得把用户 Token 原样转给下一个 Agent，发现能力与授权能力必须分开（可用 · active）
- [[a2a-protocol-c08]] 值不值得上 A2A 看能否降低跨 Agent 集成与治理成本——同团队、共享状态、延迟敏感的步骤留在框架内编排（待验证 · active）
- [[a2a-protocol-c09]] 能被发现不等于能被调用——Agent Card 只写"怎么认证"，能不能调要过被调用方 owner 的审批；撤销后卡片照样可见、调用被拒，不合格的 agent 根本不发卡片（已验证 · active）
- [[a2a-protocol-c10]] A2A 1.x 卡片入口从单个 url 改成 supportedInterfaces 列表——每项写地址、协议绑定与协议版本；官方 Python SDK 的 AgentCard 是 protobuf 定义，可用严格模式防字段名拼错被悄悄忽略（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[ag-ui-protocol-c01]] 三大协议分工——MCP 向下连工具、A2A 横向连 Agent、AG-UI 向上连 UI（可用 · active）
- [[ag-ui-protocol-c05]] 第四块拼图是 A2UI——A2UI 描述"画什么"，AG-UI 处理"怎么交互"并承载 A2UI 载荷；动态 UI 场景 AG-UI + A2UI 先行，跨系统调独立 Agent 再引入 A2A（可用 · active）
- [[agent-framework-c06]] framework 正在变成协议后面可互换的 backend——前端经 AG-UI、调用方经 Responses / Invocations / A2A、训练侧经 rollout 接口，都不关心 agent 用哪个框架写（可用 · active）
- [[agent-platform-c04]] 发现分三层、授权另走一条路——集群内查 CRD（RBAC 管可见性）、跨框架用 A2A Agent Card、企业级同步到 agent 目录；卡片只放对外信息、只发布 Ready 的版本（可用 · active）
- [[agent-protocol-stack-c01]] 四个协议按连接方向分工——MCP 向下连工具与数据、A2A 横向连 agent、AG-UI 向上传事件流、A2UI 让 agent 描述界面；可以嵌套，被委派的 agent 内部再用 MCP 调工具（待验证 · active）
- [[agent-protocol-stack-c02]] 协议面之下要适配到 runtime 的会话模型——A2A 的 task 与 message、MCP 的工具调用、AG-UI 的事件流最后都要落到同一套会话 API 上，这层适配开源项目替不了（可用 · active）
- [[agent-protocol-stack-c03]] 四个协议都只管连接与格式、不管授权——A2A 卡片只写怎么认证、A2UI 回传的数据不可信、MCP 工具要在网关上按工具授权；"能连上""能看到""能渲染"都不等于"能做"（待验证 · active）
- [[agent-session-control-plane-c11]] 用户调用的是应用定义而不是编码 CLI——平台把会话 API 同时包成 MCP 工具，因为沙箱里的 harness 本身是 MCP 客户端；参考实现不走 A2A（待验证 · outdated）
- [[ai-gateway-c05]] A2A 代理改写卡片地址可能只改一半，外部令牌默认透传——用作 agent 网关时，卡片要从源头只写网关地址、外部令牌在网关终结（已验证 · active）
- [[ai-gateway-c09]] LiteLLM 的 Agents 是 A2A 注册表加调用代理，不是 runtime 里跑着的 agent 工作负载——要用就从 CRD 同步过去，不在控制台手工登记（可用 · active）
- [[ai-gateway-c13]] agentgateway 是通用 HTTP 和 gRPC 数据面、原生支持 LLM、MCP、A2A 三类流量——跨在平台治理和运行时之间，不属于 agent runtime，也不做注册发现、托管和身份（可用 · active）
- [[foundry-agent-type-selection-c07]] Workflow Agent 定于 2026-12-01 退役、已移出官方类型，官方类型收窄为 Prompt/Hosted 二元，编排责任下沉到 Hosted 内 harness + A2A + Skills（可用 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[ag-ui-protocol]]：[[ag-ui-protocol-c01]]
- 本页 `contrasts` [[agent-framework]]：[[agent-framework-c06]]
- 本页 `contrasts` [[model-context-protocol]]：[[agent-protocol-stack-c01]]
- 本页 `part-of` [[agent-protocol-stack]]：[[agent-protocol-stack-c01]]、[[agent-protocol-stack-c02]]
- [[a2ui-protocol]] `contrasts` 本页：[[agent-protocol-stack-c01]]
- [[ag-ui-protocol]] `contrasts` 本页：[[ag-ui-protocol-c01]]
- [[agent-platform]] `uses` 本页：[[agent-platform-c04]]
- [[agent-registry]] `uses` 本页：[[agent-platform-c04]]
- [[ai-gateway]] `uses` 本页：[[ai-gateway-c05]]、[[ai-gateway-c09]]、[[ai-gateway-c13]]
- [[foundry-agent-type-selection]] `uses` 本页：[[foundry-agent-type-selection-c07]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：确认 1（c04）
- 2026-10-24：建页。来源为企业级 A2A 方案专文（按 1.0 官方规范拆解），A2UI 协议解析与 AG-UI 协议解析两文均引用其定位，[[ag-ui-protocol]] 与 [[foundry-agent-type-selection]] 早已提及 A2A 但 wiki 无归口页。未经自建项目验证，置信度 0.7~0.8（规范性条目 0.8，企业落地建议 0.7）。
- 2026-11-14：AKS Agent Runtime 系列 07 首次在自建 PoC 上生成并校验 1.x 卡片，注入两条（发现≠调用、supportedInterfaces）。
- 2026-12-27：Loop⑥ 复核——6 条：确认 4（c02、c03、c06、c07，依据 A2A 1.0.0 规范、v1.0 变更说明与企业部署文档），修订（细节）1（c05：Nacos 3.3 起升级为 Agent 资源管理与 RAD，可按名称、业务标签、协议筛选，仍不按 skills 语义检索），待定 1（c04：规范对持久化执行没有表述）

## 关联概念

- [[agent-protocol-stack]] — `part-of` agent 协议栈的一层
- [[ag-ui-protocol]] — `contrasts` 同属 Agent 协议栈，A2A 横向连 Agent，AG-UI 向上连前端
- [[entra-agent-id]] — `uses` 跨 Agent 调用的工作负载身份与委派链需要独立的 Agent 身份体系承载
- [[agent-framework]] — `contrasts` 同团队、共享状态、延迟敏感的步骤留在 framework 内编排，跨团队才上 A2A
- [[model-context-protocol]] — `contrasts` 四协议按方向分工：A2A 横向连 agent，MCP 向下连工具与数据

## 来源日记

- [[2026-10-20-周二]] — 熟悉 A2A 与微服务架构的区别和联系，成文企业级 A2A 方案
- [[企业级A2A方案：从微服务治理到Agent互操作层]] — 1.0 报文解剖、与微服务治理对照、Nacos Registry 现状、企业落地方案（2026-10-20）
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — 从 Agent CRD 生成 1.x 卡片、发现三层、发现与调用授权分离（2026-11-13）

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 a2a-protocol `part-of` agent-protocol-stack｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 f06a50aa
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜去掉关系 a2a-protocol `contrasts` mcp-vs-cli｜—｜退役关系 [[a2a-protocol]] `contrasts` [[mcp-vs-cli]]：对比对象应是 model-context-protocol 节点而非 MCP vs CLI 决策（2026-12-25 用户确认）｜校验 b4e5a60e
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜改回候选 a2a-protocol `constrains` orchestrator-pattern-multi-agent｜—｜改为候选 [[a2a-protocol]] `constrains` [[orchestrator-pattern-multi-agent]]：方向与类型存疑，无 Claim（2026-12-25 用户确认）｜校验 9c44e19a
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜新增关系 a2a-protocol `contrasts` model-context-protocol｜—｜新增关系 [[a2a-protocol]] `contrasts` [[model-context-protocol]]：退役 mcp-vs-cli 对比边后补上与 MCP 本体节点的对比；由 agent-protocol-stack-c01 支撑｜校验 127af0a8
- 2026-12-25 14:17｜人工（/edge-claims 确认）｜批准关系 [[a2a-protocol]] `uses` [[entra-agent-id]]｜—｜批准关系 [[a2a-protocol]] `uses` [[entra-agent-id]]：A2A 卡片只写怎么认证，身份靠 Entra Agent ID 这类外部身份（2026-12-25 用户确认）｜校验 127af0a8
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜去掉候选 a2a-protocol `constrains` orchestrator-pattern-multi-agent｜—｜退役 [[a2a-protocol]] `constrains` [[orchestrator-pattern-multi-agent]]：用户判断层面不同：编排在框架内，A2A 是 agent 之间的通信协议（2026-12-28 /evolve-wiki 逐条确认）｜校验 ab811ef5
