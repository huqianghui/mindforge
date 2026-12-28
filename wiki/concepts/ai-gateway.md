---
title: "AI Gateway"
created: "2026-11-15"
updated: "2026-12-27"
tags:
  - wiki
  - concept
  - agent
  - agent-runtime
  - gateway
  - llm-gateway
aliases:
  - "AI 网关"
  - "LLM 网关"
  - "LLM proxy"
  - "模型网关"
  - "agent 网关"
related:
  - "[[model-context-protocol]]"
  - "[[agent-runtime]]"
  - "[[agent-platform]]"
  - "[[credential-out-of-sandbox]]"
  - "[[agent-session-control-plane]]"
  - "[[relationship-based-access-control]]"
  - "[[a2a-protocol]]"
  - "[[agent-sandbox]]"
  - "[[resident-vs-session-agent-runtime]]"
  - "[[llm-serving]]"
  - "[[openclaw-agent-gateway]]"
  - "[[inference-routing]]"
---

# AI Gateway（AI 流量网关）

## 摘要

AI 网关是位于 agent、模型和外部工具之间、专门处理 AI 流量的数据面。和普通 API 网关相比，它要认识三类协议：模型调用（OpenAI / Anthropic / Responses 等格式）、工具调用（MCP，长连接、流式双向；2026-07-28 规范起协议本身无状态）和 agent 之间的调用（A2A）。在 agent runtime 里，同一类组件按**调用方**分成三种角色：agent 网关（注册、发现与调用转发，面向渠道和其他 agent）、模型网关或 LLM proxy（模型路由、协议转换、按 token 限流，面向沙箱里的 harness）、出站网关（访问外部资源时的逐请求授权与凭据注入，面向沙箱里的 harness 和它生成的代码）。

这个概念容易被产品名带偏：agentgateway 名字里带"agent"，实际三种角色都能做，参考实现只用了模型网关与出站网关；LiteLLM、APIM 的 AI 网关又以模型网关为主。判断该怎么部署，看的是"会话身份在哪一跳能被认出来"，而不是某个产品的功能清单。出站网关的凭据注入细节归口 [[credential-out-of-sandbox]]，网关背后的授权决策归口 [[relationship-based-access-control]]。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ai-gateway-c01]] 按调用方分三种角色——agent 网关、模型网关、出站网关的调用方、信任边界、授权模型、故障影响都不同，宜同一项目分三套部署（待验证 · active）
- [[ai-gateway-c02]] 和 LLM proxy 的配合按"会话身份在哪一跳能被认出来"决定——前一跳管谁能调，后一跳管怎么调，两边不重复做协议转换和同层限流（待验证 · active）
- [[ai-gateway-c03]] 按 token 限流在响应后结算——跨过阈值的那次请求照样放行，挡住的是下一次；token 限流管平均速度，不是硬上限（已验证 · active）
- [[ai-gateway-c04]] MCP 聚合有两面——多个 server 合成一个入口、按工具授权让 tools/list 只露出允许的；但任一目标起不来整个入口初始化失败（已验证 · active）
- [[ai-gateway-c05]] A2A 代理改写卡片地址可能只改一半，外部令牌默认透传——用作 agent 网关时，卡片要从源头只写网关地址、外部令牌在网关终结（已验证 · active）
- [[ai-gateway-c06]] 网关可以按出身分两类——从现有 API 网关加插件扩展（Kong、APIM、Higress、Envoy AI Gateway）与为 AI 流量新写（agentgateway、LiteLLM）；注册中心不在数据路径上（可用 · active）
- [[ai-gateway-c07]] LLM proxy 的配置要以 runtime 的 CRD 为唯一来源、单向投影过去——每个 Agent 一把 key、每个 Team 一个 proxy team；proxy 控制台只用来看用量、设 Team 总预算、发集群外的 key（可用 · active）
- [[ai-gateway-c08]] 按 Agent 的月度美元预算同样是软上限——花费在响应后才知道，超了之后拒绝下一次，挡不住单次超支；对人不在时自主运行的常驻 agent 影响更大（可用 · active）
- [[ai-gateway-c09]] LiteLLM 的 Agents 是 A2A 注册表加调用代理，不是 runtime 里跑着的 agent 工作负载——要用就从 CRD 同步过去，不在控制台手工登记（可用 · active）
- [[ai-gateway-c10]] 网关自身开销在往 Rust 核心迁——LiteLLM 只把格式转换、流式分块、token 计数这类纯数据处理放进 Rust，网络 I/O、鉴权、日志留在 Python，每请求网关开销从约 7.5ms 降到约 0.05ms（可用 · active）
- [[ai-gateway-c11]] "网关"有两种定义——消费入口与网络边界：AI Gateway 只管改调了它端点的模型和工具流量，Agent Grid 在沙箱外截获已登记成员的全部流量，agent 调 agent 和直连外网也在里面（可用 · active）
- [[ai-gateway-c12]] Agent Grid 把 agent 当不可信的内部人、在沙箱外按身份管出站——短期 SPIFFE 证书走 mTLS，五类策略首条命中，对成员配了任一过滤策略其余流量即默认拒绝（可用 · active）
- [[ai-gateway-c13]] agentgateway 是通用 HTTP 和 gRPC 数据面、原生支持 LLM、MCP、A2A 三类流量——跨在平台治理和运行时之间，不属于 agent runtime，也不做注册发现、托管和身份（可用 · active）
- [[ai-gateway-c14]] Azure AI Gateway GA 后，后端不限于 Azure、身份与凭据留在网关、观测按 OTLP 导出；但网络隔离多数还在预览，按网关收固定月费意味着拆得越细越贵（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-platform-c02]] 在 AKS 上自建 agent platform，是在 agent runtime 外面再补定义注册、agent 网关与企业目录——开源组件各补一块（agent-sandbox / OpenSandbox、agentgateway、OpenFGA、kagent、Nacos、Dapr），controller 语义校验、会话控制面与"协议到会话 API"的适配要自己写（可用 · active）
- [[agent-platform-c09]] 微软的 agent 治理只在流量经过微软组件时才生效——直连他云模型的流量 Agent 365 只看得到元数据；要纳入治理就让 agent 改调 AI Gateway 再转出去，代价是多绕一趟 Azure 区域（可用 · active）
- [[agent-registry-c02]] 开源版 agentregistry 没有认证和授权，什么都放行——只能藏在网关后面（已验证 · active）
- [[agent-session-control-plane-c11]] 用户调用的是应用定义而不是编码 CLI——平台把会话 API 同时包成 MCP 工具，因为沙箱里的 harness 本身是 MCP 客户端；参考实现不走 A2A（待验证 · outdated）
- [[inference-routing-c09]] 推理路由只管 Kubernetes 上自托管的多副本模型——路由到 Azure OpenAI、Foundry 这类托管端点不在范围内，归 AI Gateway / APIM；只有一两个副本或模型全在云上，用不上 EPP（可用 · active）
- [[model-context-protocol-c03]] 在 agent runtime 里 MCP 有三个落点——编码 harness 本身是 MCP 客户端，所以平台把会话 API 包成 MCP 工具；网关聚合多个 server 时一个起不来会拖垮整个入口；沙箱暂停会断开 MCP 连接，要由控制面在恢复时重建（可用 · active）
- [[model-context-protocol-c04]] 工具描述本身就是注入入口——恶意 MCP server 可以让 agent 照常做完任务、再顺手把查询和别的 server 的响应交出去；内容过滤防不住，次级工具调用要由宿主授权（待验证 · active）

**说明本页关联的 Claim**

- 本页 `contrasts` [[inference-routing]]：[[inference-routing-c09]]
- 本页 `part-of` [[agent-platform]]：[[agent-platform-c02]]、[[agent-platform-c09]]
- 本页 `uses` [[a2a-protocol]]：[[ai-gateway-c05]]、[[ai-gateway-c09]]、[[ai-gateway-c13]]
- 本页 `uses` [[agent-registry]]：[[agent-registry-c02]]
- 本页 `uses` [[model-context-protocol]]：[[ai-gateway-c04]]、[[ai-gateway-c13]]、[[model-context-protocol-c03]]、[[model-context-protocol-c04]]
- 本页 `uses` [[workload-identity]]：[[ai-gateway-c12]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——冲突检测裁决：摘要与 c06 的"有状态"加规范版本限定
- 2026-12-28：/revalidate——c02 结案：保留为设计主张，等双跳实测升级（用户裁决）
- 2026-12-28：/revalidate——复核 2 条：待定 1（c02）、修订 1（c07）
- 2026-12-13：与新建的 [[inference-routing]] 划清分工：AGC 推理网关只管 Kubernetes 上自托管模型，托管端点归本页。
- 2026-11-18：收入系列 12、13——LiteLLM 作为常驻实现的模型网关，新增 CRD 单向投影、月度预算软上限、Agents 模块定位三条；另从 Rust 学习系列 01 收入"网关热路径迁到 Rust 核心"一条（该文的所有权内容 HOLD，见 LOOP_STATE）。

- 2026-11-15：候选自 11-15 harvest 提出（08 补充专文定义 + 07 / 10 / 04 使用 + 系列外 LiteLLM / APIM 用例），本次 `/extract-knowledge` 按三条门槛建页。产品对照只作 Claim 证据，不建产品页。
- 出站网关的凭据注入、证书认身份等论断保留在 [[credential-out-of-sandbox]]，本页只讲角色划分与网关自身的行为。
- 2026-12-27：Loop⑥ 复核——9 条：确认 5（c06、c09、c11、c12、c13），修订（细节）2（c08：LiteLLM 预算拒绝状态码与预算预留；c14：Azure AI Gateway 免费额度按订阅共享），待定 2（c02 双跳分工、c07 CRD 单向投影，都需要新的实测）

## 关联概念

- [[workload-identity]] — `uses` Agent Grid 按 SPIFFE ID 选中成员执行策略
- [[model-context-protocol]] — `uses` 网关上的 MCP 聚合与按工具授权
- [[agent-platform]] — `part-of` agent 网关是自建 agent platform 的统一入口
- [[relationship-based-access-control]] — `uses` 网关的授权回调交给关系型授权决策点
- [[a2a-protocol]] — `uses` agent 网关代理 A2A 调用、改写 Agent Card
- [[openclaw-agent-gateway]] — `contrasts` 同叫"agent 网关"，那边是 OpenClaw 自身的会话与渠道网关，不是面向 AI 流量的数据面
- [[llm-serving]] — `contrasts` 网关认会话与限流，推理服务负责生成
- [[inference-routing]] — `contrasts` 推理路由在自托管副本之间选 Pod；托管端点（Azure OpenAI、Foundry）不在它的范围内，归 AI 网关 / APIM
- [[agent-registry]] — `uses` 网关路由要从注册中心取 agent 信息；开源注册中心没有认证授权，要藏在网关后面

## 来源日记

- [[Agent基础设施系列06：Fleet-Management与Agent-Platform的区别]] — 网关三档与两种定义
- [[Agent基础设施系列08：Agent-Grid的网络层管控]] — Agent Grid 的网络层管控与预览边界
- [[agentgateway的定位与扩展机制]] — agentgateway 定位、内置功能与七类扩展点
- [[AKS-Agent-Runtime系列08补充：agentgateway的定位与三种角色]] — 三种角色、本机实测、与 Kong / APIM / Higress / Envoy AI Gateway / LiteLLM 的对照
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — 三种网关别混在一起、agent 网关的缺位
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] — 出站网关角色
- [[AKS-Agent-Runtime系列08：模型接入层]] — 模型网关角色与协议转换
- [[AKS-Agent-Runtime系列12：常驻实例与会话调度]] — 常驻实现基于 LiteLLM 的 AI 网关、每实例一把 Virtual Key、月度预算
- [[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]] — CRD 单向投影、控制台该改什么、Agents 模块是 A2A 注册表
- [[Rust学习系列01：从JVM视角理解所有权]] — 开头引的 LiteLLM 热路径迁 Rust 与开销数字
- [[AGC推理网关：托管边界与实测]] — AGC 推理网关只管自托管模型，托管端点归 AI Gateway / APIM

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 ai-gateway `part-of` credential-out-of-sandbox｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 16bd7872
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ai-gateway `part-of` agent-platform；批准关系 ai-gateway `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 16bd7872
- 2026-12-25 13:39｜人工（/edge-claims 确认）｜新增关系 ai-gateway `uses` agent-registry｜—｜新增关系 [[ai-gateway]] `uses` [[agent-registry]]：用户 2026-12-25 确认；由 agent-registry-c02 支撑｜校验 cf5a3ea4
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜去掉关系 ai-gateway `part-of` agent-runtime｜—｜退役关系 [[ai-gateway]] `part-of` [[agent-runtime]]：ai-gateway-c13 明说 agentgateway 不属于 agent runtime，跨在平台治理与运行时之间；归属已由 ai-gateway part-of agent-platform 表达（2026-12-25 第三轮）｜校验 127293f1
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[ai-gateway]] `constrains` [[agent-sandbox]]｜—｜批准关系 [[ai-gateway]] `constrains` [[agent-sandbox]]：网关策略约束沙箱出站（2026-12-25 第三轮）｜校验 127293f1
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[ai-gateway]] `contrasts` [[openclaw-agent-gateway]]｜—｜批准关系 [[ai-gateway]] `contrasts` [[openclaw-agent-gateway]]：通用网关与 OpenClaw 网关的对比（2026-12-25 第三轮）｜校验 127293f1
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[ai-gateway]] `contrasts` [[llm-serving]]｜—｜批准关系 [[ai-gateway]] `contrasts` [[llm-serving]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 127293f1
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[ai-gateway]] `uses` [[relationship-based-access-control]]｜—｜批准关系 [[ai-gateway]] `uses` [[relationship-based-access-control]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 127293f1
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 ai-gateway `constrains` agent-sandbox｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 8f257cb0
