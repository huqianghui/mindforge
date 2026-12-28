---
title: "The Bitter Lesson"
created: "2026-04-13"
updated: "2026-11-07"
tags:
  - wiki
  - concept
  - ai-theory
  - sutton
  - scaling
aliases:
  - "Bitter Lesson"
  - "苦涩的教训"
related:
  - "[[forward-deployed-engineer]]"
  - "[[harness-engineering]]"
---

# The Bitter Lesson

## 摘要

Rich Sutton 的元原则：利用计算的通用方法（search + learning）最终胜过依赖手工编码人类领域知识的方法——这一规律在国际象棋、围棋、语音识别、计算机视觉等所有 AI 领域反复得到验证。"苦涩"在于心理层面：研究者精心打造的领域知识被简单的"更多计算"碾压，这个模式已重复了 70 年。

## Claims

<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->
- [[bitter-lesson-c01]] 通用计算方法最终胜过手工领域知识（可用 · active）
- [[bitter-lesson-c02]] "苦涩"是心理层面的（可用 · active）
- [[bitter-lesson-c03]] Sutton 不是在推广 RL（可用 · active）
- [[bitter-lesson-c04]] 存在四阶段循环（可用 · active）
- [[bitter-lesson-c05]] 职业版 Bitter Lesson——操作性知识被模型能力吞噬，问题定义/约束设计/跨域迁移存活（待验证 · active）
- [[bitter-lesson-c06]] 金字塔 algorithms < compute < data < doing the right task 把 Bitter Lesson 再推一层——连方法都不是关键，关键是选对要解的任务；FLAN lesson 与"Bitterest lesson"是两个例证（待验证 · active）

**也关于本页的 Claim**（主页面在别处）

- [[data-flywheel-c05]] 金字塔底层——三层循环都压在"做对的任务"上；中圈资产按可能被清零折旧，评估集与验收标准最抗归零（待验证 · active）
- [[reinforcement-learning-c03]] Bitter Lesson 不是 RL 论文而是 AI 方法论论文（可用 · active）
- [[scaling-laws-c01]] Scaling Laws 是 Bitter Lesson 的定量化证明（可用 · active）

**说明本页关联的 Claim**

- 本页 `grounds` [[reinforcement-learning]]：[[reinforcement-learning-c03]]
- [[scaling-laws]] `implements` 本页：[[scaling-laws-c01]]
<!-- CLAIMS:END -->

## 冲突与演进

- 2026-08-04：从 FDE 职业进化论补充职业层投射——操作知识被吞噬、三元能力存活。
- 2026-09-28：注入 FinOps 系列 02 Claim——从"方法 vs 领域知识"再推到"任务选择 > 方法"；与 08-04 职业层投射并列为第二个应用层投射（FinOps 预算杠杆）。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 5

## 关联概念

- [[harness-engineering]] — `contrasts` Harness Engineering 是人类知识编码的现代形式，可能面临 Bitter Lesson 挑战
- [[forward-deployed-engineer]] — `grounds` Bitter Lesson 是 FDE 价值锚从操作知识迁移到三元能力的理论依据（候选）
- [[reinforcement-learning]] — `grounds` Bitter Lesson 是 RL 方法论层面的依据，不是 RL 论文
- [[meta-harness]] — `grounds` search + learning 胜过手工设计，是 Meta-Harness 用搜索替代人工设计 harness 的理论依据

## 来源日记

- [[2026-03-21-The-Bitter-Lesson]] — 论文精读笔记
- [[FDE职业进化论]] — 职业层投射：三元能力存活（2026-05-30）
- [[FinOps系列02：数据飞轮与RSI]] — 金字塔四层与三层循环对齐、FLAN lesson、Bitterest lesson、资产折旧推论（2026-09-26）

## 修改记录

- 2026-12-25 13:29｜人工（/edge-claims 确认）｜新增关系 bitter-lesson `grounds` reinforcement-learning｜—｜新增关系 [[bitter-lesson]] `grounds` [[reinforcement-learning]]：由 reinforcement-learning-c03 支撑，替代原反向边｜校验 f7e615f3
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜批准关系 [[bitter-lesson]] `contrasts` [[harness-engineering]]｜—｜批准关系 [[bitter-lesson]] `contrasts` [[harness-engineering]]：按类型定义成立，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 f7e615f3
- 2026-12-25 14:30｜人工（/edge-claims 确认）｜改回候选 bitter-lesson `grounds` forward-deployed-engineer｜—｜改为候选 [[bitter-lesson]] `grounds` [[forward-deployed-engineer]]：关系弱或类型存疑，无 Claim；2026-12-25 第四轮（无依据边全量，用户按批确认）｜校验 aa00507a
- 2026-12-28 10:43｜人工（/edge-claims 确认）｜新增关系 bitter-lesson `grounds` meta-harness｜—｜批准关系 [[bitter-lesson]] `grounds` [[meta-harness]]：用户裁决：原 meta-harness implements bitter-lesson 改为原则作理论依据（2026-12-28 /evolve-wiki 逐条确认）｜校验 addaa46b
