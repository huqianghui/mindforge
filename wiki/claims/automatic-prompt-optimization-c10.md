---
title: "reward=None 不是打分失败而是候选模板渲染崩了，危险片段的源头是 gradient model 的批评——输出端和输入端都要堵，加渲染护栏后坏候选几乎零成本"
id: automatic-prompt-optimization-c10
tags:
  - wiki
  - claim
---

### Claim: reward=None 不是打分失败而是候选模板渲染崩了，危险片段的源头是 gradient model 的批评——输出端和输入端都要堵，加渲染护栏后坏候选几乎零成本
- **ID**：automatic-prompt-optimization-c10
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[Agent-Lightning系列01：用APO做Prompt-Tuning]]
- **首次出现**：2026-06-24
- **最近更新**：2026-11-24
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验

> 第一轮 8 个候选里 3 个 `Statuses` 全是 failed、reward 全 None，原因是 agent 用 `str.format` 渲染模板，候选里引入了不存在的占位符（`{needs_mode}`）或字面花括号（JSON 输出示例），渲染直接抛 KeyError，rollout 标 failed，求平均时按 0 算，污染统计。能跑通的候选都是用自然语言描述 JSON 字段、不写裸花括号。第二轮给 edit model 换了严格模板后仍有两个候选崩溃：一个带正则 `^\d{4}-…`（`{4}` 被当成位置参数），一个带整段 JSON 示例——都是 gradient model（gpt-5-mini）在批评里写的原话，edit model 忠实照抄。所以约束要两端都加：gradient 模板和 edit 模板都禁止正则、JSON 示例和新变量；再加渲染护栏，渲染失败直接返回 0 分短路。护栏生效后坏候选 29 条只花 2 秒（真实候选约 28 秒），不再污染统计，只浪费搜索预算。
