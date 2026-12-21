---
title: "Foundry Agent 选型：Prompt / Prompt + Copilot harness / Hosted"
created: "2026-07-21"
updated: "2026-11-24"
tags:
  - wiki
  - decision
  - agent
  - azure
decision_status: "active"
related_concepts:
  - "[[agent-session-control-plane]]"
  - "[[a2a-protocol]]"
related_methods: []
related:
  - "[[agent-runtime]]"
  - "[[agent-platform]]"
  - "[[copilot-studio]]"
  - "[[copilot-studio-harness-selection]]"
aliases:
  - "Hosted Agent"
  - "Prompt Agent"
---

# Foundry Agent 选型：Prompt / Prompt + Copilot harness / Hosted

## 背景

Azure AI Foundry 曾提供三种 Agent 形态：Prompt Agent（GA，Foundry 托管运行）、Hosted Agent（写作时 preview，2026-07/08 已 GA，自带代码跑在托管容器）、Workflow Agent（public preview，YAML 声明式编排）。**2026-08-16 更新**：Workflow Agent 已移出官方 agent 类型、定于 2026-12-01 退役（官方类型收窄为 Prompt / Hosted 二元），选型框架主线相应改为二元；详见下方选项 C 标注与新增 Claim。**2026-11-07 更新**：Microsoft Copilot harness 进入 Foundry（公开预览）后，Prompt Agent 可选用 Copilot harness，选型从二元变为三档——Prompt Agent、Prompt Agent + Copilot harness、Hosted Agent。构建企业 Agent 时需要在这三档之间选型，决策影响运行时控制力、治理能力（内容安全）、运维成本与语音等周边能力的组合方式。

## 选项分析

### 选项 A: Prompt Agent（GA）

- **优势**：零运维，Foundry 负责 Runtime；治理最全——Prompt Shield / Content Filter 等内容层防护默认带上；与 Voice Live 挂载（`agent_id` 绑定）是官方支持路径
- **劣势**：逻辑受限于 instructions + tools 声明式表达，无法运行自定义代码循环
- **适用条件**：约 80% 的常规场景（知识问答、工具调用、RAG 类）

### 选项 B: Hosted Agent（GA）

- **优势**：完全控制 Agent Runtime（自带框架如 LangGraph/AutoGen，容器内任意代码）；支持三种协议入口（`/responses`、`/invocations`、`/invocations_ws`）
- **劣势**：内容层防护不默认带——要显式配置 `rai_config` 平台 guardrail（不配就没有；配了不写名用 DefaultV2；policy ID 写错会 fail open，2026-11-24 修订）；另有仅 Hosted 适用的出站 egress 控制；有明确上限——WebSocket 帧 1 MB、单连接约 30 分钟（发 1001 后用同一 agent_session_id 重连）、沙箱最高 2 vCPU / 4 GiB；session 闲置超时默认 15 分钟、可配置（Hosted agents 概念页写 2~60 分钟，语音 agent 页写 2~240 分钟，两处官方文档不一致）；已有官方语音 agent 与 Telephony integration（2026-11-07 复核，见语音 agent 文档）；"无 WebRTC"待核
- **适用条件**：需要自定义推理循环 / 已有框架代码要迁移 / 多模型编排等 7 条 Hosted 信号

### 选项 C: Workflow Agent（public preview）

> ⚠️ **superseded（2026-08-16）**：Workflow Agent 已移出官方类型、**定于 2026-12-01 退役**，官方 Agent 类型收窄为 Prompt / Hosted 二类（2026-11-07 起 Prompt 另有 Copilot harness 一档）；本选项及其"多 Agent 固定流程"适用条件不再成立，仅保留为历史记录。编排责任下沉到 Hosted Agent 内的 harness/Agent Framework workflow orchestrations + A2A 协议 + Skills（见下方新增 Claim 与来源）。

- **优势**：YAML 声明式多 Agent 编排，流程可审计
- **劣势**：表达力受编排 DSL 限制，复杂逻辑仍需下沉到子 Agent
- **适用条件**：多 Agent 固定流程编排场景（⛔ 已随 Workflow Agent 退役失效）

## 决策结论

- **选择**（2026-08-16 修订为二元，2026-11-07 修订为三档）：以"是否需要自己控制 Agent Runtime / harness"为唯一主线做选型——instructions 与支持的工具就够 → Prompt Agent；要 skills、托管执行、文件、子 agent 但不想自己持有 harness → Prompt Agent + Microsoft Copilot harness；要改框架、agent loop、中间件或运行时行为（含原 Workflow Agent 承接的多 Agent 固定流程场景）→ Hosted Agent，多 Agent 编排靠 Hosted 内 harness/Agent Framework workflow orchestrations + A2A 协议 + Skills 承接
- **理由**：两者差异的本质不是能力多少，而是 Runtime 归属；80/20 规则下大多数场景 Prompt Agent 足够且治理最全
- **放弃理由**：不以"功能清单对比"选型——身份层两者同源（Entra Agent ID blueprint + per-agent Service Principal），真正分水岭在内容层（Prompt Agent 默认带 Prompt Shield / Content Filter，Hosted 要显式配置 `rai_config` 才有，2026-11-24 修订），逐功能对比会掩盖这条主线
- **Foundry 之外再加一档：AKS 自建**（2026-11-14 补，来自 AKS Agent Runtime 系列 10）：先按"loop 归谁"分类——A 声明式（平台自带 loop）→ Prompt Agent，在 AKS 上自建这一类等于重写一个平台；C 自写 loop → 看 2 vCPU / 4 GiB 够不够、再看下面三件事有没有必须的，都不必须就用 Hosted Agent；B 基于现成编码 CLI（Claude Code / Codex / Copilot CLI）→ 能接受自己包一层 Responses / Invocations 协议且规格够就回到 C 的判断，否则在 AKS 上自建。自建的理由只有三类：直接跑现成编码 CLI、沙箱大于 2 vCPU / 4 GiB（GB 级工具链镜像、大仓库构建、GPU）、出站按"某 agent 对某资源的某动作"逐请求批准；半个理由是统一多模型多协议网关与按自己规则改控制面。前提只有一条：团队愿意长期维护一个 agent 控制面
- **前提假设**：Hosted 已于 2026-07/08 GA（[Hosting Agent Framework applications](https://learn.microsoft.com/en-us/agent-framework/hosting)），GA 前记录的硬约束（帧上限、连接时长、vCPU）需按 GA 文档复核；Copilot harness in Foundry 仍是公开预览。~~Workflow 相关前提~~已随退役失效，不再需要复核

## 影响范围

- **受影响的概念**：[[voice-live-agent]]——Voice Live 与两类 Agent 的组合方向相反
- **受影响的方法**：（暂无）

## 验证状态

- **验证方式**：官方文档核对 + 实际项目选型验证
- **当前状态**：文档验证（基于官方文档与产品页逐条核对），自身项目实践待补充
- **验证证据**：[[Foundry-Agent三种形态对比与选型]]

## Claims

### Claim: 选型主线唯一——是否需要自己控制 Agent Runtime
- **ID**：foundry-agent-type-selection-c01
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **复核**：2026-11-07 修订——依据：[Introducing the Microsoft Copilot harness in Foundry Agent Service](https://devblogs.microsoft.com/foundry/microsoft-copilot-harness-in-foundry)

> Prompt Agent 由 Foundry 跑，Hosted Agent 由你在容器里跑，Workflow Agent 是 YAML 编排壳。所有选型问题都可归结为 Runtime 归属：不需要控制 Runtime → Prompt（80% 场景）；命中 7 条 Hosted 信号（自定义推理循环、已有框架代码、多模型编排等）→ Hosted；多 Agent 固定流程 → Workflow。

> **2026-11-07 修订**：Workflow 一档已移出官方类型；Copilot harness 进入 Foundry 后，主线“要不要自己控制 runtime / harness”不变，但分成三档——Prompt Agent（instructions 与支持的工具就够）、Prompt Agent + Microsoft Copilot harness（要 skills、托管执行、文件、子 agent，但不想自己持有 harness）、Hosted Agent（要改框架、agent loop、中间件或运行时行为）。

### Claim: 治理分层——身份层同源，分水岭在内容层：Prompt Agent 默认带内容防护，Hosted 要显式配置
- **ID**：foundry-agent-type-selection-c02
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-24
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 修订——依据：[Hosted agent guardrails](https://learn.microsoft.com/fil-ph/azure/foundry/agents/concepts/hosted-agent-guardrails)、[Add guardrails to hosted agents](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/add-hosted-agent-guardrails)（11-22 loop-revalidate 取证，用户裁决写回）

> 治理四层（身份、内容、审计、成本）中，身份层两类 agent 同源：都走 Entra Agent ID（blueprint + per-agent Service Principal），Hosted 的身份层不弱反强（容器内代码也用同一身份体系）。分水岭在内容层，但不再是"有没有"，而是"默认带还是要显式配"：Prompt Agent 默认带 Prompt Shield / Content Filter；Hosted 可以选配平台 guardrail（`rai_config`），不配就没有，配了不写 policy 名时用 DefaultV2，policy ID 写错会 fail open（等于没防护且不报错）。另有一项仅 Hosted 适用的出站 egress 控制。原记录"Hosted 内容安全完全自理"已不成立。"Hosted 治理弱"的笼统说法是错的，必须分层说。

### Claim: Voice Live 与两类 Agent 的组合方向相反
- **ID**：foundry-agent-type-selection-c03
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **复核**：2026-11-07 修订——依据：[Quickstart: Voice Live with Foundry Agent Service](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-agents-quickstart)

> Prompt Agent 组合语音：Voice Live 在外持有语音层，通过 `agent_id` 把 Agent 挂进来（语音在外，Agent 在内）。Hosted Agent 组合语音：走 `/invocations_ws` 协议，语音处理进容器（语音在内）。用 Voice Live `agent_id` 直连 Hosted Agent 属未定义行为，官方未支持。

> **2026-11-07 修订**：Prompt Agent 经 `agent_id` + 项目参数接 Voice Live 的路径仍在，可指定 agent 版本、可跨 Foundry 资源连接；官方现在建议新语音场景优先用 Foundry voice agents（preview，Prompt Agent 打开语音模式，自带电话与语音链路 tracing）。Hosted 一侧仍走 `invocations_ws`，`agent_id` 直连 Hosted 仍无文档。

### Claim: Hosted Agent 有一组不可忽视的硬约束
- **ID**：foundry-agent-type-selection-c04
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-19
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 修订——依据：依据：Microsoft Learn Build a voice agent with hosted agents，Limits 表 https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent （extract 原文）

> **现行结论（2026-11-07 修订）**：WebSocket 帧上限 1 MB（超限关闭码 1009）、单连接约 30 分钟（平台滚动回收时发关闭码 1001，用同一 agent_session_id 重连，平台不重放丢失的帧）、沙箱最高 2 vCPU / 4 GiB（语音建议至少 1 vCPU / 2 GiB）。session 闲置超时默认 15 分钟、可配置，但两篇官方文档口径不一致：Hosted agents 概念页写 2~60 分钟，语音 agent 页写 2~240 分钟（最长 4 小时），以实测为准。Hosted 现在有官方的语音 agent 与 Telephony integration 章节，原来的“无 PSTN、电话场景直接撞墙”已过时，改为“有明确上限，按重连协议设计”；“无 WebRTC”本轮未找到原文，待核
>
> 以下为原记录：
> WebSocket 帧上限 1MB、单连接上限 30min、idle 15min 断连、容器 2vCPU、无 WebRTC、无 PSTN。语音重、长会话、电话场景在 Hosted 上会直接撞墙，选型时必须先过这张硬约束表。

### Claim: Skill 支持是 Runtime 归属主线的新证据——Prompt Agent 文档级矛盾，根因是 harness 控制权
- **ID**：foundry-agent-type-selection-c05
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **置信度**：0.75
- **状态**：active
- **复核**：2026-11-07 修订——依据：[What is Toolbox in Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)、[Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)

> agents overview 给 Prompt Agent 标 "Skill support: Yes"，但三条绑定路径（toolbox 挂 skill 的 MCP Resources 消费 / 直接注入 / Responses API shell tool）截至 2026-07-31 复核没有一条文档化可走通——skills 功能矩阵压根没有 prompt agent 列。根因不是执行环境（Agents 侧 skill 是纯文本，加载只需"读文本拼进 system prompt"），而是 **harness 实现权**：skill 加载（SEP-2640 + progressive disclosure）需要 harness 实现 client 逻辑，Prompt Agent 的托管 harness 是平台封闭代码，它没实现你就没有注入点；Hosted Agent 自己写或用 Agent Framework `AgentSkillsProvider`。这把本决策"Runtime 归属唯一主线"延伸到了 skill 能力域。

> **2026-11-07 修订**：文档级矛盾已消除——skill 经 toolbox 以 MCP Resources 加载已有文档，直接集成标注为“用 Microsoft Copilot harness 的 Prompt Agent 支持”。这反而把“harness 实现权决定 skill 能力”坐实了：同为 Prompt Agent，换上 Copilot harness 才有 skill。

### Claim: 成本模型——调用侧计费两类相同，container compute 买的是"改 harness 的权力"
- **ID**：foundry-agent-type-selection-c06
- **来源**：[[Foundry-Toolbox与Skills解析]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active
- **复核**：2026-11-07 确认——依据：[What is Microsoft Foundry Agent Service?](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)（成本模型：Prompt 为按调用推理 + 工具，Hosted 另加 container compute）

> 两类 agent 最终都打到同一个 Responses API：inference + tool usage 单价完全相同。差异在消耗量的控制权——Prompt Agent 每次注入什么由平台 harness 决定，无法优化 token 消耗；Hosted Agent 可做上下文裁剪、prompt 缓存、模型路由、按需加载 skill。Hosted 多付的 container compute 买的是 harness 控制权：skill 加载、token 优化、新协议即时跟进。选型判断标准应是"是否需要 harness 控制权"，而不只是"要不要多付钱"——scale-to-zero 让低流量场景该成本接近零。

### Claim: Workflow Agent 定于 2026-12-01 退役、已移出官方类型，官方类型收窄为 Prompt/Hosted 二元，编排责任下沉到 Hosted 内 harness + A2A + Skills
- **ID**：foundry-agent-type-selection-c07
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-07-31
- **最近更新**：2026-11-07
- **置信度**：0.85
- **状态**：active

> 官方明确 "Microsoft Foundry is retiring workflows on **December 1, 2026**"，禁止新的生产依赖，存量 workflow 有官方迁移指南。Workflow Agent 不再是官方 agent 类型，Foundry Agent 类型收窄为 Prompt / Hosted 二元；姊妹篇《Foundry Toolbox与Skills深度解析》同日（2026-07-31）确认这一变化。"编排层"这个维度本身没有消失，只是载体从托管产品换成了代码级机制：确定性多 Agent 协作收敛为三层组合——Microsoft Agent Framework 的 workflow orchestrations（代码级编排，可打包为 Hosted Agent 部署）+ A2A 协议（preview，agent 间委派的平台级标准通道）+ Skills（能力承接）。对本决策选项 C 的影响：其"多 Agent 固定流程编排"适用条件与"流程即 YAML 天然可审计"优势均失效，标 `superseded`；选型框架主线从三选一收窄为二元（Prompt vs Hosted），原 Workflow 场景并入 Hosted 判断。

### Claim: Hosted Agent 运行时经济学——Session/Conversation 双 ID 生命周期脱节、per-session 计费无摊薄、冷启动无 benchmark
- **ID**：foundry-agent-type-selection-c08
- **来源**：[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-08-20
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **复核**：2026-11-07 修订——依据：[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)

> 2026-08-20 文档修订补充的三组硬约束：① **双 ID 状态模型**——session（随计算走：闲置超时后回收算力（默认 15 分钟，可配置；两篇官方文档的上限不一致）、30 天不活跃连同 $HOME//files 永久删除）与 conversation（Foundry 存储长期保留）生命周期脱节，产生"对话记录还在、当年引用的文件已消失"状态：conversation 作为记录完备（agent 产出的摘要已文本固化），作为可复现工作环境不完备（无法让 agent 重开旧文件）——原始文件的源头责任在客户端；② **per-session serverless 计费**——计费时钟跟 session 走而非请求走，每轮对话后沙箱保温到闲置超时为止也计费（默认配置下单条消息实际计费 ≈ 处理时间 + 15 分钟尾巴，调小超时可缩短尾巴），且成本随并发 session 线性放大（官方原话 "oversizing multiplies cost by your concurrency"）、无摊薄空间——全天高频稳定流量下未必比 ACA 常驻便宜；③ **冷启动无官方 benchmark**——仅定性承诺 "predictable cold starts"，无 warm pool、无 replica 数可配，无法用常驻换冷启动，延迟敏感场景是选型硬信号（唯一硬数字是 agent 版本创建时 provisioning 2–5 分钟，属部署时一次性开销）。

> **2026-11-07 修订**：idle 超时默认 15 分钟、可配置（Hosted agents 概念页写 2~60 分钟，语音 agent 页写 2~240 分钟，两处官方文档不一致）（不再是固定 15 分钟），计费尾巴随之可调；30 天不活跃永久删除、无 replica 数与 warm pool 可配仍然成立。每 session 磁盘上限约 20 GiB（1 vCPU 及以上，约 20% 留给系统）。

### Claim: 反向判据：何时不该挂 Agent——"应用开轮 + 现成文本逐字读"下 Agent 价值为零且 Agent 模式是负资产
- **ID**：foundry-agent-type-selection-c09
- **来源**：[[Voice-Live系列06：轮次控制的五道关卡]]
- **首次出现**：2026-09-24
- **最近更新**：2026-09-25
- **置信度**：0.8
- **状态**：active

> "谁开轮 × 谁给内容"2×2 控制权矩阵给本决策页补上缺失的反向判据（现页只讲组合方向）：**Agent 的价值 = 交给它的内容决定权**。VAD 自动开轮+模型自由生成=价值高；应用开轮+模型自由生成=中；应用开轮+现成文本逐字读=零——external API 与 bank linear 两种 persona 同在此行，挂 Agent 反而是负资产（丢 per-turn `instructions`、多一圈 Foundry runtime、无 `interim_response`），应走 `?model=` + 最小模型、Agent 字段留空；应用开轮+per-turn instructions 约束=模型模式独有档（Agent 模式失去 per-turn 参数化——"Voice Live 组合方向相反"Claim 的补充）。Agent 在语音场景的四个正向落点：分阶段混合、追问、内容无法预写、多 persona 共享同一 brain。产品配置启示：brain 类型应显式分三档 external-brain / foundry-agent / model+instructions。

### Claim: Hosted Agent 已经是"framework 自选、runtime 托管"——客户说"不想只有 Hosted Agent"，本质是想把 runtime 这一半也换成自己的
- **ID**：foundry-agent-type-selection-c10
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]、[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **置信度**：0.7
- **状态**：active

> Hosted Agent 用任意框架（MAF / LangGraph / OpenAI Agents SDK）写、打成镜像，Foundry 负责每会话 VM 级沙箱、闲置回收与带状态恢复、Entra agent identity 与 Responses / Invocations 端点。所以选型主线"是否需要自己控制 Agent Runtime"在三层划分下可以说得更准：framework 那一半已经自选，争议只在 Runtime 层；自建 runtime 的对照清单是 kagent CRD + GitOps、AKS Kata 节点池 + agent-sandbox / OpenSandbox、PostgreSQL / Dapr state store、Workload Identity → Entra Agent ID、kmcp + agentgateway、OTel → App Insights，换来数据与执行环境留在自己网络里、隔离与出站可按安全要求定制。与 Agent 365（Platform 层）不冲突。见 [[agent-infra-three-layers]]。

### Claim: 按"loop 归谁"分三类 agent——B 类（基于现成编码 harness）在作者眼里像 A、在运行时眼里像 C；真正的成本分界在 A 与 B 之间，Foundry 的 Prompt ≈ A、Hosted ≈ C，B 没有直接对应
- **ID**：foundry-agent-type-selection-c11
- **来源**：[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]（2026-11-15 修订）、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> A 声明式：作者只写指令、选模型、挂 MCP 与知识源，loop 是平台的通用 loop，几百个 agent 可共用一个服务、需要执行代码再按需领沙箱。B 基于现成 harness：作者写 AGENTS.md、skills、MCP 配置，没有一行 loop 代码，但跑的 loop 需要文件系统和 shell，每会话独占一个沙箱。C 自写 loop：Agent Framework / LangGraph 打成镜像。B 与 C 每会话一个 Kata VM，成本与冷启动是另一个量级。kagent 1.x 的 Harness（`kagent` / `byo` / `codex` / `claude`）分别落在三类上；本系列参考实现本质上是一个只做 B 类的平台。这给本页"Runtime 归属"主线补了一个维度：Prompt + Copilot harness 一档是"Microsoft 跑 loop"的 B 类变体，而"用第三方编码 CLI 当 harness"的 B 类在 Foundry 内没有托管形态。

### Claim: 在 AKS 上自建 agent runtime 的理由只剩三类，前提是团队愿意长期维护控制面；A、C 类放 Foundry、只把 B 类放 AKS 的混合布局可共用同一租户与 agent 身份
- **ID**：foundry-agent-type-selection-c12
- **来源**：[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-16 确认——依据：来源 [[AKS-Agent-Runtime系列10：为什么在AKS上自建]]（2026-11-15 修订），修订后原文仍含本条的数字与结论

> 三类理由：① 直接跑现成编码 CLI——Hosted 要求容器实现 Responses 或 Invocations，这些 CLI 不说这些协议，要用就得自己包一层（参考实现的适配器做的正是这件事）；② 沙箱规格——Hosted 最大 2 vCPU / 4 GiB，编码 agent 快照镜像就 1.46 GB，大仓库构建与全量测试 2 vCPU 常不够，GPU 更不用说，AKS 由节点池定规格；③ 出站粒度——Hosted 可走客户 VNet、工具经 Toolbox，但"某 agent 只能读某仓库不能推、撤销 1 秒多生效"这一级要自己搭。代价清单（几天 PoC 就撞上）：单副本 + SQLite 发版即停、多副本要自加 lease 与 fencing；回收只从状态库往外做；突发下逐请求授权先垮（51 个 503、0 个 429）；一项申请缺批准整个应用新会话 503；Claude Code root 下要 `IS_SANDBOX=1`；令牌服务要自写、代表用户要管理员同意；再加订阅策略（Key Vault 创建即关公网、Service Bus SAS 被禁、PostgreSQL 两区开不了、集群每天半夜停机）。不愿意长期维护控制面，三个理由再充分也应先想能否在 Hosted 那侧绕过去。十篇 PoC 的总结判断，选型本身未在真实项目验证。

## 冲突与演进

- 2026-11-24：/revalidate 写回 11-22 loop-revalidate 提议（用户裁决）："治理分层"一条修订——Hosted 可选配 `rai_config` 平台 guardrail，分水岭改为"Prompt 默认带、Hosted 需显式配置"；选项 B 劣势、放弃理由同步改。

- **2026-08-30**：注入 08-20 文档修订的三组 Hosted 运行时经济学硬约束（双 ID 生命周期/per-session 计费/冷启动无 benchmark），"Hosted 硬约束表"证据面扩充。
- **2026-08-16**：源文章《Foundry Agent 全面对比》2026-07-31 修订确认 Workflow Agent 于 2026-12-01 退役，官方类型收窄为 Prompt/Hosted 二元（姊妹篇《Foundry Toolbox与Skills深度解析》同日确认）。本决策页据此修订：① 选项 C 标注 `superseded`；② 选型框架主线由三选一改为二元；③ 新增 Claim 记录退役事件与编排责任下沉路径（Hosted 内 harness/Agent Framework + A2A + Skills）；④ `decision_status` 保持 `active`（决策主线本身未被推翻，仅选项集收窄）。

- **2026-11-07**：更正时态——Workflow Agent 是"定于 2026-12-01 退役"，不是"已于"（写作时尚未到期）；官方类型收窄为 Prompt / Hosted 的结论不变。

- 2026-11-07：/revalidate 复核——确认 1（+0.1）、修订 4、待定 2

- **2026-11-07**（/detect-conflict 裁决）：标题、背景、选择与前提假设同步到 /revalidate 修订后的三档框架；选项 B 改为 GA；选项 C 注释时态改为"定于"；硬约束中的 idle 断连与 session 回收超时区分开。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1
- **2026-11-14**：AKS Agent Runtime 系列 07/10 注入。harvest 提出的"AKS 自建 vs Hosted Agents"决策候选按用户裁决**并入本页**、不另起决策页：决策结论补"Foundry 之外再加一档 AKS 自建"的判断顺序，新增 A/B/C 分类与自建三类理由两条 Claim。`decision_status` 保持 `active`。

## 关联概念

- [[agent-runtime]] — `grounds` Prompt / Hosted 的分水岭是 runtime 归属
- [[agent-platform]] — `part-of` 在 Foundry 这个托管 agent platform 上的类型选择
- [[agent-session-control-plane]] — `constrains` 选 AKS 自建就意味着要自己写并长期维护会话控制面
- [[copilot-studio]] — `contrasts` Copilot Studio 是 Power Platform 上的 SaaS 构建产品，Foundry Agent Service 是 Azure 上的 agent 运行时，两者不在同一层
- [[copilot-studio-harness-selection]] — `contrasts` 同为微软 agent 选型，Foundry 以 Runtime 归属为主线，Copilot Studio 以任务重量为主线
- [[a2a-protocol]] — `uses` Workflow Agent 退役后，跨 agent 编排下沉到 Hosted Agent 内的 harness，agent 之间经 A2A 互调

## 关联方法

（暂无）

## 来源

- [[Foundry-Agent三种形态对比与选型]] — 三类型能力、治理与场景选型全景（2026-07-19）
- [[Foundry-Toolbox与Skills解析]] — Skill 支持文档矛盾、harness 控制权、成本模型（2026-07-30）
- [[Agent基础设施系列01：三层划分与自建路线]] — Hosted Agent 与 Agent 365 分属 Runtime 与 Platform 层、自建 runtime 对照表（2026-11-02）
- [[Agent基础设施系列04：Framework层与三层串联]] — Hosted Agent 在锁定矩阵中的位置（2026-11-02）
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — 按 loop 归谁分三类（2026-11-13）
- [[AKS-Agent-Runtime系列10：为什么在AKS上自建]] — 与 Hosted Agents 逐项对照、自建三类理由与代价、判断顺序（2026-11-13）
