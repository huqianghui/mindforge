---
title: "Agent Session Control Plane"
created: "2026-11-14"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - agent
  - agent-runtime
  - session
  - control-plane
  - harness
aliases:
  - "Agent 会话控制面"
  - "harness 的 harness"
  - "会话平面"
  - "agent runtime 会话层"
related:
  - "[[model-context-protocol]]"
  - "[[agent-runtime]]"
  - "[[agent-harness]]"
  - "[[agent-infra-three-layers]]"
  - "[[agent-sandbox]]"
  - "[[durable-execution]]"
  - "[[reconciliation-loop]]"
  - "[[actor-snapshot-scheduling]]"
  - "[[credential-out-of-sandbox]]"
  - "[[ai-gateway]]"
  - "[[relationship-based-access-control]]"
  - "[[harness-portability-spectrum]]"
  - "[[meta-harness]]"
---

# Agent Session Control Plane（Agent 会话控制面）

## 摘要

Agent 会话控制面是 agent runtime 里位于沙箱之外、负责驱动 harness 的那一层平台代码：领沙箱、把 harness 放进去、按轮投递消息、收集输出、续接上下文、checkpoint、暂停、恢复、回收。它驱动 harness 的方式就像 harness 驱动模型和工具，所以也叫"harness 的 harness"。调用的单位是**会话**而不是一次 API 请求：会话 ID 稳定，背后的沙箱可以被暂停、替换、从快照重建。

这一层是 Kubernetes / AKS 完全没有提供的部分。把 runtime 按执行、会话、治理三个平面拆开时，执行平面有 Kata 与 agent-sandbox / OpenSandbox，治理平面有 Workload Identity、Cilium、agentgateway、OpenFGA，会话平面一格原语都没有，会话键、收件箱、状态机、checkpoint 编排、回收与对账、多副本都要自己写。它在 [[agent-infra-three-layers]] 中对应 Runtime 层的"持久执行"与"调度与生命周期"两个子层，横跨 [[agent-sandbox]]（执行）与 [[credential-out-of-sandbox]]（治理）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[agent-session-control-plane-c01]] 调用的单位是会话、结果是流式产出且先在沙箱外落库、回收归会话层而不是沙箱 TTL——这是 agent 调用与普通 API 调用的三处根本差别（待验证 · active）
- [[agent-session-control-plane-c02]] 一轮对话的四条规矩——创建会话带幂等键、消息落盘后才 ACK 且同会话一次一轮、每轮按当前声明重新授权、先写"新状态 + 副作用意图"再由 runner 执行（待验证 · active）
- [[agent-session-control-plane-c03]] 控制面靠每个 harness 一个适配器驱动多种编码 CLI——拼命令行、解析输出成统一事件流、记住原生会话 ID；弹出确认即判本轮失败（待验证 · active）
- [[agent-session-control-plane-c04]] 控制通道只有一个方向——只有控制面持有沙箱生命周期 API 身份，沙箱只产出数据；需要另一个隔离环境只能走 agent 调 agent，由控制面代分配、只允许一跳、子会话不继承父权限（待验证 · active）
- [[agent-session-control-plane-c05]] 自己写一个最小控制面只需四块——会话 API、状态库、runner、一个 harness 适配器；难的是贯穿所有组件的"先落盘再执行、重启能接着做、结果不确定不盲目重放"（待验证 · active）
- [[agent-session-control-plane-c06]] 会话分 Ephemeral 与 Durable 两种——Ephemeral 靠沙箱 TTL 兜底防泄漏但到期后静默换空白沙箱；Durable 每轮 checkpoint、空闲暂停、保留期到才删，空闲阈值不宜短于几分钟（待验证 · active）
- [[agent-session-control-plane-c07]] 多副本控制面要分开管两件事——谁收消息交给会话队列，谁能写结果交给数据库 lease + fencing token；队列挡不住卡住又醒来的旧主接着写（可用 · active）
- [[agent-session-control-plane-c08]] 拿到会话锁却发现 lease 被占时不能 abandon——每次 abandon 消耗投递次数，lease 过期前消息就进死信、会话卡死；写入被拒要按原因分流（已验证 · active）
- [[agent-session-control-plane-c09]] fencing 挡住的是写入、挡不住执行——token 要一路带到真正产生副作用的出站网关，校验"Pod 绑定的是不是当前 token"（待验证 · active）
- [[agent-session-control-plane-c10]] 控制面和沙箱后端之间只约定一个 provider 接口——必选分配与执行一轮，可选 checkpoint / 暂停 / 恢复 / 重建 / 中止 / 改出站权限，每个操作带持久操作 ID 可重放；后端可换，harness 适配留在控制面（可用 · active）
- [[agent-session-control-plane-c11]] 用户调用的是应用定义而不是编码 CLI——平台把会话 API 同时包成 MCP 工具，因为沙箱里的 harness 本身是 MCP 客户端；参考实现不走 A2A（待验证 · outdated）
- [[agent-session-control-plane-c12]] 会话的数据模型全部要自己设计——会话绑定、消息与轮次、带序号的更新流、状态机与副作用三态、回收墓碑、渠道映射；消息层可以建在状态库里，也可以交给外部会话队列（可用 · active）
- [[agent-session-control-plane-c13]] harness 弹出的确认不转发到渠道——先分清是 harness 自带的交互提示（配置关掉）还是真缺能力（授能力后重跑），再用权限档位、计划阶段一次性审批、预检和带检查点的失败把权限问题挪到执行前（可用 · active）
- [[agent-session-control-plane-c14]] 要让每个副作用追溯到哪一轮，会话层得每轮生成一个 ID，带进模型请求元数据和出站请求头，两个网关都记下来——常驻实现的五类日志没有共同的会话或轮次 ID（可用 · active）
- [[agent-session-control-plane-c15]] 会话这一层没有任何现成组件提供——Kubernetes、AKS、社区项目都只到沙箱为止；双向对账、多副本单写者、快照仓库保留清理、整轮重发时的副作用语义目前没人提供（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-runtime-c02]] Runtime 内部再按三个平面拆——执行、会话、治理，外加横切的定义与发现；AKS 原生只覆盖执行与部分治理，会话平面一格都填不上（待验证 · active）
- [[agent-runtime-c06]] Hosted Agent 替你做的每一项，自建都有开源对应；多承担的是运维——控制面升级、节点容量与预热池、会话数据库、冷启动调优、身份映射、网关策略、按 agent 归集 trace（可用 · active）
- [[model-context-protocol-c03]] 在 agent runtime 里 MCP 有三个落点——编码 harness 本身是 MCP 客户端，所以平台把会话 API 包成 MCP 工具；网关聚合多个 server 时一个起不来会拖垮整个入口；沙箱暂停会断开 MCP 连接，要由控制面在恢复时重建（可用 · active）

**说明本页关联的 Claim**

- 本页 `constrains` [[foundry-agent-type-selection]]：[[agent-runtime-c06]]
- 本页 `part-of` [[agent-runtime]]：[[agent-runtime-c02]]、[[agent-runtime-c06]]
- 本页 `uses` [[agent-harness]]：[[agent-session-control-plane-c03]]、[[agent-session-control-plane-c05]]、[[agent-session-control-plane-c13]]
- 本页 `uses` [[model-context-protocol]]：[[agent-session-control-plane-c11]]、[[model-context-protocol-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-28：/revalidate——复核 1 条：退役 1（c11）
- 2026-12-28：/revalidate——复核 8 条：确认 7（c07 c09 改为实测经验类，c10 c12 c15 补 agent-sandbox / OpenSandbox 依据，c13 补 Codex approval_policy，c14 补 LiteLLM 日志规范）、待定 1（c11，参考实现非公开）
- 2026-11-18：复核 11-15 对系列 05 / 06 / 10 的修订（会话层分层架构与组件出处、自建八层技术栈），此前只部分进 wiki，补"会话层没有现成组件"一条；收入系列 13 的日志现状，补"按轮次 ID 追溯"一条。常驻实例一侧没有会话层，两种形态的取舍见 [[resident-vs-session-agent-runtime]]。

- 2026-11-16：/revalidate（漂移复核）——5 条确认、1 条修订：最小控制面一条原写"agent-sandbox / OpenSandbox 都有领取、执行、文件、快照 API"，按 03 修订后的正文改为 agent-sandbox 只有领取与暂停、执行守护进程要自己补。
- 2026-11-14：建页。候选 `agent-runtime-session-plane` 自 2026-11-09 harvest 提出，阈值"系列 05 成文"于 11-12 满足，11-13 系列 06 补齐多副本；用户裁决建页，slug 定为 `agent-session-control-plane`。同批次 `durable-execution`、`reconciliation-loop`、`actor-snapshot-scheduling`、`credential-out-of-sandbox` 四个 HOLD 解除并各自建页，本页只保留会话层自身的论断，故障语义、回收、快照、出站凭据分别归口。
- `fencing-token`、`agent-runtime-three-planes` 未单独建页（HOLD），前者作本页 Claim，后者作 [[agent-infra-three-layers]] Claim。
- 来源全部是同一系列对一个参考实现的阅读、部署与补充实验，单环境测量，数字（16 秒整轮、15/33 秒接管）只在该环境成立。
- 2026-11-15：本轮 /extract-knowledge 收入 AKS Agent Runtime 系列补充篇与 03 / 05 / 07 / 10 / 11 的改动：新增 provider 接口、应用定义与 MCP 工具面、会话数据模型与两种消息层、确认不转发渠道四条 Claim（最后一条为设计推论，0.6）。

## 关联概念

- [[model-context-protocol]] — `uses` 会话 API 包成 MCP 工具
- [[agent-runtime]] — `part-of` 会话平面：agent runtime 里最重的自研部分
- [[agent-harness]] — `uses` "harness 的 harness"：控制面经适配器驱动多种编码 CLI
- [[agent-infra-three-layers]] — `part-of` Runtime 层持久执行与调度生命周期两个子层的具体形态（会话平面）
- [[agent-sandbox]] — `uses` 执行平面由沙箱提供，控制面是唯一持有其生命周期 API 身份的调用方
- [[durable-execution]] — `uses` "先写意图再执行、结果不确定不重放"是控制面的贯穿规矩
- [[reconciliation-loop]] — `uses` 会话层从状态库往外回收，另需从外往里的对账器兜底
- [[actor-snapshot-scheduling]] — `uses` Durable 会话靠快照换出执行单元，会话 ID 不随 Pod 走
- [[credential-out-of-sandbox]] — `uses` 治理平面的出站网关是 fencing token 唯一能统一校验的位置
- [[harness-portability-spectrum]] — `uses` 一个控制面经适配器托管多种 harness，正是 harness 与 runtime 不绑死的实例（候选）
- [[meta-harness]] — `contrasts` 同称"harness 之外的一层"，meta-harness 是优化 harness 的离线外层搜索，本页是运行时驱动 harness 的平台层（候选）
- [[ai-gateway]] — `uses` 会话身份由控制面绑定，网关按 Pod → 会话 → 应用回查
- [[foundry-agent-type-selection]] — `constrains` 选 AKS 自建就要自己写并长期维护会话控制面，这笔成本约束了选型
- [[relationship-based-access-control]] — `uses` 控制器把应用定义、批准对象、资源声明投影成关系元组，每轮按当前关系重算权限

## 来源日记

- [[2026-11-09-周一]] — AKS Agent Runtime 系列 01 成文
- [[2026-11-10-周二]] — 系列 02、03 成文，参考实现 PoC 部署
- [[2026-11-12-周四]] — 系列 05 会话生命周期 PoC + 成文
- [[2026-11-13-周五]] — 系列 06~10 成文，06 三副本高可用实测
- [[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]] — 十步调用、三个平面、AKS 缺的会话层
- [[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]] — 四层归属、一轮八步、适配器、单向控制通道、最小控制面
- [[AKS-Agent-Runtime系列05：会话生命周期与回收]] — Ephemeral / Durable 两种会话
- [[AKS-Agent-Runtime系列06：会话管理与高可用]] — 会话队列 + lease / fencing、接管时长、abandon 坑
- [[AKS-Agent-Runtime系列00：导读]] — 系列术语与全景
- [[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]] — 应用定义与调用三层
- [[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]] — 五类日志与按轮次追溯的缺口

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 agent-session-control-plane `constrains` foundry-agent-type-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 84acf912
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 agent-session-control-plane `part-of` agent-infra-three-layers；批准关系 agent-session-control-plane `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 84acf912
- 2026-12-25 14:23｜人工（/edge-claims 确认）｜批准关系 [[agent-session-control-plane]] `uses` [[ai-gateway]]｜—｜批准关系 [[agent-session-control-plane]] `uses` [[ai-gateway]]：控制面经网关调模型与工具（2026-12-25 第三轮）｜校验 84acf912
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-session-control-plane `contrasts` meta-harness｜—｜改为候选 [[agent-session-control-plane]] `contrasts` [[meta-harness]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3b94c3bf
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-session-control-plane]] `uses` [[actor-snapshot-scheduling]]｜—｜批准关系 [[agent-session-control-plane]] `uses` [[actor-snapshot-scheduling]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3b94c3bf
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-session-control-plane]] `uses` [[agent-sandbox]]｜—｜批准关系 [[agent-session-control-plane]] `uses` [[agent-sandbox]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3b94c3bf
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-session-control-plane]] `uses` [[credential-out-of-sandbox]]｜—｜批准关系 [[agent-session-control-plane]] `uses` [[credential-out-of-sandbox]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3b94c3bf
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-session-control-plane]] `uses` [[durable-execution]]｜—｜批准关系 [[agent-session-control-plane]] `uses` [[durable-execution]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 3b94c3bf
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 agent-session-control-plane `uses` harness-portability-spectrum｜—｜改为候选 [[agent-session-control-plane]] `uses` [[harness-portability-spectrum]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 da0154a6
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[agent-session-control-plane]] `uses` [[reconciliation-loop]]｜—｜批准关系 [[agent-session-control-plane]] `uses` [[reconciliation-loop]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 da0154a6
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜新增关系 agent-session-control-plane `uses` relationship-based-access-control｜—｜批准关系 [[agent-session-control-plane]] `uses` [[relationship-based-access-control]]：用户裁决反向：原 relationship-based-access-control uses agent-session-control-plane（2026-12-28 /evolve-wiki 逐条确认）｜校验 62439d83
