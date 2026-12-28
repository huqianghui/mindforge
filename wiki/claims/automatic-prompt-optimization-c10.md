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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-06-24｜支持｜[[Agent-Lightning系列01：用APO做Prompt-Tuning]]｜步骤：APO 跑出 reward=None，定位到候选模板渲染失败
  - 官方文档｜2026-12-28｜限定｜[agent-lightning v0.3.0 apo.py](https://github.com/microsoft/agent-lightning/blob/v0.3.0/agentlightning/algorithm/apo/apo.py)｜候选模板以 engine="f-string" 构造；该实现仅存在于 v0.x
- **复核**：2026-12-28 确认——依据：[[Agent-Lightning系列01：用APO做Prompt-Tuning]] 的实跑记录未被后续推翻；APO 在 v0.x 分支仍在，v1.0 主线移除不影响结论；未重跑

> 第一轮 8 个候选里 3 个 `Statuses` 全是 failed、reward 全 None，原因是 agent 用 `str.format` 渲染模板，候选里引入了不存在的占位符（`{needs_mode}`）或字面花括号（JSON 输出示例），渲染直接抛 KeyError，rollout 标 failed，求平均时按 0 算，污染统计。能跑通的候选都是用自然语言描述 JSON 字段、不写裸花括号。第二轮给 edit model 换了严格模板后仍有两个候选崩溃：一个带正则 `^\d{4}-…`（`{4}` 被当成位置参数），一个带整段 JSON 示例——都是 gradient model（gpt-5-mini）在批评里写的原话，edit model 忠实照抄。所以约束要两端都加：gradient 模板和 edit 模板都禁止正则、JSON 示例和新变量；再加渲染护栏，渲染失败直接返回 0 分短路。护栏生效后坏候选 29 条只花 2 秒（真实候选约 28 秒），不再污染统计，只浪费搜索预算。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 305531b8
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：Agent-Lightning系列01：用…；新增证据 官方文档/限定｜状态 stale→active｜确认：这是本人实跑的现象与修法，库内来源文章（2026-12-22 后仍在）内容完整未被推翻；只依赖的 APO 在 v0.x 分支存在（v1.0 主线已移除），不影响结论。｜校验 d6dd3c7b
