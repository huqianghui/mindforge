---
title: "APO 与 SkillOpt 结构性互补——先探索后精修的两段式管道，衔接接口就是一个文本文件"
id: automatic-prompt-optimization-c06
tags:
  - wiki
  - claim
---

### Claim: APO 与 SkillOpt 结构性互补——先探索后精修的两段式管道，衔接接口就是一个文本文件
- **ID**：automatic-prompt-optimization-c06
- **关于**：[[automatic-prompt-optimization]]、[[skillopt]]
- **关于关系**：[[skillopt]] `contrasts` [[automatic-prompt-optimization]]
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
- **复核**：2026-11-07 长效——依据：库内无矛盾（grep/qmd 查 Notes/Azure/paper/wiki 同主题文章；来源文章 2026-06 之后仅有 2026-10-03 去行号的格式改动，无内容修订）；关键词：APO SkillOpt 两段式

> 两者的强项弱项恰好互补：APO 是并行随机搜索（自由改写 + beam 重排，探索强方差大），擅长初始 prompt 离最优很远时跳出局部邻域找盆地，失败模式是摆动；SkillOpt 是带信任域的 SGD（有界编辑 + 在位者门控，利用强方差小），擅长已在好盆地内时单调精修，失败模式是探索不足。这正是优化领域的经典分工（basin hopping / 大学习率粗训 + 小学习率微调），文本空间没有理由例外。两段式管道机械上零成本：APO 的 `best_prompt.txt` 拷成 SkillOpt 的 `skills/initial.md` 一行 `cp` 完事，前提是评分逐字节兼容 + judge 不换（judge 定义分数量纲）。数据卫生的关键不是"独立同分布"而是**五份互斥切分**（APO train/val + SkillOpt train/val + 最终 test，全同分布但成员互斥）——SkillOpt 的 val 混入 APO 见过的任务会让在位者带虚高分数守擂，系统性错杀好编辑；数据预算约为单段的 1.5–2 倍。**开跑前必须过三个数判断式（δ_remain > 2σ_d/√n 才值得）**——video2frames 实测把账走完的答案是"停"（δ_remain ≤0.02 < δ_min 0.024），管道本身尚未实测，故置信度保守。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 f594fada
- 2026-12-28 19:26｜人工（/evolve-wiki 边裁决）｜关于关系 automatic-prompt-optimization `contrast…→skillopt `contrasts` automatic-prompt-o…｜不变｜contrasts 只留一侧后，关于关系改写为保留那一侧的方向｜校验 f2283d25
