---
title: "Hybrid 线性注意力架构（Hybrid Linear-Attention Architecture）"
created: "2026-06-29"
updated: "2026-11-16"
tags:
  - wiki
  - concept
  - inference
  - architecture
  - transformer
  - mamba
  - hybrid-attention
aliases:
  - "Hybrid Attention"
  - "Hybrid 架构"
  - "Hybrid Linear-Attention Architecture"
  - "线性注意力+全注意力混合"
  - "Gated DeltaNet"
related:
  - "[[llm-serving]]"
  - "[[cascaded-pipeline]]"
  - "[[prefix-caching]]"
---

# Hybrid 线性注意力架构（Hybrid Linear-Attention Architecture）

## 摘要

Hybrid 线性注意力架构是 2025–2026 年 LLM 推理架构的范式迁移方向——从纯 Transformer 走向**线性注意力（Mamba/SSM、Gated DeltaNet）与全注意力交错堆叠**。三类架构的本质差异在"记忆怎么存"：Transformer 用随序列线性增长的 KV cache（精确但显存爆炸），Mamba/GDN 用固定大小的循环状态（省显存但有损压缩），Hybrid 把两者交错——大部分层用线性注意力压显存、少数层用全注意力保精确召回。代表模型是 Qwen3-Next 与 Qwen3.5（GDN : Gated Attention = 3:1）、NVIDIA Nemotron-H、Jamba、Falcon-H1 等。这一迁移有一个被低估的工程副作用：为 token 级 KV 设计的 prefix caching 机制遇到循环状态会失效（见 [[prefix-caching]]）。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[hybrid-linear-attention-architecture-c01]] 三类架构的本质差异在"记忆怎么存"（待验证 · active）
- [[hybrid-linear-attention-architecture-c02]] GDN（Gated DeltaNet）= delta rule + 指数门控，仍属线性注意力家族（待验证 · active）
- [[hybrid-linear-attention-architecture-c03]] Hybrid 交错堆叠——多数线性层省显存，少数全注意力层保召回（待验证 · active）
- [[hybrid-linear-attention-architecture-c04]] Qwen3.5 短前缀缓存命中近零是架构迁移的副作用，不是 bug（待验证 · active）
- [[hybrid-linear-attention-architecture-c05]] Hybrid 路线进入商用兑现期——Qwen GDN+QSA 3:1 与 GLM 线性+稀疏+IndexPool 双实现同构；内核级读数 ≠ 端到端读数（可用 · active）

**说明本页关联的 Claim**

- 本页 `constrains` [[prefix-caching]]：[[hybrid-linear-attention-architecture-c04]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-09-04：注入六层降本文 Claim——Hybrid 从"架构方向"进入"商用兑现"（Qwen/GLM 双 Flash 同日发布），补内核级 vs 端到端读数口径警示。页面脱离 stale（08-21 曾跨线）。
- 2026-06-22：从"Qwen3.5 升级后缓存命中率归零"的生产问题切入，理清 Transformer/Mamba/GDN/Hybrid 四类架构的"记忆怎么存"差异，定位缓存失效是架构迁移的必然代价。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 3、确认 1

## 关联概念

- [[llm-serving]] — `part-of` 推理服务的模型架构层
- [[prefix-caching]] — `constrains` Hybrid 的循环状态破坏了 prefix caching 的三条隐含假设，导致命中率归零
- [[hybrid-inference-framework-selection]] — `constrains` 循环状态是触发这次推理框架选型的根因，约束了哪些框架能用

## 来源日记

- [[2026-06-22-周一]] — Qwen3.5 Prefix Caching 失效调研、Hybrid 架构与三篇系列文章
- [[线性注意力时代的推理架构系列01：Hybrid架构]] — Transformer/Mamba/GDN/Hybrid 架构差异
- [[线性注意力时代的推理架构系列02：Prefix-Caching]] — 循环状态为何破坏前缀缓存
- [[线性注意力时代的推理架构系列03：vLLM与SGLang]] — 框架支持对比与调优
- [[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]] — Qwen GDN+QSA 与 GLM 线性+稀疏双实现、内核级读数口径

## 修改记录

- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜新增关系 hybrid-linear-attention-architecture `constrains` hybrid-inference-framework-selection｜—｜关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 08837790
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 hybrid-linear-attention-architecture `part-of` llm-serving｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 08837790
- 2026-12-25 14:44｜人工（/edge-claims 确认）｜去掉关系 hybrid-linear-attention-architecture `contrasts` cascaded-pipeline｜—｜退役关系 [[hybrid-linear-attention-architecture]] `contrasts` [[cascaded-pipeline]]：2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 375fed17
