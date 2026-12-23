---
title: "APO vs SkillOpt 场景选型有六行决策表——含\"都不跑\"判据 δ_remain ≤ δ_min"
id: prompt-optimization-tool-selection-c03
tags:
  - wiki
  - claim
---

### Claim: APO vs SkillOpt 场景选型有六行决策表——含"都不跑"判据 δ_remain ≤ δ_min
- **ID**：prompt-optimization-tool-selection-c03
- **关于**：[[prompt-optimization-tool-selection]]、[[automatic-prompt-optimization]]、[[skillopt]]
- **关于关系**：[[prompt-optimization-tool-selection]] `uses` [[automatic-prompt-optimization]]；[[prompt-optimization-tool-selection]] `uses` [[skillopt]]
- **来源**：[[SkillOpt系列04：APO与SkillOpt联合展望]]
- **首次出现**：2026-07-15
- **最近更新**：2026-07-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-15｜支持｜[[SkillOpt系列04：APO与SkillOpt联合展望]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 APO/SkillOpt/成熟度（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 把机制分析、100 任务实测对决和三个数算账收拢成可执行选型规则：① 初始 prompt 粗糙、离最优明显很远 → **只跑 APO**（探索红利最大，摆动代价相对可接受）；② 已有不错的 prompt、生产上要可控增量演进（不退步 > 涨得快）→ **只跑 SkillOpt**（门控单调性为此设计）；③ APO 摸到好盆地且 δ_remain > δ_min → **两段式管道**；④ δ_remain ≤ δ_min（付得起的 val 下）→ **都不跑**，瓶颈在 target 模型或 reward 结构，先改再回来；⑤ 任务池撑不起五份互斥切分 → 单段 + 大 held-out（第二段只会继承污染）；⑥ σ_d 高且 judge 不稳 → 先修 eval 再谈优化。两条不随场景变的纪律：**裁判唯一且中立**（同 judge + 无污染最终 held-out + 配对分析，缺一则任何"有效"结论不成立）；**每段结束都过一遍三个数**（val 上的 +0.008 在 70 个新任务上蒸发的教训）。这扩展了本决策的原始范围：从"选哪个框架"到"选哪种优化器动力学、乃至要不要跑"。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 bdfc6483
