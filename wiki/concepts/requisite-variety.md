---
title: "必要多样性定律（Law of Requisite Variety）"
created: "2026-08-04"
updated: "2026-11-24"
tags:
  - wiki
  - concept
  - cybernetics
  - regulation
aliases:
  - "Requisite Variety"
  - "Ashby 定律"
  - "必要多样性"
  - "Ashby's Law"
related:
  - "[[cybernetics-agent-design]]"
  - "[[forward-deployed-engineer]]"
  - "[[harness-engineering]]"
  - "[[negative-feedback]]"
  - "[[regulation-first-design]]"
---

# 必要多样性定律（Law of Requisite Variety）

## 摘要

控制论奠基人 W. Ross Ashby 提出的定律：**调节器的多样性必须不小于扰动的多样性**（$V_{Regulator} \geq V_{Disturbance}$），否则系统无法维持期望状态——"only variety can absorb variety"。它给"调节能力"一个可比较的量纲：面对多少种不同的扰动，你就需要多少种不同的应对手段。在本知识库中它是两条线的共同理论地基：① Harness Engineering / Vibe Coding——约束设计能力的丰富度必须匹配 Agent 任务的不确定性（Vibe Coding 系列13 的 Regulation 框架）；② [[forward-deployed-engineer]]——FDE 作为客户业务系统的外部调节器，其存在条件与天花板都由该定律决定。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[requisite-variety-c01]] V_Regulator ≥ V_Disturbance——调节器多样性必须匹配扰动多样性（待验证 · active）
- [[requisite-variety-c02]] 定律决定 FDE 的存在条件——内部 Regulator 有 variety 天花板，外部调节器天然更丰富（待验证 · active）
- [[requisite-variety-c03]] 只要扰动不停止，调节就不会"完成"——Regulation 是持续过程而非一次性交付（待验证 · active）
- [[requisite-variety-c04]] 调节器复杂度应匹配模型不确定性——模型变强后外层调节器降复杂度，说服替代强制（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[regulation-first-design-c03]] Agent 在某方面反复出错时，先问 harness 里有没有一个调节器专门对付这类扰动——没有就加一个，有但不够就增加它的多样性（待验证 · active）

**说明本页关联的 Claim**

- [[regulation-first-design]] `uses` 本页：[[regulation-first-design-c03]]
- 本页 `grounds` [[forward-deployed-engineer]]：[[requisite-variety-c02]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-30：注入系列14 调节器降复杂度 Claim（模型变强 → 说服替代强制的动态校准实证）。
- 2026-08-04：建页。此前该定律的内容分散在 [[cybernetics-agent-design]]（Harness 侧应用）中；FDE 文提供第二个独立应用域（组织/商业侧），达到原子概念 2+ 引用门槛后独立建页。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4

## 关联概念

- [[cybernetics-agent-design]] — `grounds` 定律依据：约束维度必须匹配任务不确定性（Regulation 立场）
- [[forward-deployed-engineer]] — `grounds` FDE 的存在条件（跨客户 variety 优势）与持续调节商业模式的理论地基
- [[harness-engineering]] — `constrains` Harness 的约束丰富度下限由任务扰动多样性决定

## 来源日记

- [[Vibe-Coding系列13：控制论指导Harness-Engineering]] — Regulation vs Optimization、定律的 Harness 侧应用
- [[FDE职业进化论]] — 定律的组织/商业侧应用：FDE 存在条件三推论

## 修改记录

- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜去掉关系 requisite-variety `part-of` negative-feedback｜—｜组成 / 扩展边按新判断标准预审后由用户裁决（wiki/_relations.md：is-a / part-of / extends 三句试读法）｜校验 c0f9e4b0
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[requisite-variety]] `constrains` [[harness-engineering]]｜—｜批准关系 [[requisite-variety]] `constrains` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c0f9e4b0
- 2026-12-25 14:49｜人工（/edge-claims 确认）｜批准关系 [[requisite-variety]] `grounds` [[cybernetics-agent-design]]｜—｜批准关系 [[requisite-variety]] `grounds` [[cybernetics-agent-design]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 c0f9e4b0
