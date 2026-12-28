---
title: Foundry Agent 三种形态对比与选型
created: 2026-07-19
updated: 2026-08-20
tags:
  - azure
  - foundry
  - agent
  - hosted-agent
  - prompt-agent
  - workflow-agent
  - governance
  - architecture
description: 全面对比 Microsoft Foundry 中的 Agent 类型——Prompt Agent（Foundry 帮你运行）与 Hosted Agent（你自己运行，Foundry 帮你托管）——的架构、Memory、Planner、工具、治理、可观测性、模型自由度与成熟度，给出 80/20 场景选型规则，并专节回答 Voice Live 与两类 Agent 的组合关系。原第三类 Workflow Agent 已于 2026 年中从官方 Agent 类型中移除（Workflows 将于 2026-12-01 退役），相关章节保留为历史记录并加注
---

# Foundry Agent 三种形态对比与选型

> [!IMPORTANT]
> **2026-12-28 复核更正**："Voice Live 的 agent 绑定只认 Prompt Agent、指向 Hosted Agent 属未定义行为"已不成立。官方 [Use Voice Live with hosted agents](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-voice-live-hosted-agent-integration) 写明 "Hosted agents support two protocols — Responses and Invocations. Voice Live works with both"：Responses 协议的 Hosted Agent 可以用 agent 名与 project 名直接连，Invocations 协议的按兼容写法改造后也能接，客户端都用 Entra（DefaultAzureCredential）认证。容器内用 `invocations_ws` 自带语音管线的路径仍然有效，只是不再是唯一选择。下文"为什么 agent_id 调不通 Hosted Agent"一节保留作当时记录。

> 在 Microsoft Foundry 里建 Agent 时，Prompt Agent、Hosted Agent、Workflow Agent 到底差在哪？什么场景该用哪个？
> 姊妹篇（语音入口视角）：[Voice Live 系列 02：解耦 Agent Service 后的架构演进](../VoiceLive/Voice-Live系列02：解耦Agent-Service后的架构演进.md)。

> [!WARNING]
> **更新说明（2026-07-31）：Workflow Agent 已从官方 Agent 类型中移除**
> 本文写作时（2026-07-19 前后的资料），Foundry 还有 portal 可视化的 multi-agent workflows（本文称 Workflow Agent，public preview）。但据最新官方文档（[Agent Service Overview](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)，2026-07-09 更新）：
>
> 1. **Agent 类型只剩两类**——Prompt agents 与 Hosted agents。"Workflow Agent"不再作为一种 agent 类型出现在文档和 portal 中。
> 2. **Workflows 功能本身进入退役倒计时**——官方明确 "Microsoft Foundry is retiring workflows on **December 1, 2026**"，禁止新的生产依赖；新开发指引改用 **Microsoft Agent Framework** 的 workflow orchestrations（代码级），存量 workflow 有官方迁移指南（见 [Build a workflow in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow) 的 Migration guide 节）。
> 3. **多 Agent 编排的新承接**：原 Workflow Agent 承担的"确定性多 Agent 协作"没有消失，而是**从"托管 YAML/可视化产品"下沉回代码与 harness 层**——
>    - **Hosted Agent 内代码编排**：任意 harness（Agent Framework / LangGraph / OpenAI Agents SDK / Anthropic Agent SDK / GitHub Copilot SDK）自带 sub-agent、handoff、并行等编排原语；
>    - **A2A 协议（preview）**：agent 间委派的平台级标准通道（Agent A 保留 thread 控制权的 A2A tool 调用，或完整 handoff）；
>    - **Skills 层**：overview 对比表中 Prompt Agent 与 Hosted Agent 现均标注 **Skill support: Yes**，流程性知识可以以 skill 形式复用而不必固化成编排图（详见姊妹篇 [Foundry Toolbox 与 Skills 解析](Foundry-Toolbox与Skills解析.md)）。
>
> 这印证了一个判断：微软放弃了把编排层做成独立托管产品的路线，把它交还给 agent framework 生态（harness 即编排）。**本文 Workflow Agent 相关内容（第一、二、五节及各对比表相应行列）保留为历史记录，均已就地加注；选型结论以两类 Agent 为准。**

---

## 一、一句话定位

| 类型 | 一句话 | 类比 |
|------|--------|------|
| **Prompt Agent** | **Foundry 帮你运行 Agent**——你只提供 instruction + tools + model + knowledge 配置，运行时归微软 | Azure Functions / Copilot Studio 的技术版 |
| **Hosted Agent**（preview） | **你自己运行 Agent，Foundry 帮你托管**——你写代码打包成容器，Foundry 只管 Hosting / Identity / Scale / Monitoring | Kubernetes（自带工作负载，平台管底座） |
| ~~**Workflow Agent**~~（⛔ 2026-12-01 退役） | **编排多个 Agent 的确定性工作流层**——基于 Microsoft Agent Framework，可视化 + YAML 定义多 Agent 协作 | Logic Apps / Step Functions 的 Agent 版 |

三者不是同一维度的竞争关系：Prompt 与 Hosted 是**单个 Agent 的两种运行时归属**，Workflow 是**它们之上的编排层**。

> ⚠️ 2026-07-31 更新：Workflow Agent 已不再是官方 agent 类型（见文首更新说明）。"编排层"这个维度本身仍然存在，只是载体从托管产品换成了 Agent Framework 代码 / harness 原语 / A2A 协议。

---

## 二、架构与运行时：谁持有 Planner 和 State

### Prompt Agent：托管黑盒运行时

创建时只声明四样东西——instructions、tools、model、knowledge。其余全部由 Foundry Agent Service 运行时接管：

- **Planner 是黑盒**：怎么决定调哪个工具、怎么重试、怎么分步，微软控制，不可自定义。
- **State 由 Thread / Run 承载**：会话历史、run 状态由微软维护，retrieval、ranking、pruning、consolidation 策略都不归你管。
- **调用面**：Responses API（新版 Foundry Agent Service 已 GA，架构上取代旧 Assistants API 思路）。

### Hosted Agent：自带运行时的容器

你用任意框架写 Agent——LangGraph、Microsoft Agent Framework、OpenAI Agents SDK 都行——打包成 Docker 镜像推到 ACR，Foundry 拉取镜像、分配算力、签发专属 **Entra agent identity** 和 endpoint。

- **Planner 完全自定义**：LangGraph 的 StateGraph 节点、条件边、Human-in-the-loop 审批节点，随便设计。
- **State 自己设计**：复杂图状态、长期记忆（Mem0 / GraphRAG / Redis / PostgreSQL）自由接入。
- **隔离模型**：每个 session 一个 VM 级隔离 sandbox，带持久文件系统（`$HOME` 和 `/files`），支持 scale-to-zero + 有状态恢复——idle 15 分钟后算力回收，session 恢复时状态自动还原。
- **三种调用协议**（可同时暴露）：
  - `/responses` —— OpenAI Responses 兼容，对话式调用首选；
  - `/invocations` —— 任意 JSON 进出，适合 webhook 接收器、批处理、协议桥接（如 AG-UI）；
  - `/invocations_ws` —— 全双工 WebSocket，实时语音等双向流场景（见第六节）。

#### Session 与 Conversation：双 ID 状态模型（2026-08-20 补充）

Hosted Agent 用两个 ID 管理状态，绑定的是**两种生命周期完全不同的资源**——这是理解其状态模型的关键（[Hosted agents 概念文档](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)）：

| | **sessionId（计算面）** | **conversationId（数据面）** |
|---|---|---|
| 指代什么 | 带持久化状态的逻辑会话：沙箱 `$HOME` + `/files` 上传文件 | 对话历史的持久记录：messages、tool calls、responses |
| 存活方式 | 随计算走：idle 15 分钟回收算力、状态转持久化，同 ID 再引用时恢复；**30 天不活跃永久删除** | 存在 Foundry 存储，独立于计算状态长期保留 |
| 消费方 | 只有绑定的计算实例 | 跨渠道读取：Playground、API、Teams 等发布渠道 |

**两协议下"谁是主概念"相反**：

- **Responses 协议**：`conversationId` 为主。平台自动管理对话历史，并为每个 conversation 关联一个 session、把 sessionId 返回给客户端——客户端几乎只在调 `/files` 上传文件时用到它。
- **Invocations 协议**：`sessionId` 为主。客户端自己持有 sessionId 跨交互维持状态、用它上传文件；**没有平台托管的对话历史**，消息历史在自己代码里维护，conversationId 不存在于此协议。

准确的理解方式不是"Responses 被迫另造 conversationId"，而是：**session 沙箱是底层公共设施，两个协议都建在它上面**——Invocations 是薄封装（直接交出沙箱句柄，历史自理），Responses 是厚封装（在沙箱之上叠加平台托管的对话历史层，替你维护 conversation→session 映射）。即使只有一个协议，两个概念也不会合并——"聊天记录"与"可休眠的文件系统快照"生命周期不同，**一个标识符只应指代一种生命周期的资源**（类比 K8s 的 Pod 与 PVC 分开命名）。

**生命周期脱节的实际后果**：conversation 永久保留而 session 30 天不活跃即删，因此会出现"对话记录还在、当年引用的文件已消失"的状态。此时 conversation **作为对话记录仍然完备**——文件在对话中留下的全部痕迹（agent 读文件后产出的摘要、分析、执行结果）都以文本固化在历史里；但**作为可复现的工作环境不完备了**——无法让 agent 重新打开旧文件做新分析。类比会议纪要永久归档、会议室里的报表原件被清空：结论随时可查，想基于原件提新问题得重新上传。工程推论：**原始文件的源头责任在客户端**，平台只在 session 存活期内保管工作副本；对后续对话重要的文件，要么保持 30 天内活跃，要么客户端自留原件、session 失效后重新经 `/files` 上传。

### Workflow Agent：编排层（⛔ 历史记录，2026-12-01 退役）

基于 Microsoft Agent Framework 的多 Agent workflows（写作时 public preview）：在 portal 可视化设计器或 VS Code AI Toolkit 里用 YAML 定义确定性、有状态的编排流程，协调多个 Agent 按序/分支/并行工作。适合"单个 Agent 装不下"的业务流程——Prompt Agent 自身的多 Agent 能力有限，复杂协作主要靠这一层（或者干脆在 Hosted Agent 里用 LangGraph 自己编排）。

> ⚠️ 2026-07-31 更新：括号里那条"备选路线"最终成了正主——官方宣布 Workflows 于 2026-12-01 退役，指引新开发直接用 Microsoft Agent Framework 的 workflow orchestrations（代码级编排，可打包为 Hosted Agent 部署）。

---

## 三、十维能力对比

| 维度 | Prompt Agent | Hosted Agent |
|------|-------------|--------------|
| **架构** | 声明式配置（instruction/tools/model/knowledge），运行时归微软 | 自带代码 + 容器，Foundry 只管 Hosting/Identity/Scale/Monitoring |
| **Memory** | Thread / Run History，微软控制 retrieval/ranking/pruning/consolidation | 完全自由：Mem0、GraphRAG、Redis、PostgreSQL、自建向量库 |
| **Planner** | 黑盒，不可自定义 | 任意：LangGraph 节点图、含 Human Approval 的审批流 |
| **Tool** | 官方工具集：AI Search、Bing Grounding、Code Interpreter、Functions、MCP | 无限制：容器内 ssh/kubectl/redis/SAP/Oracle/mainframe 客户端都行；另可通过 **Toolbox MCP endpoint** 用 Foundry 托管工具（Web Search、File Search、Code Interpreter、AI Search、custom MCP、A2A） |
| **State** | Thread 由微软维护 | 自己设计任意复杂 state；per-session sandbox 持久化 |
| **治理** | **Strong**：RBAC、Audit、Monitoring、Prompt Shield、Content Filter、Cost Tracking 全在 portal 开箱即用 | **Medium（内容层）**：Foundry 只看得见 Input/Output/Container 边界，内容安全、prompt 防护需在代码内自接；**身份层与 Prompt 同源**（专属 Entra agent identity + 显式 RBAC），详见第四节 |
| **可观测性** | Portal 直接看 Thread、Run、Tool Call、Token 消耗 | 协议库内置 OpenTelemetry（trace 进关联的 App Insights），但 Agent 内部推理步骤、planner 决策需自己埋点（LangSmith / Phoenix / 自定义 span） |
| **多 Agent** | 有限（A2A tool 委派，被调 agent 结果返回主 agent），~~复杂协作靠 Workflow Agent~~（⚠️ Workflows 退役后复杂协作统一走右列） | LangGraph 任意复杂 Supervisor / 层级结构，容器内自己编排；harness 自带 sub-agent/handoff 原语；A2A 协议（preview）跨 agent 委派 |
| **模型** | 仅 Foundry 支持的模型（GPT-5 / GPT-4.1 / Phi 等） | 任意模型：Azure 上的 GPT-5，也可以 Claude / Gemini / DeepSeek / Qwen / Llama（第三方模型 at your own risk，出口流量与合规自负） |
| **成熟度** | **GA**（新版 Foundry Agent Service 已 GA，唯一生产级选项） | 写作时 **Preview**；~~multi-agent workflows 也是 public preview~~（⚠️ Workflows 已定 2026-12-01 退役，不得新建生产依赖） |

一条判断主线贯穿所有维度：**是否需要自己控制 Agent Runtime**。不需要 → Prompt Agent 拿全套托管红利；需要 → Hosted Agent 拿全部自由度，代价是治理和可观测性要自己补。

---

## 四、治理与安全：三类 Agent 的分层对比

治理是选型中差距最大、也最容易被低估的维度。但"Prompt 强、Hosted 弱"的笼统说法并不准确——把治理拆成**身份、内容、审计、成本**四层看，差异的真实分布是：**三者在身份层站在同一套 Entra Agent ID 体系上，分水岭在内容层和可观测性的内层**。

> ⚠️ 2026-07-31 更新：本节各表的 Workflow Agent 列保留为历史记录。其身份/内容结论（治理落在成员 Agent 上）在迁移到 Agent Framework 代码编排后依然成立——编排下沉到 Hosted Agent 容器内，治理特征即并入 Hosted Agent 列。

### 4.1 身份与访问层：三者同一套 Entra Agent ID 体系

Foundry 把 agent 身份统一建在 **Microsoft Entra Agent ID** 上——一种专为 AI agent 设计的 Entra 身份类型，两层模型：

- **Agent Identity Blueprint**：治理一类 agent 身份的模板对象，持有 OAuth 凭据，负责身份的创建/更新/删除（身份签发权）；
- **Agent Identity**：具体 agent 的专属 service principal——agent 调工具时，Foundry 用 blueprint 凭据向 Entra 换取该身份的 token，再认证下游服务，全程无 API key。

关键含义：**人类身份的那套治理能力——Conditional Access、Identity Protection、audit log、identity governance——全部延伸到了 agent 身份上**，Entra admin center 有专门的 Agent identities 视图。

三类 Agent 在这一层的落地方式：

| | Prompt Agent | Hosted Agent | Workflow Agent |
|---|---|---|---|
| 身份分配 | 自动管理；**published 后获得专属 agent identity**，unpublished 共用 project 级身份 | **部署时自动创建 per-agent 专属身份**；另有 project managed identity 负责基础设施（如 ACR 拉镜像），与运行时身份分离 | 编排层自身是托管 artifact；身份治理落在**每个成员 Agent** 上，各用各的身份 |
| 默认权限 | 官方工具链内置授权 | 默认仅 project endpoint 模型推理 + session storage | 继承成员 Agent 权限 |
| 扩展权限 | portal 配置工具连接 | **手动给 agent 的 Entra ID 授 RBAC**——访问自己的 Storage/Key Vault/SQL 需逐项授权，天然最小权限 | 按成员逐个授权 |

值得强调：Hosted Agent 在身份层**不弱反强**——"每个 agent 一个 SP + 手动 RBAC"意味着能精确审计"哪个 agent 访问了哪个资源"，比黑盒运行时的隐式授权更可控。当前限制：仅部分工具支持 agent identity 认证（MCP 在列）；unpublished agent 用共享身份，治理粒度在发布后才完整。

### 4.2 内容安全层：真正的分水岭

| | Prompt Agent | Hosted Agent | Workflow Agent |
|---|---|---|---|
| Prompt 注入防护 | **Prompt Shield 内置**，零代码 | 自建（代码内接检测） | 取决于成员：prompt agent 成员有内置，hosted 成员自建 |
| 内容过滤 | **Content Filter 内置**在运行时 | 自己调用 Azure AI Content Safety 或自建 | 同上，按成员 |
| 第三方模型风险 | 不适用（仅 Foundry 模型） | Claude/Gemini 等 at your own risk，数据出境合规自负 | 若含 hosted 成员则同左 |

这一层是"Medium 治理"说法的真实来源：Foundry 对 Hosted Agent 的内容可见性止于容器边界（Input/Output/Container 健康），**容器内的每一次 LLM 调用都在平台防线之外**。

### 4.3 审计与可观测性层

| | Prompt Agent | Hosted Agent | Workflow Agent |
|---|---|---|---|
| 平台侧可见 | Thread、Run、Tool Call、Token 全在 portal | 容器边界遥测；协议库内置 OTel 骨架（`/readiness`、OTLP export、graceful shutdown 由 `azure-ai-agentserver-core` 继承），trace 进关联 App Insights | **conversation tracing + agent monitor** 在 portal 内置；流程每步（哪个 agent、什么输入输出）可追溯 |
| 内层可见 | 运行时黑盒，但微软替你记录了标准事件 | **planner 决策、中间 LLM 调用要自己埋 span**（LangSmith/Phoenix/自定义） | 编排层透明（YAML 即流程），成员内层按各自类型 |
| 流程审计 | 单 agent 无流程概念 | 自己代码自己审 | **流程即配置**：YAML 版本化，业务流程本身是可 diff、可回溯的 artifact——这是 Workflow 相对代码编排最大的治理优势 |

### 4.4 成本层

- **Prompt Agent**：Token 级 Cost Tracking 开箱即用，portal 直接看。
- **Hosted Agent**：算力（sandbox）+ token 双成本；跨模型（尤其第三方 API）的成本聚合要自己算。
- **Workflow Agent**：成员成本可分别追踪，但"一次业务流程花多少钱"的端到端归集目前要自己汇总。

### 4.5 治理选型直觉

1. **强合规组织（金融/医疗/政府）**：Prompt Agent 的开箱内容安全 + 审计仍是权重最高的理由——用 Hosted 复刻同等**内容层**治理水位的工程成本常被严重低估。
2. **但"要治理就不能用 Hosted"是误区**：身份与访问层三者同源（Entra Agent ID），Hosted 甚至因显式 RBAC 更可审计。Hosted 的治理缺口集中在内容层和内层可观测性，是**可以用工程补的**（Content Safety API + OTel 埋点），只是要把这笔工程量算进选型。
3. ~~**多 Agent 流程要审计**：优先 Workflow Agent 而不是 Hosted 内代码编排——"流程即 YAML"天然满足"业务流程可回溯"的合规诉求。~~（⚠️ 2026-07-31 更新：此建议随 Workflows 退役失效。"流程即配置、可 diff 可回溯"的诉求现在靠 **Agent Framework 编排代码进版本控制** 实现——代码同样可 diff、可 code review，且比 YAML 表达力更强；平台侧流程审计靠 tracing 补齐。）

---

## 五、Workflow Agent：什么时候需要编排层（⛔ 历史记录 + 2026-07-31 重写）

> ⚠️ 本节原文写于 Workflows 尚存时，保留作历史记录；退役后的编排选型见本节末尾"更新后的编排选型"。

Prompt Agent 单体能力有边界：planner 黑盒、多 Agent 协作有限。当业务需要**多个职责单一的 Agent 按确定性流程协作**时，（写作时）有两条路：

| 路线 | 形态 | 适合 |
|------|------|------|
| ~~**Workflow Agent**（multi-agent workflows）~~（⛔ 2026-12-01 退役） | portal 可视化设计器 / VS Code AI Toolkit + YAML，基于 Microsoft Agent Framework，确定性、有状态编排 | 想留在托管体系内：流程可视化、审计友好、不写编排代码 |
| **Hosted Agent 内自编排** | LangGraph / Agent Framework 代码级编排，整个多 Agent 系统打包成一个容器 | 编排逻辑复杂到 YAML 表达不了：动态拓扑、复杂条件路由、跨模型调度 |

两条路的分界线和第三节的主线一致：**编排逻辑是否需要代码级控制**。Workflow Agent 本质是把"多 Agent 协作"也纳入托管治理体系——流程即配置、每步可审计；Hosted 自编排则是把编排也当成自己代码的一部分。

~~需要注意 Workflow Agent 目前是 public preview，YAML schema 与设计器能力仍在演进，生产依赖需锁版本评估。~~

### 更新后的编排选型（2026-07-31）

Workflows 退役后，"确定性多 Agent 协作"的答案收敛为三层机制的组合：

| 机制 | 形态 | 适合 |
|------|------|------|
| **Hosted Agent + harness 编排** | Agent Framework workflow orchestrations（官方迁移目标）/ LangGraph / OpenAI Agents SDK / Anthropic Agent SDK / GitHub Copilot SDK，harness 自带 sub-agent、handoff、sequential/concurrent/group-chat 等原语，整个系统打包为容器 | 确定性流程、复杂拓扑、跨模型调度——原 Workflow Agent 的全部场景 |
| **A2A 协议（preview）** | 平台级 agent 间委派通道：A2A tool 调用（主 agent 保留 thread 控制权）或完整 handoff（被调 agent 接管 thread） | 跨团队/跨项目的独立 agent 互调，不想合并进同一个容器 |
| **Skills** | Prompt Agent 与 Hosted Agent 均支持（overview 对比表 Skill support: Yes/Yes），把流程性知识封装为可复用 skill | "多步骤流程"其实是可复用的操作知识、而非必须固化的编排图时（详见姊妹篇 [Foundry Toolbox 与 Skills 解析](Foundry-Toolbox与Skills解析.md)） |

方向性解读：微软没有再造一个托管编排产品，而是把编排交还给 agent framework 生态——**harness 即编排层**。原来"YAML 可视化 vs 代码"的分界消失了，代价是失去 portal 可视化设计器，收益是编排表达力不再受 schema 限制、且与 GA 的 Agent Framework 生态（Semantic Kernel + AutoGen 合流）对齐。

---

## 六、Voice Live 与两类 Agent 的组合：方向相反的两条路径

姊妹篇[Voice Live 文章](../VoiceLive/Voice-Live系列02：解耦Agent-Service后的架构演进.md)讲了 Voice Live 挂 Agent 的模式三。一个自然的追问：**这个 `agent_id` 绑定对 Hosted Agent 也有效吗？**

结论：**无效——Voice Live 的 agent 绑定是 Prompt Agent 专属路径；Hosted Agent 的语音方案是反向组合。**

### 路径一（Prompt Agent）：Voice Live 在外，Agent 在后

```
Client → Voice Live API（语音壳）→ Agent Runtime（thread/run，微软托管）→ 工具
```

- 连接参数：旧版 `agent_id` + `project_id`；新版（Foundry new portal）改为 `agent_name` + `project_name`，可选 `agent_version`（灰度固定版本）、`conversation_id`（续接上下文）、`foundry_resource_override`（跨资源）。
- Voice Live 服务端把每个语音 turn 转发给托管运行时，Agent 用自己的模型推理、执行工具，结果流回 Voice Live 合成语音。
- 约束：agent 模式**不支持 key 认证**，必须 Microsoft Entra ID；session `instructions` 禁用（prompt 归 Agent 管）。
- 这是官方 public preview 的"voice-native agents"路径，与新版 Foundry Agent Service（即 Prompt Agent 体系）绑定发布。

### 路径二（Hosted Agent）：Agent 容器在外，Voice Live 在内

Hosted Agent 不接入 Voice Live 的 agent 绑定，而是自己声明 `invocations_ws` 协议，暴露全双工 WebSocket：

```
wss://<account>.services.ai.azure.com/api/projects/<project>/agents/<agent>/endpoint/protocols/invocations_ws?api-version=v1&agent_session_id=<id>
```

```
Client → invocations_ws（平台透明代理，原始字节转发）→ 你的容器
                                                        └── 容器内语音管线：Voice Live SDK / Pipecat / LiveKit Agents
```

- 平台在 APIM 层做认证（Entra bearer token，容器看不到）和路由，之后**不解析、不转换、不缓冲**任何帧——语音管线完全跑在你的容器里。
- 官方验证过的三个容器内语音框架：**Microsoft Voice Live**、Pipecat、LiveKit Agents。也就是说 Voice Live 在这条路径里从"前门"降级为"容器里的一个组件"——你的代码调用 Voice Live 获得 STT/TTS/VAD 能力，编排权在你手里。
- 级联（STT→LLM→TTS）和 speech-to-speech（gpt-realtime）两种管线都可以在容器内跑。

### 为什么 agent_id 调不通 Hosted Agent

> 2026-12-28 更正：这一节的结论已过时，Voice Live 现在可以直连 Responses 与 Invocations 两种协议的 Hosted Agent，见文首更正说明。

机制上就不兼容：Voice Live agent 模式的服务端编排依赖**托管运行时的 thread/run**——而 Hosted Agent 没有托管运行时，它的调用面只有 `/responses`、`/invocations`、`/invocations_ws` 三种容器协议。即使 Hosted Agent 暴露了 OpenAI 兼容的 `/responses`，当前官方文档没有任何"Voice Live agent 绑定指向 hosted agent"的支持路径，属未定义行为。

### Hosted 语音路径的硬约束（选型前逐项确认）

| 约束 | 值 | 影响 |
|------|-----|------|
| WebSocket 帧上限 | 1 MB（超限 close 1009） | 音频分帧要小（20ms PCM@16kHz ≈ 640 字节，安全） |
| 单连接时长 | ~30 分钟（平台滚动回收，close 1001） | 客户端必须实现带同一 `agent_session_id` 的重连；平台不重放丢失帧 |
| Session idle | 15 分钟缩容；**30 天不活跃永久删除** | 状态持久化、恢复冷启动可预期但非零；超 30 天 session 连同 `$HOME`/`/files` 全部清除（见第二节双 ID 状态模型） |
| Sandbox 算力 | 最高 2 vCPU / 4 GiB（语音建议 ≥1 vCPU / 2 GiB） | 重管线（本地 VAD + 多模型）要精打细算 |
| WebRTC | **无托管 WebRTC**（无 TURN/SFU/signaling 服务） | 要 WebRTC 得客户端+容器自己实现，`invocations_ws` 只当 signaling 通道 |
| 电话接入 | 无原生 PSTN | 用 ACS / Twilio 把电话音频桥到 `invocations_ws` |

### 语音场景的选型规则

| 需求 | 选择 |
|------|------|
| 语音 Agent + 官方工具生态够用 + 要托管治理 | **Prompt Agent + Voice Live agent 绑定**（模式三）——最短路径，preview 中最接近官方主推 |
| 语音 Agent + 自定义 planner/memory/跨模型 | **Hosted Agent + 容器内 Voice Live SDK + `invocations_ws`**——自由度全拿，但重连/缩容/WebRTC/电话全自己扛 |
| 只要语音不要 Agent 复杂度 | Voice Live 独立会话（模式二），见姊妹篇 |

---

## 七、场景选型：80/20 规则

### 80%：Prompt Agent 覆盖的企业场景

RAG 问答、FAQ、企业搜索、CRM 助手、Voice Agent（挂 Voice Live）、内部 Copilot——这些场景的共性是：**官方工具集够用、不需要自定义 planner、治理是刚需**。Prompt Agent 是目前唯一 GA 的选项，也是这些场景的默认答案。

### 20%：必须上 Hosted Agent 的信号

出现以下任何一条，Prompt Agent 就装不下了：

1. **复杂 Workflow**：多步、条件分支、循环的确定性流程（⚠️ 2026-07-31 更新：Workflows 退役后，此类需求不再有托管 YAML 兜底，一律走 Hosted Agent + Agent Framework/harness 编排）；
2. **长期 Memory**：跨会话的用户级记忆（Mem0/GraphRAG），不是 Thread 能承载的；
3. **Graph State**：需要显式状态机（LangGraph StateGraph）；
4. **复杂 Multi-Agent**：Supervisor、层级委派、动态拓扑；
5. **Human Approval**：审批节点嵌在 Agent 流程中间；
6. **跨模型编排**：按任务路由到 Claude/Gemini/DeepSeek 等非 Foundry 模型；
7. **自定义 Planner / Agentic Coding**：运行时行为本身是产品的核心竞争力。

### 演进方向

- **Prompt Agent → 企业 Copilot 的标准底座**：托管治理 + 官方工具 + Voice Live 原生集成，微软会持续往这条线堆能力；
- **Hosted Agent → 复杂 Agent 系统的运行时**：对标"把任意 Agent 框架产品化部署"，配合 Agent Framework 生态成长；
- ~~**Workflow Agent → 两者之间的粘合层**：让多个托管 Agent 组成业务流程而不必下沉到代码。~~（⚠️ 2026-07-31 更新：这条预判落空——微软选择了相反方向，"粘合层"下沉回代码/harness：Agent Framework 编排 + A2A 协议 + Skills 承接，见第五节"更新后的编排选型"。）

类比记忆：**Prompt Agent 之于 Hosted Agent，如 Azure Functions 之于 Kubernetes**——前者用运行时换省心，后者用运维换控制权。

---

## 八、小结

1. 定位（2026-07-31 修订）：**Prompt Agent = Foundry 帮你运行；Hosted Agent = 你运行、Foundry 托管**——官方 agent 类型只剩这两类；~~Workflow Agent = 之上的确定性编排层~~ 已退役（2026-12-01），编排层由 **Agent Framework/harness 代码编排 + A2A 协议 + Skills** 承接。选型主线不变且更纯粹：是否需要自己控制 Agent Runtime。
2. 治理要分层看：**身份层同源**——都建在 Entra Agent ID（blueprint + agent identity）上，Conditional Access/Identity Protection/audit 对 agent 身份全部适用，Hosted Agent 的专属 SP + 显式 RBAC 甚至更可审计；**真正的分水岭在内容层**（Prompt Shield/Content Filter 只有 Prompt Agent 内置）和内层可观测性（Hosted 的 planner 决策要自己埋点）；~~Workflow Agent 的"流程即 YAML"审计优势~~随退役改由"编排代码进版本控制 + tracing"实现。
3. Voice Live 与两类 Agent 的组合**方向相反**：Prompt Agent 用 agent 绑定（Voice Live 在外），Hosted Agent 用 `invocations_ws`（Voice Live 作为容器内组件）——`agent_id` 直连 Hosted Agent 无文档支持。
4. 成熟度梯度要进决策：Prompt Agent（GA）> Hosted Agent（写作时 preview）。生产系统当前的稳妥解是 Prompt Agent 打底，Hosted Agent 用于确实装不下的 20% 场景并锁版本；**不得再新建对 Workflows 的生产依赖**，存量按官方迁移指南迁往 Agent Framework。

---

## 九、开放问题（待验证/后续讨论）

1. **Hosted Agent 的 SLA 与配额**：preview 阶段 sandbox 算力（2 vCPU/4GiB 上限）能否满足重管线；GA 后规格与定价。（2026-08-20 补充：**冷启动无官方 benchmark**——文档仅定性承诺 "predictable cold starts"，无毫秒/秒级数字；唯一硬数字是 agent 版本创建时基础设施 provisioning 2–5 分钟，属部署时一次性开销、非 session 冷启动。首响应延迟需自己实测两条路径：新 session 首请求、idle 缩容后 resume。平台明确 **无 replica 数可配、无 warm pool**，无法用常驻换冷启动——延迟敏感场景这是选型硬信号。）
2. **Voice Live × Hosted Agent 的官方打通**：未来是否会支持 agent 绑定指向暴露 `/responses` 的 hosted agent（当前未定义）。
3. ~~**Workflow Agent 的表达力边界**：YAML 能表达的分支/循环/错误处理复杂度上限，何时必须降级到代码编排。~~（✅ 已回答，2026-07-31：官方直接退役了 Workflows——不存在"降级"问题了，代码编排（Agent Framework）就是唯一路线。）
4. **治理水位复刻成本**：在 Hosted Agent 里复刻 Prompt Agent 同等治理（内容安全+审计+成本追踪）的实际工程量评估。
5. **第三方模型合规**：Hosted Agent 调 Claude/Gemini 的数据出境、合规与"at your own risk"的边界在企业场景如何落地。
6. **多 Agent 的身份模型**：多个 Agent 协作（A2A 委派 / Hosted 容器内 sub-agent）时 Entra agent identity 的权限边界与最小权限实践——问题在 Workflows 退役后依然成立，只是载体变了。
7. **成本对比精算**：同一场景 Prompt Agent（token 计费）vs Hosted Agent（算力+token）的真实成本曲线。（2026-08-20 补充：Hosted Agent 计费是 **serverless 容器的 per-session 版**——cpu + memory × session 活跃时长、跨所有活跃 session 累加。与 FaaS 的两个关键差异：① 计费时钟跟 session 走而非请求走，每轮对话后沙箱保温最多 15 分钟也在计费，单条消息的用户实际计费 ≈ 处理时间 + 15 分钟尾巴；② 成本随并发 session 线性放大（官方原话 "oversizing multiplies cost by your concurrency"），cpu/memory 规格是单 session 的、100 并发就是 100 份，无摊薄空间——right-sizing（App Insights 看峰值，超分配 70% 才加档）比一般 serverless 更关键。全天高频稳定流量下，per-session serverless 未必比 ACA 常驻便宜。）

---

## 参考

- [What is Microsoft Foundry Agent Service? — Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)（2026-07-09 更新版：仅两类 agent 类型，Skill support 双 Yes，2026-07-31 更新说明的主要依据）
- [Build a workflow in Microsoft Foundry (Preview) — Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/workflow)（含 2026-12-01 退役声明与迁移指南）
- [Microsoft Foundry portal general availability overview — Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/concepts/general-availability)（明确禁止对 Workflows 新建生产依赖）
- [Build and run agents at scale with Microsoft Foundry at Build 2026 — Microsoft DevBlogs](https://devblogs.microsoft.com/foundry/agent-service-build2026)（"agent harness as a flex point"的官方表述）
- [Hosted agents in Foundry Agent Service — Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)（Session/Conversation 双 ID 模型、session 生命周期与 30 天删除策略，2026-08-20 补充的依据）
- [What are hosted agents? — Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)
- [Agent identity concepts in Microsoft Foundry — Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity)
- [Introducing Multi-Agent Workflows in Foundry Agent Service — Microsoft DevBlogs](https://devblogs.microsoft.com/foundry/introducing-multi-agent-workflows-in-foundry-agent-service)
- [Build a voice agent with hosted agents — Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/build-voice-agent)
- [Quickstart: Voice Agent with Foundry Agent Service — Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live-agents-quickstart)
- [Public preview: Voice-native agents in Microsoft Foundry — Microsoft Community Hub](https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/public-preview-voice-native-agents-in-microsoft-foundry/4502756)
- [Multi-agent workflows in Foundry Agent Service — Microsoft DevBlogs](https://devblogs.microsoft.com/foundry/)
- 相关笔记：[Foundry Toolbox 与 Skills 解析](Foundry-Toolbox与Skills解析.md)、[Voice Live 系列 02：解耦 Agent Service 后的架构演进](../VoiceLive/Voice-Live系列02：解耦Agent-Service后的架构演进.md)、[Voice Live 系列 01：Agent 实现架构](../VoiceLive/Voice-Live系列01：Agent实现架构.md)
