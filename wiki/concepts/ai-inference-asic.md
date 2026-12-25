---
title: "AI 推理 ASIC"
created: "2026-08-30"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - hardware
  - asic
  - inference
aliases:
  - "ai-inference-asic"
  - "推理芯片"
  - "Jalapeño"
related:
  - "[[llm-serving]]"
  - "[[hybrid-inference-framework-selection]]"
  - "[[model-harness-codesign]]"
  - "[[prefix-caching]]"
---

# AI 推理 ASIC

## 摘要

AI ASIC（Application-Specific Integrated Circuit）是针对 AI 负载专门设计的处理器，牺牲通用性换取目标任务上更高的性能、能效和成本效率——Google TPU、AWS Inferentia/Trainium、OpenAI Jalapeño 同属此类。"推理 ASIC"与"训练 ASIC"并非像 x86/ARM 那样由指令集硬性划界的两套体系，而是**设计优化目标**的差异，体现在电路（精度单元资源配比）、算子与软件（反向传播是一组系统要求而非一条指令）、系统架构与经济目标四个层次的联合优化上。

以 OpenAI Jalapeño（2026-06 与 Broadcom 联合发布、08-25 公布 InferenceX 首测）为标本，本页沉淀三条可迁移的认知：多层联合优化的分类框架、benchmark 工作点读数法（1.9× 与 104× 为何不矛盾）、以及"部署"与"量产"的阶段区分。vault 硬件方向首个锚点页。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[ai-inference-asic-c01]] 推理芯片 vs 训练芯片不是 ISA 划界而是电路/算子/系统/经济四层联合优化目标的差异（待验证 · active）
- [[ai-inference-asic-c03]] per-kW vs per-chip 度量口径即立场——电力成为数据中心第一约束时能效是新竞争维度（可用 · active）
- [[ai-inference-asic-c04]] "begin deploying" ≠ 大规模量产——芯片交付十阶段的位置判断（可用 · active）
- [[ai-inference-asic-c05]] co-design 逻辑下沉到硬件层——模型+推理软件栈+芯片同司联合优化，且 AI 开始加速芯片设计本身（待验证 · active）
- [[ai-inference-asic-c06]] 国产芯片侧的 co-design 实证——架构×硬件联合设计把国产加速器拉近 NVIDIA 水平；"3 倍端到端"与"训练 1/9"都要先还原口径（可用 · active）

**也关于本页的 Claim**（主页面在别处）

- [[throughput-latency-operating-point-c01]] 同一对硬件可以同时给出 1.9× 与 104× 两套不矛盾的数字——它们是吞吐—延迟曲线上不同工作点的读数（待验证 · active）

**说明本页关联的 Claim**

- [[throughput-latency-operating-point]] `grounds` 本页：[[throughput-latency-operating-point-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-09-04：注入六层降本文的国产芯片 co-design 实证与两组口径澄清——建页后首批续证（"co-design 下沉硅层"Claim 获国产侧对照样本）。
- 2026-09-12：evolve-wiki 例行复核——"co-design 逻辑下沉到硬件层"Claim 含 OpenAI 官方原话（"design the full system together"），按官方文档置信度下限规则 0.7→0.8。
- 2026-08-30：建页（用户裁决，vault 硬件方向首篇即建锚点页；harvest 原建议挂候选等第 2 篇）。throughput-latency 工作点读数法按 harvest 建议不独立建方法页，作页内 Claim 收入并同步注入 [[hybrid-inference-framework-selection]]。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 2
- 2026-11-24：/evolve-wiki 按 60 天线标 stale 1 条

## 关联概念

- [[model-harness-codesign]] — `extends` 模型厂商自研推理芯片（如 Jalapeño）把第一方绑定从模型加 harness 延伸到芯片；一般的软硬件协同设计不在此列
- [[hybrid-inference-framework-selection]] — `grounds` 工作点读数法（峰值/最低TBT/matched）为推理框架与硬件选型的 benchmark 解读提供方法论（候选）
- [[prefix-caching]] — `uses` KV Cache 管理、prefill/decode 分离是芯片-软件栈联合优化的软件侧对象（候选）

## 来源日记

- [[2026-08-26-周三]] — Jalapeño 文章成文（官方首测结果解读）
- [[Qwen3.8-Flash与GLM-5.3-Flash的降本解剖]] — 国产芯片 co-design 实证、"3 倍/1-9"口径澄清

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 ai-inference-asic `part-of` llm-serving｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 2fc49f7c
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜批准关系 ai-inference-asic `extends` model-harness-codesign｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 2fc49f7c
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-inference-asic `grounds` hybrid-inference-framework-selection｜—｜改为候选 [[ai-inference-asic]] `grounds` [[hybrid-inference-framework-selection]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 0f704acd
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 ai-inference-asic `uses` prefix-caching｜—｜改为候选 [[ai-inference-asic]] `uses` [[prefix-caching]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 be68f840
