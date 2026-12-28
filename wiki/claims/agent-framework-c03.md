---
title: "五个代码框架按编排方式与状态恢复区分——微软栈要上 Hosted Agent 先用 Microsoft Agent Framework，复杂状态图用 LangGraph，长任务跨审批看 Dapr Agents；共同前提是状态存储外置"
id: agent-framework-c03
tags:
  - wiki
  - claim
---

### Claim: 五个代码框架按编排方式与状态恢复区分——微软栈要上 Hosted Agent 先用 Microsoft Agent Framework，复杂状态图用 LangGraph，长任务跨审批看 Dapr Agents；共同前提是状态存储外置
- **ID**：agent-framework-c03
- **关于**：[[agent-framework]]
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]、[[Foundry-Agent三种形态对比与选型]]
- **首次出现**：2026-11-02
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]
  - 推断｜2026-11-02｜支持｜[[Foundry-Agent三种形态对比与选型]]
  - 官方文档｜2026-12-28｜支持｜[Foundry Hosted Agents（Agent Framework）](https://learn.microsoft.com/en-us/agent-framework/hosting/foundry-hosted-agent)｜Hosted Agents 已 GA，Agent Framework 有专门托管集成
  - 官方文档｜2026-12-28｜支持｜[Persistence - LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)｜checkpointer 管线程内状态、store 管跨线程；内存 saver 重启即丢，须用 PostgresSaver 等外置
  - 官方文档｜2026-12-28｜支持｜[dapr/dapr-agents](https://github.com/dapr/dapr-agents)｜DurableAgent 跑在 Dapr durable workflow 上；仓库自述为 Python framework
  - 官方文档｜2026-12-28｜限定｜[Microsoft Agent Framework Overview](https://learn.microsoft.com/en-us/agent-framework/overview/)｜MAF 另提供 Harness Agent 与 Go（public preview）；"仅 Python"只适用于 Dapr Agents
- **复核**：2026-12-28 修订——依据：[Foundry Hosted Agents（Agent Framework）](https://learn.microsoft.com/en-us/agent-framework/hosting/foundry-hosted-agent)、[Persistence - LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)、[dapr/dapr-agents](https://github.com/dapr/dapr-agents)

> Microsoft Agent Framework：agent + 代码级 workflow，AgentSession 与 workflow checkpoint，Hosted Agent 一等支持（Hosted agents 已 GA，另提供 Harness Agent）、承接退役的 Foundry Workflows。LangGraph：节点 + 条件边，Checkpointer + Store 可落 PostgreSQL，Hosted Agent 与 kagent BYO 都能跑。Google ADK：多 agent + workflow agent，SessionService / MemoryService，kagent 声明式 agent 内部用的就是它的 Go / Python 实现。OpenAI Agents SDK：handoff + guardrail，session 与内置 tracing，轻量。Dapr Agents：DurableAgent 跑在 Dapr Workflow 上，每步落 state store、断点重放，仅 Python。Hosted Agent 里 planner 与 state 都由你的框架持有（Prompt Agent 则全是平台黑盒）。不要把会话和 checkpoint 留在进程内存里，否则 runtime 一换就断。选型来自文档与经验，未做横向实测。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 4db59530
- 2026-12-28 16:26｜/revalidate｜最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Foundry Hosted Agent…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：判断主线仍成立（Hosted agents 官方文档把 Agent Framework、LangGraph、OpenAI Agents SDK 列为一等托管框架；LangGraph 的 checkpointer 与 store 分工、Dapr Agents 的 DurableAgent 都核到），但 Hosted Agent 已 GA、支持的框架清单扩大，MAF 自带 Harness Agent，需更新措辞。Google ADK、OpenAI Agents SDK 两项本轮未逐项核到。｜校验 fef98165
