---
title: "Relationship-Based Access Control"
created: "2026-11-15"
updated: "2026-11-16"
tags:
  - wiki
  - concept
  - authorization
  - rebac
  - agent-runtime
aliases:
  - "ReBAC"
  - "关系型授权"
  - "permission-intersection"
  - "三方交集"
related:
  - "[[agent-runtime]]"
  - "[[agent-platform]]"
  - "[[credential-out-of-sandbox]]"
  - "[[ai-gateway]]"
  - "[[agent-sandbox]]"
  - "[[agent-session-control-plane]]"
---

# Relationship-Based Access Control（关系型授权，ReBAC）

## 摘要

关系型授权回答的问题永远是同一种形式：某个主体和某个对象之间，某个关系成不成立。授权数据存成关系元组 `(user, relation, object)`，授权模型定义类型、关系以及关系之间怎么推导（并且、或者、从另一个对象继承），查询时现算。思路来自 Google 的 Zanzibar 论文，开源实现有 OpenFGA、SpiceDB。

它在 agent runtime 里重要，是因为 agent 的有效权限天然是**多方关系**：应用申请了什么、资源 owner 批准了什么、平台发布了什么，三份声明由不同的人写、互不知道对方，权限是三者同时成立时算出来的。Kubernetes RBAC 只认集群 API 的主体和动词，写不出这种跨来源的"并且"；策略引擎能写，但要把三份数据推给它，也没有原生的反查。网关每个请求调一次 Check，决策点负责把请求翻译成这道题（见 [[credential-out-of-sandbox]]、[[ai-gateway]]）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[relationship-based-access-control-c01]] 有效权限是三份声明的交集——应用申请 ∧ 资源 owner 批准 ∧ 平台发布，由控制器各自投影成一条关系元组，没有人直接写"有权限"（待验证 · active）
- [[relationship-based-access-control-c02]] 和 RBAC、策略引擎的分工——RBAC 管集群 API，策略引擎擅长条件组合，关系型擅长归属、共享与多方关系，并原生支持反查（待验证 · active）
- [[relationship-based-access-control-c03]] 默认强一致，打开查询缓存就变成最终一致——撤销后最长一个 TTL 内仍放行；授权路径上不开，或查询带 HIGHER_CONSISTENCY（已验证 · active）
- [[relationship-based-access-control-c04]] 条件把过期时间、模型白名单写进批准里——但缺条件参数时返回错误而不是 false，调用方必须把错误当拒绝（已验证 · active）
- [[relationship-based-access-control-c05]] 授权模型不可变、按 ID 引用——升级顺序必须是先写新模型、读方切新 ID、再写新形状的元组；重复写元组会报错（已验证 · active）
- [[relationship-based-access-control-c06]] 关系判断本身不是瓶颈——Check 亚毫秒到毫秒级，整次授权的大头在把请求翻译成关系问题的身份核实（已验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[agent-protocol-stack-c03]] 四个协议都只管连接与格式、不管授权——A2A 卡片只写怎么认证、A2UI 回传的数据不可信、MCP 工具要在网关上按工具授权；"能连上""能看到""能渲染"都不等于"能做"（待验证 · active）

**说明本页关联的 Claim**

- [[agent-protocol-stack]] `constrains` 本页：[[agent-protocol-stack-c03]]
- 本页 `constrains` [[agent-sandbox]]：[[relationship-based-access-control-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-11-14：`permission-intersection` 以 HOLD 形式作 [[agent-sandbox]] Claim 收入（0.75），复核阈值为"另一篇文章讲 ReBAC / 多方批准的授权模型"。
- 2026-11-15：《系列 04 补充：OpenFGA 与关系型授权》专文讲 ReBAC 并本机实测，阈值命中，建为原子概念页；三方交集作本页首条 Claim（0.75 → 0.85），[[agent-sandbox]] 原 Claim 保留并指向本页。
- 产品名（OpenFGA、SpiceDB、OPA、Zanzibar）不建页，只作 Claim 证据。
- 2026-12-21：重复 Claim agent-sandbox-c14 并入 [[relationship-based-access-control-c01]] 后删除

## 关联概念

- [[agent-runtime]] — `part-of` agent runtime 治理平面的逐请求授权
- [[agent-platform]] — `uses` agent 调 agent 的批准与调用授权（候选）
- [[agent-sandbox]] — `constrains` 沙箱能对外做什么，以三方交集为准
- [[resident-vs-session-agent-runtime]] — `constrains` 要写企业资源时，无论哪种形态出站都要逐请求授权

## 来源日记

- [[AKS-Agent-Runtime系列04补充：OpenFGA与关系型授权]] — 概念、模型、本机实测（交集、缓存与撤销、条件、模型版本、延迟）
- [[AKS-Agent-Runtime系列04：出站治理与逐请求授权]] — 三方交集与撤销的集群实测
- [[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]] — RBAC 为什么表达不了三方交集

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 relationship-based-access-control `constrains` resident-vs-session-agent-runtime｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 e0f56a41
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 relationship-based-access-control `part-of` agent-runtime｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 e0f56a41
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 relationship-based-access-control `uses` agent-platform｜—｜改为候选 [[relationship-based-access-control]] `uses` [[agent-platform]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 73fbdcad
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜改回候选 relationship-based-access-control `uses` agent-session-control-plane｜—｜改为候选 [[relationship-based-access-control]] `uses` [[agent-session-control-plane]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 1fdc8da1
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜去掉候选 relationship-based-access-control `uses` agent-session-control-plane｜—｜退役 [[relationship-based-access-control]] `uses` [[agent-session-control-plane]]：方向反了，改为 agent-session-control-plane uses relationship-based-access-control（2026-12-28 /evolve-wiki 逐条确认）｜校验 1cb9c93c
