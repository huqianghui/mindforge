---
title: "\"算法\"内核还是一行 sorted——与 APO 对称，区别只在下游消费"
id: rejection-sampling-finetuning-c02
tags:
  - wiki
  - claim
---

### Claim: "算法"内核还是一行 sorted——与 APO 对称，区别只在下游消费
- **ID**：rejection-sampling-finetuning-c02
- **关于**：[[rejection-sampling-finetuning]]、[[automatic-prompt-optimization]]
- **关于关系**：[[automatic-prompt-optimization]] `contrasts` [[rejection-sampling-finetuning]]
- **来源**：[[Agent-Lightning系列05：SFT路线剖析]]
- **首次出现**：2026-06-26
- **最近更新**：2026-07-06
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-26｜支持｜[[Agent-Lightning系列05：SFT路线剖析]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：sorted APO SFT 对称

> SFT 这条线的"算法"内核是 `all_triplets.sort(key=lambda x: x["reward"], reverse=True)` + 切 top fraction（`sft_algorithm.py`，默认留 top 50%），与 APO 的 `sorted(...)[:beam_width]` 对称——同一套 sorted，区别只在 sort 完之后是「拿去微调」而非「选 prompt」。这是 method-agnostic 的兑现：同一份 grader/reward，APO 排序选 prompt、SFT 排序筛轨迹、RL 当梯度信号，grader 一行不改只换算法侧消费方式。**生产坑（2026-07-18 标记 outdated）**：读源码时曾推断 demo 只按比例切、不设 reward 阈值——若某轮所有 rollout 都答错（reward 全 0）照样取前 50%，等于拿 0 分垃圾做 SFT。**该子结论已被实跑证据推翻**，见下方新 Claim（引用 [[sft-rejection-sampling-hands-on]] 实跑日志）：demo 实际按 `reward > 0` 阈值过滤，不存在此坑。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.9→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f4a15641
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 rejection-sampling-finetuning `contrast…→automatic-prompt-optimization `contrast…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 f0af5001
