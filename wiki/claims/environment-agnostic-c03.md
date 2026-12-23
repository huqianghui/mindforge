---
title: "显式契约也有暗面——接口之外的隐式要求会静默退化，\"接口实现完\"≠\"数据流追通过\""
id: environment-agnostic-c03
tags:
  - wiki
  - claim
---

### Claim: 显式契约也有暗面——接口之外的隐式要求会静默退化，"接口实现完"≠"数据流追通过"
- **ID**：environment-agnostic-c03
- **关于**：[[environment-agnostic]]
- **来源**：[[SkillOpt系列03：提示词调优实战]]
- **首次出现**：2026-07-15
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-07-15｜支持｜[[SkillOpt系列03：提示词调优实战]]｜步骤：EnvAdapter 接口实现完整后，接口之外的隐式要求未满足，训练静默退化
- **复核**：2026-11-07 确认——依据：依据：vault 来源文章 Notes/SkillOpt（SkillOpt系列03）git log --since=2026-07-15 无内容修订，且无更新实测与之矛盾

> 静默 skip 事故（2026-07-15）：一次完整训练（4 epochs × 5 steps，约 149 万 prompt tokens）产出的 `best_skill.md` 与初始 skill 逐字节相同——`summary.json` 显示 `total_skips: 20`、`best_origin: "initial_skill"`、token 记账里完全没有 analyst 调用。根因：SkillOpt 反思管线读每条 rollout 的 `conversation.json` 构造 analyst 输入，文件不存在时**静默 `continue`**；而这个要求是**隐式契约**——不在 `EnvAdapter` 抽象接口里（接口只要求返回带 id/hard/soft 的字典），只记载在内部辅助函数 docstring 里，离线测试和"history.json 每步有记录"的冒烟标准全验不出来。教训：实现完抽象方法只是必要条件，必须用一次真实/mock 运行把完整管线（rollout → reflect → merge → gate）**追一遍数据流**，确认每个阶段消费到了上一阶段的产物；每次训练后查 `summary.json` 五信号（accepts+rejects > 0、best_origin ≠ initial_skill、token_summary 有 analyst 条目、reflect_s 非零、patches 目录非空）。健康观：reject 不是失败，恰恰是门控在起作用——全 accept 或全 skip 才可疑。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9eb42ff8
