---
title: "Microsoft IQ"
created: "2026-12-23"
updated: "2026-12-23"
tags:
  - wiki
  - concept
  - azure
  - microsoft-iq
aliases:
  - "Microsoft IQ"
  - "微软 IQ"
related:
  - "[[fabric-iq]]"
  - "[[microsoft-ai-ecosystem]]"
  - "[[context-engineering]]"
---

# Microsoft IQ

## 摘要

Microsoft IQ 是微软给 agent 供上下文的一层，官方的说法是"enterprise intelligence layer of the Microsoft stack"。它分四块，各管一类上下文：Work IQ 管人怎么工作（邮件、会议、文档里的协作信号），[[fabric-iq]] 管业务实体与数据（本体加语义模型，绑定 OneLake 里的数据），Foundry IQ 管组织的制度与权威文档（检索与合成），Web IQ 管外部网页上的新信息。一个 agent 可以同时从四块取上下文，按现有权限只给用户能看的部分。

它不是 RAG 的一种：四块里只有 Foundry IQ 偏检索，Fabric IQ 讲的是业务语义，Work IQ 讲的是协作信号。更准确的位置是 [[context-engineering]] 在微软产品里的一个实现——把"给 agent 看什么"做成了按来源划分、带权限的现成服务。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[microsoft-iq-c01]] Microsoft IQ 是给 agent 供上下文的一层，分四块——Work IQ 管人怎么工作、Fabric IQ 管业务实体与数据、Foundry IQ 管制度与权威文档、Web IQ 管外部信息（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[rag-architecture-comparison-c02]] Fabric IQ 与 Foundry IQ 互补（可用 · active）

**说明本页关联的 Claim**

- [[fabric-iq]] `part-of` 本页：[[microsoft-iq-c01]]、[[rag-architecture-comparison-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-12-23：建页。此前 [[fabric-iq]] 以"组成"连在 RAG 架构下面，用户指出不准确：Fabric IQ 是 Microsoft IQ 这层 agent 上下文的一部分，不是 RAG 的组成部分。按官方文档另建本节点，Fabric IQ 改归这里。

## 关联概念

- [[microsoft-ai-ecosystem]] — `part-of` 微软 AI 生态里给 agent 供上下文的那一层
- [[context-engineering]] — `implements` 把"给 agent 看什么"做成按来源划分、带权限的现成服务

## 来源日记

- [[qmd与Foundry-IQ的RAG能力对比]] — Foundry IQ 的检索能力与 Fabric IQ 定义含义的分工
- [[Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答]] — Work IQ 作为 managed app 里取用 M365 上下文的入口

## 修改记录

- 2026-12-23 22:26｜人工（用户裁决，Claude Code 执行）｜建页；新增关系 microsoft-iq `implements` context-engineering；新增关系 microsoft-iq `part-of` microsoft-ai-ecosystem｜—｜按用户裁决建页：Microsoft IQ 是 agent 的上下文层（官方 Fabric IQ 概览页），Fabric IQ 归入这里｜校验 841e6386
