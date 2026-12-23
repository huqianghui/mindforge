---
title: "不是\"喂标准答案\"，是\"用 reward 造标签\"——target 是评分键不是模仿 label"
id: rejection-sampling-finetuning-c01
tags:
  - wiki
  - claim
---

### Claim: 不是"喂标准答案"，是"用 reward 造标签"——target 是评分键不是模仿 label
- **ID**：rejection-sampling-finetuning-c01
- **关于**：[[rejection-sampling-finetuning]]
- **来源**：[[Agent-Lightning系列05：SFT路线剖析]]
- **首次出现**：2026-06-26
- **最近更新**：2026-06-26
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-06-26｜支持｜[[Agent-Lightning系列05：SFT路线剖析]]
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：拒绝采样 target 评分键

> 最大的认知误区：以为 agent-lightning 的 SFT 是喂标准答案让模型模仿。真相是它**没有理想输出序列**——数据集只给"最终答案"（如 GSM-hard 的 `target = -9867630`）和一个 grader，不给"解题过程"。要区分两种 ground-truth：**任务的标准答案（评分键）**喂给 grader 算 reward（`math_agent.py` 用 `np.isclose` 精确匹配，干净无噪声）；**模型输出的标准答案（模仿 label）**则没有预先给。模型自己跑 rollout 生成 response → grader 用 target 验证为正确 → 把这些"经认证正确"的自产轨迹留下当 SFT 对。数据集自带的 `code` 解法字段从头到尾没被引用，是冗余死字段。一句话：**需要 ground-truth 来评分，不需要 ground-truth 来模仿。**

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.9→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0543b695
