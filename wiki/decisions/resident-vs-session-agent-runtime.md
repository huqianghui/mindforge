---
title: "Resident Instance vs Session Scheduling"
created: "2026-11-18"
updated: "2026-11-18"
tags:
  - wiki
  - decision
  - agent-runtime
  - aks
  - kubernetes
  - architecture-decision
aliases:
  - "常驻实例与会话调度"
  - "常驻 agent 与会话调度"
  - "resident agent vs session agent"
  - "agent runtime 两种形态"
decision_status: active
related_concepts:
  - "[[agent-runtime]]"
  - "[[agent-session-control-plane]]"
  - "[[agent-sandbox]]"
  - "[[actor-snapshot-scheduling]]"
  - "[[agent-memory-lifecycle]]"
  - "[[ai-gateway]]"
  - "[[credential-out-of-sandbox]]"
  - "[[relationship-based-access-control]]"
  - "[[entra-agent-id]]"
  - "[[foundry-agent-type-selection]]"
related_methods: []
---

# Resident Instance vs Session Scheduling（常驻实例与会话调度）

## 背景

在 AKS 上自建 agent runtime，有两种形态，两种都已做过初步实验：

- **会话调度**（系列 01~11 的参考实现）：控制面收到消息，按会话从预热池领一个 Kata 沙箱，跑完一轮做 checkpoint，空闲暂停，保留期到就回收。状态的单位是会话，沙箱只是借来的执行环境。实测覆盖了生命周期、快照恢复、三副本高可用、出站逐请求授权、模型接入、OBO 身份。
- **常驻实例**（系列 12、13 的常驻实现）：每个人一个 agent 实例，StatefulSet 单副本加 Kata，状态和私有记忆都在一块 100Gi 的 HOME 盘上，暂停就是缩到 0、盘保留；Portal 只写 CRD，operator 往 AKS 和 LiteLLM 两边单向投影。实测是 helm template 渲染加整套平台装进 AKS 逐项核对。

两种形态都把 harness 整个关进 Kata、凭据留在沙箱外、模型请求只走网关、企业资源令牌不进 Pod。分歧在三处：**状态跟着谁走、出站默认开还是默认关、记忆放在哪**。这一页把两者的取舍、选法，以及往下深入对比和找客户场景时该看什么，放在一起。

## 选项分析

### 选项 A：会话调度（状态跟着会话走）

- **优势**：空闲不占 VM，算力按用量付；沙箱随时可换，控制面能做多副本（lease + fencing，硬杀约 15 秒接管）；恢复时出站白名单按**当前**权限重新下发，撤销对暂停中的会话同样生效；调用方可以是人、渠道、定时任务或另一个 agent。
- **劣势**：每轮 checkpoint 两次 commit 各 30~40 秒，恢复约 10 秒且进程是新的；快照镜像要清理、会话库和沙箱要对账；会话控制面几乎全要自己写；会话删掉什么都不剩，没有按人归属的长期记忆，也没有给人用的原生界面。
- **适用条件**：多个调用方按次调用；任务是执行者型（推代码、改工单、调配置），需要逐请求授权；事件驱动、批量、夜间任务。

### 选项 B：常驻实例（状态跟着人走）

- **优势**：不需要 checkpoint，Pod 没了盘还在，恢复就是挂回盘；私有记忆和团队 Skills 天然有地方放；用户直接打开 harness 原生界面，加上 Terminal 和 Desktop 两个入口，人能随时接手；运维面相对简单（没有会话库、快照仓库、对账器）。
- **劣势**：算力按人常驻（主容器 4 vCPU + 桌面 0.5 vCPU / 人，一百人就是 450 vCPU 请求量），没有空闲自动休眠；单副本，只支持健康源冷迁移，不做故障切换；`Retain` 不等于备份；出站公网默认放行加黑名单，挡不住新的外传目的地；高风险动作没有审批点，月度预算是软上限，人不在时可能跑满一整晚。
- **适用条件**：agent 跟着一个固定的人，状态要跨周跨月；人数有限、岗位价值高（值班、核心开发）；以读为主的助手场景。

### 选项 C：混合形态——轻量常驻入口 + 会话执行池

- **优势**：常驻部分只负责"这个人是谁、以前定过什么、团队批准了哪些 skills"，不必一直占 4 vCPU；长任务、批量和事件触发的工作交给会话执行池，按会话领沙箱、做 checkpoint、受逐请求授权管控。
- **劣势**：中间两个接口目前两边都没有：执行池领任务时带上发起人身份和记忆的只读视图；任务结束只回写结论、不回写原始输出。
- **适用条件**：人多、大部分时间闲着，但又需要按人的长期上下文。常驻实现的路线图上已有 Run / Session 层和共享 agent 池，后者照字面看就是会话执行池，两条路线在往这里走。

## 决策结论

- **选择**：按三个问题依次判断，不预设一种形态。
  1. **agent 跟着谁？** 很多调用方按次调用 → 会话调度；跟着一个固定的人 → 往下问。
  2. **状态要活多久？** 一个任务内就够 → 会话调度的 Ephemeral 会话；要跨周、跨月记得这个人 → 往下问。
  3. **算力能不能按人常驻？** 人数有限、岗位价值高 → 常驻实例；人多且大部分时间闲着 → 混合形态。
- **两条不随形态变的底线**：要对企业资源做写操作，出站就得收成只剩网关一条路、按资源加动作逐请求授权；令牌永远不进沙箱。
- **理由**：两种形态各缺的那一块正好是对方已经有的——会话调度缺按人的记忆和入口，常驻实例缺空闲回收、多副本和逐请求授权。选择本质是"状态的单位"和"控制点的位置"，不是谁更先进。
- **放弃理由**：不把常驻实例当成会话调度的简化版（它省掉的快照与对账，换来的是按人常驻的算力和更弱的出站控制）；也不把会话调度当成常驻的上位替代（它没有长期记忆层，给人用的体验要另做）。
- **前提假设**：① 常驻实现的路线图（Run / Session 层、共享 agent 池）照计划推进，否则混合形态的接口要自己补；② Kata 节点的容量与价格不变——若按需 VM 冷启动显著变快或变便宜，会话调度的成本优势会被放大；③ 常驻侧的出站仍是黑名单模型——若它引入逐请求授权，第 2、3 问的分界要重画。

## 深入对比的指导

下一轮对比按下列维度做，每项都写明"怎么测、测到什么算结论"。前两次实验已经覆盖的打 ✅，其余是下一步要补的。

**状态与恢复**
- ✅ 恢复耗时与恢复后剩什么：会话调度 9.5~11.2 秒、进程是新的；常驻挂回盘即可。
- ☐ 常驻实例的 HOME 盘故障与节点故障：强制删 Pod、节点 NotReady 时 RWO 盘多久释放、旧挂载是否真的放手（对应系列 06 的"卡住又醒来的旧主"）。
- ☐ 备份与恢复演练：namespace 被删后数据能否找回，依赖 StorageClass 回收策略与快照方案。

**成本**
- ☐ 同一组用户、同一周负载下两种形态的 vCPU·小时：常驻按请求量常驻，会话按实际轮次与暂停阈值。给出盈亏平衡点——每人每天活跃多少小时以下，会话调度更便宜。
- ☐ 混合形态的常驻入口最小能压到多少（去掉桌面、换 headless 浏览器之后）。

**治理**
- ✅ 出站模型差异：常驻公网默认放行 + 黑名单（SNI，不解密），会话调度默认拒绝 + 逐请求授权。
- ☐ 常驻实例接入出站网关的代价：只把写操作收进网关时，读操作的公网放行还剩多少外传面。
- ☐ 高风险动作审批：两边都没有，补在哪一层（网关、会话层还是 harness 权限档位）。
- ☐ 容量配额：一个 Team 或一个人最多几个 Agent、总共占多少 Kata 容量，两边都没有上限。

**可观测与追溯**
- ✅ 常驻实现的五类日志（管理操作、Agent 输出、模型调用、出站连接、平台组件）没有共同的会话或轮次 ID，集群上实际只有模型调用一条线有数据。
- ☐ 按轮次 ID 端到端追溯：harness 或会话层每轮生成 ID，带进模型请求元数据和出站请求头，两个网关都记下来，验证一次副作用能否倒查到哪一轮。

**记忆**
- ✅ 常驻实现的私有记忆规则（先查再答、存结论不存原文、记忆不授予权限、从失败学习要过固定检查、私有记忆不外泄）。
- ☐ 混合形态下执行池拿到的记忆视图：只读、按任务裁剪、结论回写的格式与审核。

## 客户机会识别

客户场景不按"要不要 agent"分，而按上面三个问题的答案分。下面每一类写明识别信号、适合的形态，以及从实验里看到的、需要补的那一块——后者往往就是方案工作的切入点。

1. **按人配专属工程助手（值班、核心开发、架构师）**
   - 信号：希望 agent"记得我"、跨天推进、人下线后继续做；人数在几十人以内；要直接用现成 harness 的原生界面。
   - 形态：常驻实例。
   - 要补的：备份方案、出站外传审计、写操作进网关、按人的预算硬上限。
2. **多渠道调用的执行型 agent（工单处理、代码修复、配置变更、CI 触发）**
   - 信号：调用方是 Teams、定时任务、流水线或别的 agent；每次任务独立；动作要对企业资源做写操作，安全团队要求逐请求可批可撤。
   - 形态：会话调度。
   - 要补的：会话控制面（最重的自研）、对账器、快照仓库清理、审批点。
3. **人多但大多数时间闲着的全员助手**
   - 信号：几百人以上、单人日活跃时间短，但又希望按人保留偏好与历史。
   - 形态：混合形态。
   - 要补的：常驻入口的瘦身、执行池带身份与记忆视图的接口、结论回写。
4. **已经装了常驻平台、开始碰到治理问题**
   - 信号：两个控制台（Portal 与 LiteLLM）改配置互相覆盖；用量看不到；出了问题追不到是哪一轮；安全团队问"agent 夜里推了什么"。
   - 形态：不换形态，补治理。
   - 要补的：Portal 唯一写入口与只读用量页、日志接通（观测 chart、审计日志、Kata 节点采集）、轮次 ID、出站逐请求授权与审批。
5. **还在 Hosted 与自建之间犹豫**
   - 信号：能用自写 loop、沙箱规格在托管上限内、出站不需要逐请求批准。
   - 形态：先回到 [[foundry-agent-type-selection]]——满足这些条件时托管更省事，两种自建形态都不必上。

> 以上识别信号来自两次实验的结论推导，还没有拿真实客户场景逐条验证；用来引导需求访谈，不是现成的方案清单。

## 影响范围

- **受影响的概念**：[[agent-runtime]]（形态光谱与混合形态）、[[agent-session-control-plane]]（会话调度一侧的全部机制）、[[agent-sandbox]]（两种形态共用的 Kata 底线、常驻实例的入口）、[[agent-memory-lifecycle]]（常驻形态多出的记忆层）、[[ai-gateway]]（月度预算软上限、CRD 单向投影到 LiteLLM）、[[relationship-based-access-control]]（逐请求授权只在会话调度侧落地）。
- **受影响的方法**：暂无方法页。

## 验证状态

- **验证方式**：会话调度一侧有 AKS 上的 PoC 与实测数字（系列 03~09）；常驻一侧是 chart 渲染加整套平台装进 AKS 逐项核对（系列 12、13），没有做负载与故障实验。混合形态是判断，未实现。
- **当前状态**：部分验证。
- **验证证据**：两种形态的状态模型、出站模型、日志现状均为实测；成本盈亏平衡点、常驻故障行为、混合形态接口待"深入对比的指导"里打 ☐ 的各项补齐。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[resident-vs-session-agent-runtime-c01]] 两种形态的根本分歧是"状态跟着谁走"——常驻实例的状态就是一块 RWO HOME 盘，会话调度的状态是一串快照加状态库（可用 · active）
- [[resident-vs-session-agent-runtime-c02]] 出站的两种默认对应 agent 的两种用途——助手型公网默认放行加黑名单、风险在外传；执行者型默认拒绝加逐请求授权；要写企业资源就必须收进网关（待验证 · active）
- [[resident-vs-session-agent-runtime-c03]] 常驻实例的入口分三层且只对 owner 开放——Agent UI 对话、Terminal 直接操作环境、Desktop 看和接手浏览器；exec 被准入策略拒绝、Kata Pod 无法 port-forward，Terminal 是唯一正式 shell 入口（可用 · active）
- [[resident-vs-session-agent-runtime-c04]] 两种形态会走到同一个样子——轻量常驻入口加会话执行池；中间要补的接口是执行池带发起人身份与记忆只读视图、任务结束只回写结论（待验证 · active）
- [[resident-vs-session-agent-runtime-c05]] 管理员也作为一个 agent 运行，但权限由平台在 agent 之外收窄——没有 exec 例外、不能读写 Secret、改不了自己的登录元数据，针对它的准入 webhook 都是 fail-closed（可用 · active）
<!-- CLAIMS:END -->

## 关联概念

- [[agent-runtime]] — `belongs-to` 自建 agent runtime 的形态选择
- [[agent-session-control-plane]] — `uses` 选项 A 的会话平面全部机制
- [[actor-snapshot-scheduling]] — `uses` 会话调度靠快照换出执行单元，常驻实例不需要这一层
- [[agent-sandbox]] — `uses` 两种形态共用的 Kata 隔离与沙箱底线
- [[agent-memory-lifecycle]] — `uses` 常驻形态多出的私有记忆层与"记忆不授予权限"
- [[ai-gateway]] — `uses` 两种形态的模型请求都只走网关；常驻侧是 LiteLLM，月度预算是软上限
- [[entra-agent-id]] — `uses` 常驻实现的有效权限包含 Agent ID 授权上限，代表用户 OBO 需要管理员同意
- [[foundry-agent-type-selection]] — `extends` 先决定托管还是自建，自建之后再在本页选形态

## 关联方法

- 暂无

## 来源

- [[2026-11-16-周一]] — 系列 12 成文
- [[2026-11-17-周二]] — 系列 13 成文，补三个入口
- [[AKS-Agent-Runtime系列12：常驻实例与会话调度]] — 两种形态对照、chart 渲染与 AKS 核对、出站两种假设、记忆规则、三问决策与混合形态
- [[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]] — 三个入口、日志与治理缺口
- [[AKS-Agent-Runtime系列05：会话生命周期与回收]] / [[AKS-Agent-Runtime系列06：会话管理与高可用]] — 会话调度一侧的恢复与接管数字
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] — 默认拒绝加逐请求授权

## 冲突与演进

- 2026-12-28：/revalidate——复核 4 条：确认 3（c01 c02 c05）、修订 1（c03）

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 resident-vs-session-agent-runtime `constrains` credential-out-of-sandbox；去掉关系 resident-vs-session-agent-runtime `constrains` relationship-based-access-control｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 629ee4ff
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 resident-vs-session-agent-runtime `extends` foundry-agent-type-selection；批准关系 resident-vs-session-agent-runtime `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 629ee4ff
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜新增关系 resident-vs-session-agent-runtime `belongs-to` agent-runtime；去掉关系 resident-vs-session-agent-runtime `part-of` agent-runtime｜—｜决策归属改用 belongs-to：决策不是概念的组成部分，单独成一种不传递的关系（用户裁决 2026-12-23）｜校验 ac4ec9f3
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[actor-snapshot-scheduling]]｜—｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[actor-snapshot-scheduling]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ac4ec9f3
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[agent-memory-lifecycle]]｜—｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[agent-memory-lifecycle]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ac4ec9f3
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[agent-sandbox]]｜—｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[agent-sandbox]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ac4ec9f3
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[agent-session-control-plane]]｜—｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[agent-session-control-plane]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ac4ec9f3
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[ai-gateway]]｜—｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[ai-gateway]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ac4ec9f3
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[entra-agent-id]]｜—｜批准关系 [[resident-vs-session-agent-runtime]] `uses` [[entra-agent-id]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 ac4ec9f3
