---
title: "Foundry Agent 选型：Prompt / Prompt + Copilot harness / Hosted"
created: "2026-07-21"
updated: "2027-01-02"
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

- **优势**：零运维，Foundry 负责 Runtime；治理最全——Prompt Shield / Content Filter 等内容层防护默认带上；与 Voice Live 挂载（`agent_id` 绑定）是官方支持路径（Hosted Agent 现在也有官方路径，见 foundry-agent-service-c04）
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

- **受影响的概念**：[[voice-live-agent]]——Voice Live 与两类 Agent 的接法不同（Hosted 现可经 Responses / Invocations 直连）
- **受影响的方法**：（暂无）

## 验证状态

- **验证方式**：官方文档核对 + 实际项目选型验证
- **当前状态**：文档验证（基于官方文档与产品页逐条核对），自身项目实践待补充
- **验证证据**：[[Foundry-Agent三种形态对比与选型]]

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[foundry-agent-type-selection-c01]] 选型主线唯一——是否需要自己控制 Agent Runtime（待验证 · active）
- [[foundry-agent-type-selection-c02]] 治理分层——身份层同源，分水岭在内容层：Prompt Agent 默认带内容防护，Hosted 要显式配置（可用 · active）
- [[foundry-agent-type-selection-c03]] Voice Live 与两类 Agent 的接法不同——Prompt Agent 按 agent 绑定（语音在外），Hosted Agent 可经 Responses / Invocations 协议直连，也可用 invocations_ws 把语音放进容器（可用 · active）
- [[foundry-agent-type-selection-c04]] Hosted Agent 有一组不可忽视的硬约束（可用 · active）
- [[foundry-agent-type-selection-c05]] Skill 支持是 Runtime 归属主线的新证据——Prompt Agent 文档级矛盾，根因是 harness 控制权（可用 · active）
- [[foundry-agent-type-selection-c06]] 成本模型——调用侧计费两类相同，container compute 买的是"改 harness 的权力"（可用 · active）
- [[foundry-agent-type-selection-c07]] Workflow Agent 定于 2026-12-01 退役、已移出官方类型，官方类型收窄为 Prompt/Hosted 二元，编排责任下沉到 Hosted 内 harness + A2A + Skills（可用 · active）
- [[foundry-agent-type-selection-c08]] Hosted Agent 运行时经济学——Session/Conversation 双 ID 生命周期脱节、per-session 计费无摊薄、冷启动无 benchmark（可用 · active）
- [[foundry-agent-type-selection-c09]] 反向判据：何时不该挂 Agent——"应用开轮 + 现成文本逐字读"下 Agent 价值为零且 Agent 模式是负资产（待验证 · active）
- [[foundry-agent-type-selection-c10]] Hosted Agent 已经是"framework 自选、runtime 托管"——客户说"不想只有 Hosted Agent"，本质是想把 runtime 这一半也换成自己的（可用 · active）
- [[foundry-agent-type-selection-c11]] 按"loop 归谁"分三类 agent——B 类（基于现成编码 harness）在作者眼里像 A、在运行时眼里像 C；真正的成本分界在 A 与 B 之间，Foundry 的 Prompt ≈ A、Hosted ≈ C，B 没有直接对应（待验证 · active）
- [[foundry-agent-type-selection-c12]] 在 AKS 上自建 agent runtime 的理由只剩三类，前提是团队愿意长期维护控制面；A、C 类放 Foundry、只把 B 类放 AKS 的混合布局可共用同一租户与 agent 身份（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-infra-three-layers-c01]] Hosted Agent 是托管的 Runtime、Agent 365 是 Platform 控制面——两者不在同一层，自建 runtime 与 Agent 365 不冲突（待验证 · active）
- [[agent-platform-c01]] 微软的三种托管 agent platform 打包的层数不同——Copilot Studio 三层全包、Foundry 的 Prompt Agent 全包而 Hosted Agent 只托管 runtime、Copilot Managed Runtime 托管的是应用而不是 agent；Agent 365 只做狭义 platform（待验证 · active）
- [[agent-runtime-c06]] Hosted Agent 替你做的每一项，自建都有开源对应；多承担的是运维——控制面升级、节点容量与预热池、会话数据库、冷启动调优、身份映射、网关策略、按 agent 归集 trace（可用 · active）
- [[entra-agent-id-c14]] 微软自己的产品用法不同——Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint 与默认实例身份，hosted agent 发布成 Autopilot 时一个 blueprint 才真正雇用多个实例身份（可用 · active）
- [[foundry-agent-service-c01]] Foundry 的产品差异在"运行时归谁"——Prompt Agent 是 Foundry 帮你运行，Hosted Agent 是你运行、Foundry 托管；Workflow Agent 已移出官方类型（定于 2026-12-01 退役）（可用 · active）
- [[foundry-agent-service-c04]] Foundry 与另外两个支柱的硬约束集中在接缝上——Voice Live 对 Prompt 与 Hosted 两类 agent 接法不同，Copilot Studio 调 Foundry agent 要经 connected agent 且须开 Activity 协议，治理在 Entra Agent ID 与 Agent 365 汇合（可用 · active）

**说明本页关联的 Claim**

- [[agent-infra-three-layers]] `grounds` 本页：[[agent-infra-three-layers-c01]]
- [[agent-runtime]] `grounds` 本页：[[foundry-agent-type-selection-c01]]、[[foundry-agent-type-selection-c08]]、[[foundry-agent-type-selection-c12]]
- [[agent-session-control-plane]] `constrains` 本页：[[agent-runtime-c06]]
- [[copilot-studio]] `contrasts` 本页：[[foundry-agent-service-c04]]
- [[entra-agent-id]] `grounds` 本页：[[entra-agent-id-c14]]
- [[foundry-agent-service]] `constrains` 本页：[[foundry-agent-service-c01]]
- 本页 `belongs-to` [[agent-platform]]：[[agent-platform-c01]]
- 本页 `uses` [[a2a-protocol]]：[[foundry-agent-type-selection-c07]]
- [[voice-live-agent]] `grounds` 本页：[[foundry-agent-type-selection-c03]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2027-01-02：Loop⑥ 知识复核——复核 1 条：确认 1（c10，Hosted agents 官方页仍是任意框架打镜像、平台托管每会话 VM 级沙箱与身份端点）
- 2026-12-28：/revalidate——冲突检测裁决：c03"组合方向相反"含义修订为"接法不同"，影响概念行与 Prompt Agent 优势行同步；结论不变
- 2026-12-28：/revalidate——复核 2 条：修订 2（c07 c09）
- 2026-11-24：/revalidate 写回 11-22 loop-revalidate 提议（用户裁决）："治理分层"一条修订——Hosted 可选配 `rai_config` 平台 guardrail，分水岭改为"Prompt 默认带、Hosted 需显式配置"；选项 B 劣势、放弃理由同步改。

- **2026-08-30**：注入 08-20 文档修订的三组 Hosted 运行时经济学硬约束（双 ID 生命周期/per-session 计费/冷启动无 benchmark），"Hosted 硬约束表"证据面扩充。
- **2026-08-16**：源文章《Foundry Agent 全面对比》2026-07-31 修订确认 Workflow Agent 于 2026-12-01 退役，官方类型收窄为 Prompt/Hosted 二元（姊妹篇《Foundry Toolbox与Skills深度解析》同日确认）。本决策页据此修订：① 选项 C 标注 `superseded`；② 选型框架主线由三选一改为二元；③ 新增 Claim 记录退役事件与编排责任下沉路径（Hosted 内 harness/Agent Framework + A2A + Skills）；④ `decision_status` 保持 `active`（决策主线本身未被推翻，仅选项集收窄）。

- **2026-11-07**：更正时态——Workflow Agent 是"定于 2026-12-01 退役"，不是"已于"（写作时尚未到期）；官方类型收窄为 Prompt / Hosted 的结论不变。

- 2026-11-07：/revalidate 复核——确认 1（+0.1）、修订 4、待定 2

- **2026-11-07**（/detect-conflict 裁决）：标题、背景、选择与前提假设同步到 /revalidate 修订后的三档框架；选项 B 改为 GA；选项 C 注释时态改为"定于"；硬约束中的 idle 断连与 session 回收超时区分开。
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1
- **2026-11-14**：AKS Agent Runtime 系列 07/10 注入。harvest 提出的"AKS 自建 vs Hosted Agents"决策候选按用户裁决**并入本页**、不另起决策页：决策结论补"Foundry 之外再加一档 AKS 自建"的判断顺序，新增 A/B/C 分类与自建三类理由两条 Claim。`decision_status` 保持 `active`。

## 关联概念

- [[agent-platform]] — `belongs-to` 在 Foundry 这个托管 agent platform 上的类型选择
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

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜去掉关系 foundry-agent-type-selection `constrains` agent-session-control-plane｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 9a44a37d
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 foundry-agent-type-selection `part-of` agent-platform｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 9a44a37d
- 2026-12-23 23:06｜人工（用户裁决，Claude Code 执行）｜新增关系 foundry-agent-type-selection `belongs-to` agent-platform；去掉关系 foundry-agent-type-selection `part-of` agent-platform｜—｜决策归属改用 belongs-to：决策不是概念的组成部分，单独成一种不传递的关系（用户裁决 2026-12-23）｜校验 48cb485f
- 2026-12-25 14:33｜人工（/edge-claims 确认）｜批准关系 [[foundry-agent-type-selection]] `contrasts` [[copilot-studio-harness-selection]]｜—｜批准关系 [[foundry-agent-type-selection]] `contrasts` [[copilot-studio-harness-selection]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 48cb485f
- 2026-12-28 19:25｜人工（/evolve-wiki 边裁决）｜去掉关系 foundry-agent-type-selection `contrasts` copilot-studio；去掉关系 foundry-agent-type-selection `contrasts` copilot-studio-harness-selection｜—｜关联清理：contrasts 只留一侧、镜像边去重、凭据外置改 implements、过时说明与 produces 类型修正｜校验 167f639d
