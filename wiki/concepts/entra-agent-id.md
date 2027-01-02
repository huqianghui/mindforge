---
title: "Entra Agent ID（双层身份模型）"
created: "2026-08-03"
updated: "2027-01-02"
tags:
  - wiki
  - concept
  - azure
  - identity
  - agent
  - security
aliases:
  - "Microsoft Entra Agent ID"
  - "Agent Blueprint"
  - "Agent Identity"
related:
  - "[[agent-platform]]"
  - "[[agent-runtime]]"
  - "[[foundry-agent-type-selection]]"
  - "[[azure-copilot-ecosystem]]"
---

# Entra Agent ID（双层身份模型）

## 摘要

Microsoft Entra Agent ID 是微软为 AI Agent 设计的身份治理体系，核心是**认证与授权分离的双层模型**：Agent Blueprint（模板 + 凭据持有者）负责"证明是谁来申请身份"（Authentication），Agent Identity（特殊 service principal）代表"最终是谁在访问资源"（Authorization + Audit）。凭据集中在少数 Blueprint 上、权限和审计分散到每个 Agent Identity 上，从而在支撑成千上万 Agent 的同时把 secret 数量压到最少。

与传统 App Registration / Service Principal 的 1:1 模型不同，Blueprint 与 Agent Identity 是 1:N 工厂模型（类比 Kubernetes Deployment/Pod）——本质是把 AI Agent 当作一种新的 **Workload Identity** 来治理，而不是一种新的 App。注意 1:N 是对象模型上限（单 Blueprint ≤250 identity），Foundry 实测中 blueprint:identity 为 1:1 成对创建，"N"兑现在共享身份复用与多租户分发。当前 agent 对象模型下，创建 agent 即建专属 blueprint 与身份（2026-11-24 按官方文档修订，原"publish 才建"属旧模型）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[entra-agent-id-c01]] Agent Blueprint 承担四职责——模板、凭据持有者、容器、创建入口（可用 · active）
- [[entra-agent-id-c02]] Agent Identity 是无自有凭据的特殊 service principal——FIC-only 认证、始终单租户（适用范围：multi-instance 模式）（可用 · active）
- [[entra-agent-id-c03]] 完整 Token 流程三阶段——认证走 Blueprint，中间有代表资格检查，资源授权基于 Agent Identity（可用 · active）
- [[entra-agent-id-c04]] 1:N 工厂模型的六层设计动机——本质是大规模 Agent 的 Workload Identity 治理，不是新 App（待验证 · active）
- [[entra-agent-id-c05]] Foundry 身份创建时序——当前对象模型下创建 agent 即建专属 blueprint 与身份；共享项目身份只留给旧模型的 agent，发布后 RBAC 不继承（可用 · active）
- [[entra-agent-id-c06]] 创建即建专属 blueprint——文档已跟上实测（已验证 · active）
- [[entra-agent-id-c07]] Blueprint Authentication 属 Entra OAuth 层，与 Azure RBAC 是两套授权体系（可用 · active）
- [[entra-agent-id-c08]] agent 身份的另一种实现——Agent Substrate 给每个 actor 一张短期 SPIFFE 证书、身份由运行时投射而非从环境变量读（可用 · active）
- [[entra-agent-id-c09]] 下游看到的身份有三种——平台身份、OBO 代表用户、Agent ID 每个 agent 各自的身份；真实平台三种同时存在，每个资源声明自己用哪一种（已验证 · active）
- [[entra-agent-id-c10]] Entra 会给租户里任何应用签发以你的 API 为 audience 的 app-only 令牌——未分配任何角色也照样签发，只校验 aud 的 API 谁都能调，必须同时看 scp 或 roles（已验证 · active）
- [[entra-agent-id-c11]] OBO 换出的令牌不比用户令牌活得久；用户令牌过期后旧令牌不能再做 OBO，只能靠 OBO 时拿到的 refresh token 续——refresh token 成了控制面里最敏感的数据（已验证 · active）
- [[entra-agent-id-c12]] Agent ID 两步换令牌在 AKS 上用联合凭据跑通、无 secret；agent identity 代表用户的 OBO 卡在同意（AADSTS65001）——技术链路无障碍，卡的是授权治理（已验证 · active）
- [[entra-agent-id-c13]] blueprint 与 tenant 有两个互相独立的维度——能用在哪些 tenant（single / multitenant），以及每个 tenant 里派生几个 Agent ID（single / multi-instance）；instance 指身份实例，不是运行副本（可用 · active）
- [[entra-agent-id-c14]] 微软自己的产品用法不同——Copilot Studio 用一个微软发布的全局 blueprint 派生所有 agent，Foundry 给每个 prompt agent 和 hosted agent 配独立 blueprint 与默认实例身份，hosted agent 发布成 Autopilot 时一个 blueprint 才真正雇用多个实例身份（可用 · active）
- [[entra-agent-id-c15]] blueprint 按信任边界拆，换版本、加工具都不换；身份、用户委托、业务审批是三层，不能混（待验证 · active）
- [[entra-agent-id-c16]] Agent 365 SDK 不绑定 Copilot Studio，跑在 AWS、用 LangGraph 写的 agent 也能接——但遥测要求租户里至少一个用户有 E7 或 Agent 365 许可，否则被静默丢弃、请求照样返回 200（可用 · active）
- [[entra-agent-id-c17]] 开源有 agent 身份的积木，缺的是"agent 作为目录一等对象"的生命周期治理——能回答这个 agent 是谁、替谁做事，回答不了谁对它负责、何时退役、风险多高（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[foundry-agent-service-c06]] Hosted Agents 已包了自建 agent runtime 里最费劲的几块——每会话 VM 沙箱、空闲释放与带状态恢复、会话与对话分开、部署即建 agent identity、按用户隔离会话（可用 · active）
- [[workload-identity-c02]] SPIFFE / SPIRE 是 agent 工作负载身份的主流底座之一——微软的 Agent Grid、Google 的 Agent Gateway、开源自建方案都用它标识 agent，AWS 走自有身份目录（可用 · active）

**说明本页关联的 Claim**

- [[copilot-studio]] `uses` 本页：[[entra-agent-id-c14]]
- 本页 `grounds` [[foundry-agent-type-selection]]：[[entra-agent-id-c14]]
- 本页 `is-a` [[workload-identity]]：[[entra-agent-id-c04]]、[[entra-agent-id-c08]]、[[workload-identity-c02]]
- [[foundry-agent-service]] `uses` 本页：[[foundry-agent-service-c06]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2027-01-02：Loop⑥ 知识复核——复核 1 条：确认 1（c08，Substrate 身份文档已移到 docs/security/，1h SPIFFE 证书、egress 注入 actor JWT、入站白名单缺口仍成立）
- 2026-12-28：/revalidate——复核 1 条：修订 1（c13）
- 2026-11-29：/extract-knowledge 收入系列 05、07——新增实例模式两维度、微软产品用法、三层不混、Agent 365 SDK 前提、开源身份积木五条；第 2 条 Claim（无自有凭据、FIC-only）补"适用于 multi-instance"的范围，不改结论。

- 2026-11-24：/revalidate 写回 11-22 loop-revalidate 提议（用户裁决）："实测偏差"一条修订为"文档已跟上实测"，同页"publish 建专属对"的创建时序一并改为现行结论，旧时序保留作历史；摘要补一句。

- 2026-07-19：《Foundry Agent 全面对比》首次引入（身份层三类 Agent 同源：blueprint + per-agent service principal），当时单源 HOLD 不建页，论断收入 [[foundry-agent-type-selection]] 治理分层 Claim。
- 2026-08-03：身份治理专文成文（基于 Microsoft Learn 官方文档核对），达到复核阈值（第 2 篇独立深度来源），用户裁决解除 HOLD 建页。
- 2026-08-04：Foundry 实测（Sweden Central 项目）发现 portal New agent 创建即建专属 blueprint 对，与官方文档"publish 才建"冲突——新增实测偏差 Claim；1:N 工厂模型 Claim 加限定（Foundry 实践 1:1 成对，N 兑现在共享复用/多租户分发）；新增创建时序 Claim；专文同步补第六节"Foundry 实操"。

- 2026-11-07：/revalidate 复核——确认 5（其中 1 条 +0.1）、修订 1、待定 1
- 2026-11-07：/revalidate 全库复核（证据分类）——待定 1
- 2026-11-14：AKS Agent Runtime 系列 09 注入四条实测（三种下游身份、app-only 只验 aud 的坑、OBO 过期与 refresh token、Agent ID 两步换令牌与代表用户卡在同意），"Token 流程三阶段"获实测佐证 0.8 → 0.85。`on-behalf-of-delegation` 作为原子概念暂不单独建页（HOLD）。

## 关联概念

- [[agent-platform]] — `part-of` agent platform 的身份一环
- [[foundry-agent-type-selection]] — `grounds` 双层身份模型是该决策"身份层三者同源、治理分水岭在内容层"论断的身份层机制依据
- [[microsoft-ai-ecosystem]] — `part-of` 微软 AI 生态的 agent 身份治理底座
- [[microsoft-ai-pillars-selection]] — `constrains` 治理面在 Entra Agent ID 与 Agent 365 汇合，三支柱组合方案的身份要按它设计
- [[workload-identity]] — `is-a` agent 是一种新形态的工作负载，Agent ID 是它的工作负载身份

## 来源日记

- [[Agent基础设施系列07：Blueprint与Agent-Identity的实例模式]] — blueprint 两维度、实例模式、微软产品用法、三层不混、自建 fleet
- [[2026-08-03-周一]] — 阅读 Foundry Agent Service 文档中 "Blueprint authentication" 一句引发的双层模型梳理，经 ChatGPT 讨论 + Microsoft Learn 官方文档核对成文
- [[Agent基础设施系列03：kagent与Agent-Substrate]] — Substrate 的 per-actor SPIFFE 身份与环境变量冻结坑（2026-11-02）
- [[2026-11-13-周五]] / [[AKS-Agent-Runtime系列09：Agent以谁的身份行事]] — OBO / app-only / Agent ID 在 AKS 上的实测

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 entra-agent-id `constrains` microsoft-ai-pillars-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 d330c57d
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜新增关系 entra-agent-id `part-of` microsoft-ai-ecosystem；去掉关系 entra-agent-id `part-of` azure-copilot-ecosystem｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c0331801
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 entra-agent-id `part-of` agent-platform｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c0331801
- 2026-12-25 13:39｜人工（/edge-claims 确认）｜新增关系 entra-agent-id `is-a` workload-identity｜—｜新增关系 [[entra-agent-id]] `is-a` [[workload-identity]]：用户 2026-12-25 确认；由 workload-identity-c02 支撑（SPIFFE 是 agent 工作负载身份的底座）｜校验 fa41aa13
