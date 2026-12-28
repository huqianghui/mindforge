---
title: "Orchestrator Pattern (Multi-Agent)"
aliases:
  - "多 Agent 编排模式"
  - "Orchestrator Pattern"
  - "Multi-Agent Orchestration"
  - "sessions_spawn"
created: "2026-05-07"
updated: "2026-11-07"
tags:
  - wiki
  - method
  - multi-agent
  - orchestration
  - openclaw
method_type: "architecture-pattern"
related_concepts:
  - "[[openclaw-agent-gateway]]"
  - "[[hermes-agent]]"
  - "[[agent-loop-architecture]]"
related_methods:
  - "[[openclaw-five-stage-gateway]]"
---

# Orchestrator Pattern (Multi-Agent)（多 Agent 编排模式）

## 摘要

Orchestrator Pattern 是 OpenClaw 多 Agent 协作的核心架构模式：通过指定一个 Orchestrator Agent（编排者）来分解任务、spawn 子 Agent 并行执行、收集结果后综合输出。关键设计决策是**Gateway 不参与任务编排**——任务分解与调度决策完全由一个普通 agent 会话通过 `sessions_spawn` 工具实现；Gateway 负责路由与会话登记，并执行可调用的 agent 清单、并发与子 agent 数上限、超时（2026-12-28 复核）。这种"编排者也是 Agent"的设计使系统保持灵活性，避免了将编排逻辑硬编码在基础设施层。

## 适用条件

- **前置依赖**：OpenClaw Gateway + 至少 2 个 agent（编排者与子 agent 都是 agent 会话；OpenClaw 的 Node 是接入的设备，不是执行节点）；或任何支持 Agent 内 spawn 子 Agent 的框架
- **适用场景**：任务可分解为多个独立子任务并行执行；需要不同专业化 Agent 协作；需要成本优化（主 Agent 用强模型，子 Agent 用轻模型）
- **不适用场景**：任务是严格串行的（无法并行化）；单 Agent 已足够处理；延迟敏感场景（spawn 有开销）

## 步骤

### Step 1: 定义 Agent 角色与 Skill 映射

- **输入**：任务需求分析
- **操作**：为每个子任务类型创建专门的 Agent 配置（system prompt + skills + model）。定义 Orchestrator 的 routing rules（skill-based routing）
- **输出**：`openclaw-team.yaml` 或等效配置文件
- **判断标准**：每个 Agent 的职责清晰无重叠，routing rules 覆盖所有子任务类型

### Step 2: Orchestrator 接收并分解任务

- **输入**：用户请求
- **操作**：Orchestrator Agent 通过 system prompt 指导，分析任务并确定需要哪些子任务、可并行的子任务组
- **输出**：子任务列表 + 执行计划
- **判断标准**：子任务之间依赖关系明确，可并行的已标识

### Step 3: Spawn 子 Agent 并行执行

- **输入**：子任务列表
- **操作**：Orchestrator 调用 `sessions_spawn`（非阻塞）为每个子任务创建独立 session。可指定 agent-id、model、timeout、sandbox 等参数
- **输出**：`{ status: "accepted", runId, childSessionKey }` 对每个子任务
- **判断标准**：所有子 Agent 已启动，无 spawn 失败

### Step 4: 监控与收集结果

- **输入**：运行中的子 Agent sessions
- **操作**：通过 `sessions_list` 监控状态，通过 `sessions_result` / `sessions_history` 收集完成的子任务结果
- **输出**：各子任务的执行结果集合
- **判断标准**：所有子任务完成或超时

### Step 5: 综合结果输出

- **输入**：所有子任务结果
- **操作**：Orchestrator 综合所有结果，生成统一的最终报告/响应
- **输出**：用户可见的最终输出
- **判断标准**：结果完整覆盖原始任务需求

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 子任务间完全独立 | 全部并行 spawn | 最大化吞吐 |
| 子任务有依赖（B 依赖 A 的输出） | 串行 spawn（A 完成后再 spawn B） | 保证数据依赖 |
| 子任务 > maxConcurrent | 分批 spawn | 避免超出全局并发上限 |
| 需要成本优化 | 子 Agent 用 cheaper model | Sub-agent 用 gpt-4o-mini 降本，主 Agent 保持强模型 |
| 嵌套深度需求 | 设置 maxSpawnDepth=2 | 允许 Orchestrator 子 Agent 再 spawn worker（推荐最深 2 层） |

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[orchestrator-pattern-multi-agent-c01]] OpenClaw Gateway 不参与任务编排，编排完全由 Orchestrator Agent 负责（可用 · active）
- [[orchestrator-pattern-multi-agent-c02]] OpenClaw 支持嵌套 Sub-Agent（默认最深 5 层，可用 maxSpawnDepth 收紧）（可用 · active）
- [[orchestrator-pattern-multi-agent-c03]] sessions_spawn 是非阻塞调用，立即返回 accepted 状态（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[openclaw-agent-gateway-c04]] OpenClaw 多 Agent 协作采用 Orchestrator Pattern，Gateway 不参与编排（可用 · active）
- [[openclaw-agent-gateway-c05]] 单个 Agent Node 内可通过 sessions_spawn 包含多个 Sub-Agent（嵌套最深 5 层）（可用 · active）

**说明本页关联的 Claim**

- 本页 `implements` [[openclaw-agent-gateway]]：[[openclaw-agent-gateway-c04]]、[[openclaw-agent-gateway-c05]]、[[orchestrator-pattern-multi-agent-c01]]、[[orchestrator-pattern-multi-agent-c02]]
<!-- CLAIMS:END -->

## 实践记录

（暂无实践记录）
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1、确认 1

## 关联概念

- [[openclaw-agent-gateway]] — `implements` Orchestrator Pattern 是 OpenClaw 多 Agent 能力的核心实现方式
- [[agent-loop-architecture]] — `extends` 在单 Agent Loop 基础上扩展为多 Agent 协作

## 关联方法


## 来源

- [[Hermes-Agent与OpenClaw对比]] — Hermes Agent vs OpenClaw 深度技术对比文章

## 冲突与演进

- 2026-12-28：/revalidate——修订 1（Gateway 不参与编排：决策在 agent 确认；Gateway 执行可调用清单、并发与子 agent 上限、超时；编排者是 agent 会话不是 Node；上次 2026-11-07 待定）；摘要与适用条件同步

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 orchestrator-pattern-multi-agent `extends` openclaw-five-stage-gateway｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 ccd55d99
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 orchestrator-pattern-multi-agent `extends` agent-loop-architecture｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 ccd55d99
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜改回候选 orchestrator-pattern-multi-agent `contrasts` hermes-agent｜—｜改为候选 [[orchestrator-pattern-multi-agent]] `contrasts` [[hermes-agent]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 508ac6b9
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉候选 orchestrator-pattern-multi-agent `contrasts` hermes-agent｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 0cd13ef0
