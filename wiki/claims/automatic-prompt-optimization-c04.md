---
title: "真正瓶颈是 reward 设计 + 评估噪声 + 数据量，不是选哪个框架"
id: automatic-prompt-optimization-c04
tags:
  - wiki
  - claim
---

### Claim: 真正瓶颈是 reward 设计 + 评估噪声 + 数据量，不是选哪个框架
- **ID**：automatic-prompt-optimization-c04
- **关于**：[[automatic-prompt-optimization]]、[[prompt-optimization-tool-selection]]
- **来源**：[[Prompt优化系列01：工具选型]]、[[Agent-Lightning系列01：用APO做Prompt-Tuning]]
- **首次出现**：2026-06-24
- **最近更新**：2026-06-24
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-24｜支持｜[[Prompt优化系列01：工具选型]]
  - 推断｜2026-06-24｜支持｜[[Agent-Lightning系列01：用APO做Prompt-Tuning]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：reward 设计 评估噪声

> 任何 prompt 优化工具（DSPy/TextGrad/AdalFlow/agent-lightning）都成立的核心教训：真正的瓶颈不是选哪个框架。① **评估噪声**——小数据集（如 29 题）标准误 `SE ≈ sqrt(p(1−p)/N) ≈ 0.09`，会盖过任何小于 0.18 的真实增益；② **reward 设计**——reward 若设错（如让 LLM 对离散任务输出连续 partial score），框架只会"忠实地优化一个噪声"；③ **数据量**——要可靠确认 Δ 提升需 `SE ≤ Δ/2`，想分辨 0.05 增益需 N≈350+，或用多采样 `SE/√k` 等效放大。落地顺序：先把评测集和 reward 做扎实（降噪、对齐真实目标），再谈用哪个优化器——否则只是在噪声里挑最大值。

> 2026-12-23 合并重复 Claim：prompt-optimization-tool-selection-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0a2bb38b
- 2026-12-23 12:58｜Claude Code（合并重复）｜关于 [[automatic-prompt-optimization]]→[[automatic-prompt-optimization]]、[[pro…；来源 [[Prompt优化系列01：工具选型]]、[[Agent-Lightning…→[[Prompt优化系列01：工具选型]]、[[Agent-Lightning…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 8aaaa852
