---
title: "Hosted Agent 替你做的每一项，自建都有开源对应；多承担的是运维——控制面升级、节点容量与预热池、会话数据库、冷启动调优、身份映射、网关策略、按 agent 归集 trace"
id: agent-runtime-c06
tags:
  - wiki
  - claim
---

### Claim: Hosted Agent 替你做的每一项，自建都有开源对应；多承担的是运维——控制面升级、节点容量与预热池、会话数据库、冷启动调优、身份映射、网关策略、按 agent 归集 trace
- **ID**：agent-runtime-c06
- **关于**：[[agent-runtime]]、[[agent-session-control-plane]]、[[foundry-agent-type-selection]]
- **关于关系**：[[agent-session-control-plane]] `part-of` [[agent-runtime]]；[[agent-session-control-plane]] `constrains` [[foundry-agent-type-selection]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]、[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
- **首次出现**：2026-11-02
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
  - 推断｜2026-11-02｜支持｜[[AKS-Agent-Runtime系列10：为什么在AKS上自建]]
  - 官方文档｜2026-12-28｜支持｜[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)｜per-session VM 隔离沙箱、空闲后持久化会话状态并可恢复、无需配置副本数和预热池
  - 官方文档｜2026-12-28｜支持｜[Agent Sandbox docs](https://agent-sandbox.sigs.k8s.io/docs/)｜SandboxWarmPool 预热池、休眠与恢复、可配 Kata / gVisor
  - 官方文档｜2026-12-28｜支持｜[Manage agent identity blueprints](https://learn.microsoft.com/en-gb/entra/agent-id/manage-agent-blueprint)｜blueprint 支持 Kubernetes service account 联合凭据，对应"Workload Identity 到 Entra Agent ID"的身份映射
- **复核**：2026-12-28 确认——依据：[Hosted agents in Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)、[Agent Sandbox docs](https://agent-sandbox.sigs.k8s.io/docs/)、[Manage agent identity blueprints](https://learn.microsoft.com/en-gb/entra/agent-id/manage-agent-blueprint)

> 逐项对照：容器托管与版本 → kagent Agent CRD + GitOps（多承担控制面升级、CRD 兼容）；每会话 VM 隔离沙箱 → AKS Kata 节点池 + agent-sandbox / OpenSandbox（节点容量、预热池大小、镜像来源审查）；会话与历史存储 → PostgreSQL、Dapr state store（备份与保留策略）；空闲挂起按需恢复 → 预热池休眠恢复或 Agent Substrate（冷启动调优，镜像拉取常是大头）；agent 身份 → Workload Identity 到 Entra Agent ID（身份映射、权限最小化）；工具与 MCP 接入 → kmcp + agentgateway（网关策略、MCP 鉴权）；观测 → OpenTelemetry（按逻辑 agent 而不是按 pod 归集）。换来的是数据与执行环境在自己网络里、模型 / framework / harness 自选、隔离与出站可定制、和推理或训练共享集群。AKS 系列实测后的补充：这张表还缺了最重的一块——会话控制面（[[agent-session-control-plane]]），社区组件只给底座；自建只在三类场景下值得（见 [[foundry-agent-type-selection]]）。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 fd011844
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→agent-session-control-plane `part-of` a…｜不变｜边 Claim 归位：论断说明 [[agent-session-control-plane]] `part-of` [[agent-runtime]]（2026-12-25 用户确认按预判写回）｜校验 4001ec9c
- 2026-12-25 14:23｜/edge-claims｜关于 agent-runtime、agent-session-control-pla…→agent-runtime、agent-session-control-pla…；关于关系 agent-session-control-plane `part-of` a…→agent-session-control-plane `part-of` a…｜不变｜边 Claim 归位：自建多承担的是控制面运维，这是选型的约束（2026-12-25 第三轮，用户确认准则）｜校验 fd10e3bc
- 2026-12-28 15:38｜/revalidate｜最近更新 2026-11-29→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Hosted agents in Fou…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Foundry Hosted agent 的功能面（每会话 VM 隔离沙箱、空闲回收后状态持久化、可恢复、Agent identity）与逐项开源对应（kagent、agent-sandbox、Agent Substrate、Blueprint 联合凭据）都在当前官方来源中核到；只有组织名有变化。｜校验 130cca87
