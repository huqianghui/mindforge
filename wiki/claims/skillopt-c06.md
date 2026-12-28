---
title: "APO 摆动 vs SkillOpt 稳定源自三层机制叠加——门控只是最后一道闸，且门控不消灭噪声只换其表现形式"
id: skillopt-c06
tags:
  - wiki
  - claim
---

### Claim: APO 摆动 vs SkillOpt 稳定源自三层机制叠加——门控只是最后一道闸，且门控不消灭噪声只换其表现形式
- **ID**：skillopt-c06
- **关于**：[[skillopt]]、[[automatic-prompt-optimization]]
- **关于关系**：[[skillopt]] `contrasts` [[automatic-prompt-optimization]]
- **来源**：[[SkillOpt系列03：提示词调优实战]]
- **首次出现**：2026-07-15
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-07-15｜支持｜[[SkillOpt系列03：提示词调优实战]]｜步骤：同一任务分别跑 APO 与 SkillOpt，对比分数曲线与三层机制
- **复核**：2026-11-07 确认——依据：依据：Notes/SkillOpt 系列03 git log --since=2026-07-15 无内容修订，无更新实测矛盾

> 把两者的区别简化为"SkillOpt 多了门控"会低估它，准确拆法是三层机制叠加：① **搜索结构**——APO 是 beam search 并行候选整体重排，SkillOpt 是单谱系增量演进（永远只有一个 current skill）；② **编辑幅度**——APO 候选自由改写可整篇重写，SkillOpt 每步最多 `learning_rate` 条结构化 edit（cosine 衰减，信任域小步长）；③ **接受机制**——APO 轮内兄弟候选相对排序无在位者保护，SkillOpt 挑战者必须在 val 上不劣于 current（ties-rejected）否则回滚。因果链：APO 摆动的直接来源是"自由改写 + 相对重排"的组合（无继承性 + 每轮冠军重选，噪声一抖排名就翻）；SkillOpt 靠小步长保继承性、门控保单调性、step buffer 防重复踩坑三者**叠加**才压住摆动。两个 caveat：两者的"梯度"同源（LLM 读失败案例写 textual gradient），分岔在优化器动力学——APO 像并行随机搜索（探索强方差大），SkillOpt 像带信任域的 SGD（利用强方差小，需 slow update/meta 慢层补探索）；**门控不消灭噪声，只换其表现形式**——val 太小时 `2.8×σ/√n` 以内的比较照样是抛硬币，APO 的噪声表现为"prompt 摆动"，SkillOpt 的噪声表现为"错误的 accept/reject"。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.85→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1b91c6c7
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 skillopt `contrasts` automatic-prompt-o…→skillopt `contrasts` automatic-prompt-o…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 7230d7f6
