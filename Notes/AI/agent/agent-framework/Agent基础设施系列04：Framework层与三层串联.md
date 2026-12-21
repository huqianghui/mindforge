---
title: Agent 基础设施系列 04：Framework 层与三层串联
created: 2026-11-02
tags:
  - agent
  - agent-framework
  - harness
  - hosted-agent
  - microsoft-agent-framework
  - langgraph
  - google-adk
  - kagent
  - poc
description: 把之前分散写过的 Foundry Prompt Agent 与 Hosted Agent、Copilot Studio 的 harness、Claude Code 等现成 harness 归到 Framework 这一层——按 harness 归谁、能不能改分成代码框架、现成 harness、平台托管 harness 三类；对比 Microsoft Agent Framework、LangGraph、Google ADK、OpenAI Agents SDK、Dapr Agents，并说明什么时候直接选 GitHub Copilot SDK、Claude Agent SDK、OpenCode 等现成 harness；再把 Platform、Framework、Runtime 三层串起来，说明换得动靠的是镜像、协议、外置状态、身份与 trace 这几个接口；最后给出从执行面开始的四个 PoC
---

# Agent 基础设施系列 04：Framework 层与三层串联

前三篇讲的是 Runtime 和 Platform。这一篇回到最上面写代码的那一层，把我之前在 Foundry、Copilot Studio、各家 coding agent 上积累的判断归拢一下，再把三层串起来，最后定下一步做哪些 PoC。

## 一、Framework 层：区别在于 harness 归谁

`Agent = Model + Harness`。Framework 是搭 harness 的材料，harness 是搭出来的成品（见 [系列 01](../agent-platform/Agent基础设施系列01：三层划分与自建路线.md)）。我之前在 [Foundry Toolbox 与 Skills 解析](../../../../Azure/Foundary-Agent/Foundry-Toolbox与Skills解析.md) 里得出过一个结论：每个 agent 都有 harness，区别从来不是"有没有"，而是 **harness 归谁、能不能改**。按这个标准，我接触过的东西可以分成三类：

- **代码框架，自己搭 harness**：Microsoft Agent Framework、LangGraph、Google ADK、OpenAI Agents SDK、Dapr Agents。loop、状态、编排、审批都由你决定，产物是一个容器镜像。harness 的质量也归你。
- **现成 harness，拿来即用**：Claude Code、Codex、GitHub Copilot、OpenClaw、Hermes、OpenHands、Goose。行为别人已经调好，靠 skill、MCP、hook 扩展（几家的路线差异见 [Agent Harness 五平台对比](../Agent-Harness五平台对比.md)）。它们本身会执行 shell 和代码，是不可信执行环境，适合整个放进沙箱。
- **平台托管 harness，不能改**：Foundry Prompt Agent 的运行时，以及 Copilot Studio 里的大部分 harness（下一节单独对照）。配置即 agent，上手最快；新能力要等平台排期，也只能跑在自家运行时上。

**Foundry Hosted Agent 在这里的位置**很清楚：它是"framework 自选、runtime 托管"。你用 Microsoft Agent Framework、LangGraph、OpenAI Agents SDK 等任意框架写 agent，打成镜像，Foundry 负责每个会话一个 VM 级沙箱、闲置回收与带状态恢复、Entra agent identity 和 Responses / Invocations 端点（细节见 [Foundry Agent 三种形态对比与选型](../../../../Azure/Foundary-Agent/Foundry-Agent三种形态对比与选型.md)）。客户说"不想只有 Hosted Agent"，本质是想把 runtime 这一半也换成自己的——framework 那一半其实已经是自选的了。

> [!NOTE]
> Foundry 的 Workflows 将于 2026-12-01 退役，官方指引是把多 agent 编排移回 Microsoft Agent Framework 的代码级 workflow。这也说明编排正在从"平台上的可视化产品"回到 framework 层。

多 agent 怎么分工、委派、handoff（OpenAI 早期的 Swarm、LangGraph 的 swarm 库都属于这一类）是 framework 层的协作拓扑；一群 agent 怎么被创建、授权、审计和退役是平台层的运营模型，也就是 fleet。两者不互相替代，区别见 [系列 06](../agent-fleet-management/Agent基础设施系列06：Fleet-Management与Agent-Platform的区别.md)。

### Copilot Studio 的四种 harness 放在哪

Copilot Studio 把"选 harness"做成了建 agent 时的显式选项（见 [Copilot Studio 系列 03](../../../../Azure/Copilot-Studio/Copilot-Studio系列03：四种Harness对比与选型.md)）。四种 harness 的定义都存在 Dataverse 里，但执行分在三套不同的服务上，所以创建后不能互转。放到这里的分类里，它们并不都在同一格（这是 2026-10 的四种口径；2026-11 起官方只列 Microsoft Copilot、Customer Conversation、Standard 三种，Microsoft Copilot harness 对应下表的 GitHub Copilot 一行，Copilot Chat 不再单列）：

| Copilot Studio harness | 实际是什么 | 对应本系列的哪一格 |
|---|---|---|
| Standard | 前身 Power Virtual Agents 的经典运行时，按 topics 和分支走 | 平台托管、只能配置，行为接近一条确定性的 workflow |
| GitHub Copilot | Agentic Runtime 上的自主 agent loop，自己拆步骤，带 Bash 容器和文件系统 | **现成 harness + 平台托管的沙箱**：和把 Claude Code 作为 kagent AgentHarness 跑进沙箱是同一种形态，只是 runtime 由微软运营 |
| Copilot Chat | 给 M365 Copilot 挂指令、知识和动作，执行者是 M365 Copilot 的编排器 | 严格说不是一个独立 harness，而是往别人的 harness 里加配置 |
| Customer Conversation（预览） | 面向外部客户的聊天与电话，主 agent 加子 agent，答不了转人工 | 平台托管、只能配置，相当于联络中心场景的专用 harness |

**更正（2026-12-21）**：这张表和下文的运行时对应是 2026-10 的口径。官方现在列出的是三种 harness：Microsoft Copilot（原 GitHub Copilot）、Customer Conversation、Standard，Copilot Chat 已经不在现行选项里（见官方文档 [Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview)）。各 harness 跑在哪套运行时上，官方没有给出新的对照；"建后不能互转"这一点至今没有看到官方变更。

所以更准确的分法其实是两个维度：**harness 是自己搭的还是现成的**，**runtime 是自己运营的还是平台托管的**。四个组合各有代表：

- 自己搭 + 自己运营：Microsoft Agent Framework 或 LangGraph 跑在 AKS 的 kagent 上；
- 自己搭 + 平台托管：Foundry Hosted Agent；
- 现成 harness + 自己运营：Claude Code、OpenClaw 作为 kagent AgentHarness 或 Substrate actor；
- 现成 harness + 平台托管：Copilot Studio 的 GitHub Copilot harness。

剩下的 Foundry Prompt Agent、Copilot Studio Standard、Copilot Chat、Customer Conversation 都属于"只能配置"的那一类：harness 和 runtime 绑在一起，换 runtime 就要重写 agent。Copilot Studio 自己的"不能互转"就是这条规律的直接体现。

### 不同的 harness 是不是对应不同的 runtime

在 Copilot Studio 里是的（以下为 2026-10 口径，见上方更正）：Standard 跑在 Power Platform 的经典运行时上，GitHub Copilot 跑在 Agentic Runtime 上，Copilot Chat 由 M365 Copilot 的编排器执行（Customer Conversation 跑在哪套服务上，我还没有核实）。原因是在这类平台里，"运行时"本身就是 harness 的实现——经典运行时就是按 topics 和分支走的那套逻辑，Agentic Runtime 就是自主 loop 的那套逻辑。选 harness 就等于选 runtime，所以创建后不能互转，能从哪里调用、怎么计费也跟着不同。

自建或"自带 harness"的栈里，两者是解耦的。这里的 runtime 指执行环境——在哪跑、怎么隔离、怎么挂起和恢复，harness 只是跑在里面的一个进程：

- **一个 runtime 托管多种 harness**：kagent 的 Harness 字段可以选 Go / Python ADK、Claude Code、Codex 或自定义镜像，都跑在同一套 kagent / Substrate 上；
- **一种 harness 跑在多个 runtime 上**：Microsoft Agent Framework 写的 agent 打成镜像，既能上 Foundry Hosted Agent，也能上 AKS 的 kagent。

Foundry 正好同时有两种情况：Prompt Agent 的 harness 就是 Foundry 托管的运行时，和 Copilot Studio 一样绑死；Hosted Agent 的 harness 是你容器里的代码，Foundry 只提供每个会话一个 VM 沙箱的执行环境。判断标准只有一个：**harness 是不是平台自己的代码**。是，就和 runtime 绑在一起；不是，runtime 只是宿主，两边可以各自选。

### 一张图看清：每种选择把哪几层定死了

把上面这些组合放进同一张矩阵，结论就很直观：**没有哪个产品是"没有这些层"，只是替你把其中几层定死了。**

![各种选择在三层上的锁定矩阵|900](../../../../asset/agent-layer-lockin-matrix-2026-11-02.svg)

给客户选平台和服务时，我会让他们先在这张图上找到自己的那一行，再看三件事：哪几格是琥珀色，也就是平台替你定死了；这几格里有没有你将来一定要改的东西，比如隔离强度、出站策略、换模型、换编排方式；以及 Platform 那一列能不能统一。Copilot Studio 和 Prompt Agent 适合"定死也没关系"的场景；一旦预见到要改 harness，就至少要走到 Hosted Agent 那一行；要改隔离和出站，就要走到自建。

## 二、五个代码框架怎么选

| 框架                        | 编排方式                            | 状态与恢复                              | 在这套栈里的位置                                     |
| ------------------------- | ------------------------------- | ---------------------------------- | -------------------------------------------- |
| Microsoft Agent Framework | agent + 代码级 workflow            | AgentSession、workflow checkpoint   | 微软栈首选，Hosted Agent 一等支持，承接 Foundry Workflows |
| LangGraph                 | 图：节点 + 条件边                      | Checkpointer + Store，可落 PostgreSQL | 编排最灵活，Hosted Agent 与 kagent BYO 都能跑          |
| Google ADK                | 多 agent + workflow agent        | SessionService、MemoryService       | kagent 声明式 agent 内部用的就是它的 Go / Python 实现     |
| OpenAI Agents SDK         | handoff + guardrail             | session、内置 tracing                 | 轻量，Hosted Agent 支持                           |
| Dapr Agents               | DurableAgent 跑在 Dapr Workflow 上 | 每步落 state store，断点重放               | 自带持久执行，长任务首选（仅 Python）                       |

我的选择逻辑很简单：客户以微软栈为主、要上 Hosted Agent，先用 **Microsoft Agent Framework**；编排逻辑复杂、要精细控制状态图，用 **LangGraph**；长任务、要跨审批续跑，看 **Dapr Agents**，或者用 Diagrid 给已有框架加的持久执行集成。前提都一样：**状态存储外置**，不要把会话和 checkpoint 留在进程内存里，否则 runtime 一换就断。

## 三、选 framework 还是直接选一个 harness

对大部分团队来说，直接选一个成熟的 harness 往往比用 framework 从头搭更省事：agent loop、上下文压缩、工具调用、权限、子 agent 这些最难调的部分，厂商已经用自己的评测体系打磨过了（见 [Agent = Model + Harness](../../../tool/Agent=Model+Harness.md)）。微软对 GitHub Copilot SDK 和 Microsoft Agent Framework 的说法很贴切：**harness SDK 是把一个能干活的 agent 放进你的应用，framework 是让你用 agent 搭出应用。** 两者并不互斥。

**适合直接选 harness 的：**

- 任务是开放式的多步工作：写代码、做数据分析、生成文档、排查运维问题，需要读写文件、跑命令；
- 一个 agent 能独立把事情做完，不需要事先画好多个 agent 之间的拓扑；
- 团队没有精力自己调 loop 和上下文策略，愿意接受 harness 的行为方式；
- 能接受它按自己的节奏消耗 token——harness 会多想几步，简单任务用它反而"想太多"。

**适合用 framework 自己搭的：**

- 流程要确定、可审计：审批流、业务规则、合规节点，每一步做什么要能事先写清；
- 多个 agent 之间有明确的分工和交接，需要显式的状态图和 human-in-the-loop；
- 对延迟和单次成本很敏感：客服问答、语音对话这类每轮都要快、要省的场景；
- 要做成一个标准化的服务，对外暴露 Responses 之类的端点，方便在不同 runtime 之间迁移。

**两者组合**往往是最实用的：用 framework 搭外层的确定性流程，其中需要"自己想办法把活干完"的那一步交给一个 harness。比如 Microsoft Agent Framework 的 workflow 里某个节点调用 GitHub Copilot SDK 去写代码、跑分析；Copilot Studio 里让 GitHub Copilot harness 在后台定时做重活、Standard agent 在前台回答用户，也是同一个思路。

harness 的用法也有三种，选之前先想清楚是哪一种：**交互式使用**（个人在终端或 IDE 里用）；**嵌入到应用里**（GitHub Copilot SDK 经 JSON-RPC 驱动 CLI 的 server 模式，Claude Agent SDK 直接提供 Python / TypeScript 接口）；**整个当成沙箱里的工作负载**（kagent AgentHarness、Substrate actor，见 [系列 03](../agent-runtime/Agent基础设施系列03：kagent与Agent-Substrate.md)）。

### 几个 harness 怎么选

| harness | 和模型的关系 | 怎么嵌入 | 我会在什么时候选 |
|---|---|---|---|
| GitHub Copilot SDK / CLI | Copilot 订阅内可切换多家模型 | Python、TypeScript、Go、.NET、Java、Rust SDK | 微软栈客户的默认选项；Copilot Studio 的 GitHub Copilot harness 与它共享底层技术，Hosted Agent 也支持 |
| Claude Agent SDK / Claude Code | 第一方绑定 Claude | Python、TypeScript SDK | 模型选 Claude，要最强的长任务和代码能力 |
| Codex | 第一方绑定 OpenAI | CLI、桌面 App、云端任务 | 以 GPT 为主，要 App、云端、移动端一体 |
| OpenCode | 模型无关，接 75+ 家提供方 | 终端优先，多会话并行 | 要开源、多模型，不想被单一厂商绑定 |
| OpenHands | 多模型 | SDK + 远程沙箱 + 云服务 | 无人值守的 issue→PR、定时任务、agent 评测 |
| Goose | 多模型 | extension 即 MCP server，工作流写成 Recipe | 非编码的自动化，已有大量 MCP server 要复用 |
| pi | 多模型 | 极简内核，SDK / RPC 模式 | 嵌进自己的产品、做上下文工程实验；没有权限系统，必须先容器化 |
| DeepSeek Harness | 多模型，能把 Claude Code、Codex 当 sub-agent | 一切皆插件，loop 也可替换 | 编排多家 agent、采集轨迹做实验；developer preview，不进生产 |
| OpenClaw / Hermes | 多模型 | 长时运行的 agent gateway | 个人或团队的常驻助手；kagent AgentHarness 直接支持 |

选的时候有一条经验：**模型已经定了，先看这家的第一方 harness**——模型和 harness 在训练时就一起调过，体验通常最好；要多模型、要开源、要能改，就转向 OpenCode、OpenHands 这一侧，接受一定的能力损耗。各家的架构差异在 [Agent Harness 五平台对比](../Agent-Harness五平台对比.md) 里有更细的拆解。另外，skill 和 MCP 配置在各家 harness 之间基本可以搬，hook、plugin、subagent 的配置仍然各管各的——团队沉淀资产时，优先投在可移植的那一层。

## 四、三层串起来

![Platform、Framework、Runtime 三层串联|900](../../../../asset/agent-three-layers-wiring-2026-11-02.svg)

三层可以分别选，但能不能换取决于层与层之间的接口：

- **Framework ↔ Runtime**：容器镜像、调用协议（Responses、Invocations、A2A、ACP）、外置的状态存储。守住这三样，同一份 agent 代码可以在 Hosted Agent 和 AKS 上的 kagent 之间切换。
- **Runtime ↔ Platform**：agent 身份（Entra Agent ID，见 [Entra Agent ID 的双层身份模型](../../../../Azure/Foundary-Agent/Entra-Agent-ID的双层身份模型.md) 和 [系列 07](../agent-identity/Agent基础设施系列07：Blueprint与Agent-Identity的实例模式.md)）、网关路由、OTel trace。不管 agent 跑在托管还是自建 runtime 上，都按这三样接入，最后在 Agent 365 里汇成同一张台账。

反过来看，最容易被锁住的是平台托管 harness：它的 harness 和 runtime 是绑在一起的，换 runtime 就意味着重写 agent。这是给客户做选型时最值得提前讲清楚的一点。

## 五、下一步：四个 PoC

到这里，概念和选型已经梳理完了，但还有两件事没验证：AKS 上的实际数字，以及同一份代码是不是真能不改就换 runtime。接下来按这个顺序做：

![四个 PoC 的路线|900](../../../../asset/agent-infra-poc-roadmap-2026-11-02.svg)

1. **PoC 1 · 执行面**（马上开始）：AKS 开 Kata 节点池，装 agent-sandbox，配预热池和 router 鉴权。量 limits 与每节点沙箱数、预热领取和冷启动的耗时、出站按域名拦截是否生效。它不依赖任何 pre-1.0 项目，一两天能出结果，后面三个都要用到这套沙箱。
2. **PoC 2 · 同一 agent 两种 runtime**：用 Microsoft Agent Framework 写一个会跑 Python 的数据分析 agent，同一个镜像分别上 Hosted Agent 和 kagent BYO Agent，执行代码交给 PoC 1 的沙箱。量改动量、每会话冷启动与成本、Agent ID 和 trace 是否一致。
3. **PoC 3 · Substrate 超售**：AKS 上装 Substrate 和 kagent SandboxAgent，快照用 S3 兼容存储。量恢复延迟的分位数、worker 数与会话数之比、身份与凭据注入是否正确，判断它在 Azure 上离生产还差什么。
4. **PoC 4 · 长任务续跑**：用 Dapr Workflow 包一个要等人审批的多步任务，中途杀掉 pod，看能不能从断点续上、已完成的步骤会不会重复调用模型。

每个 PoC 做完单独成文，记实际数字和踩到的坑。

## 相关阅读

- [Agent 基础设施系列 01：三层划分与自建路线](../agent-platform/Agent基础设施系列01：三层划分与自建路线.md)
- [Agent 基础设施系列 02：Kubernetes 上的 Agent 沙箱](../agent-runtime/Agent基础设施系列02：Kubernetes上的Agent沙箱.md)
- [Agent 基础设施系列 03：kagent 与 Agent Substrate](../agent-runtime/Agent基础设施系列03：kagent与Agent-Substrate.md)
- [Agent = Model + Harness](../../../tool/Agent=Model+Harness.md)
