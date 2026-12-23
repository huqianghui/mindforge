---
title: "全量评测体制溶解\"哪些改动敏感\"的判断题——门禁从守护 harness 变为驱动 harness"
id: meta-harness-c06
tags:
  - wiki
  - claim
---

### Claim: 全量评测体制溶解"哪些改动敏感"的判断题——门禁从守护 harness 变为驱动 harness
- **ID**：meta-harness-c06
- **关于**：[[meta-harness]]、[[agent-harness]]
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-14
- **最近更新**：2026-07-14
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-07-14｜支持｜[[Agent=Model+Harness]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> 两种评测体制的经济学对比：VS Code 门禁是**选择性评测**（只评打了 `~requires-eval-assessment` 标签的 PR，核心难题是"哪些改动敏感"的人肉判断，漏标=回归上线）；Meta-Harness 是**全量评测**（60 个候选变体每个都评，判断题不存在，代价是评测就是主循环本体）。SkillOpt 的 gate 同构——每次 skill 更新都在 validation split 上评、ties-rejected。**评测税没有消失，只是从"判断谁该交税"变成"人人都交但降低单价"**。推演：人肉标签是"评测昂贵"约束下的过渡产物，成本曲线下行后门禁自然从"标签触发"滑向"默认全评"，评测套件从 merge 关卡转身为 harness 演化的 fitness function。两个前提缺一翻车：① benchmark 保真度（Goodhart 风险——消融已证信号保真度决定优化质量，在线存活率指标是离线分数之外的保真度地锚）；② 爆炸半径控制（沙箱内放任搜索，出沙箱必须 staged rollout）。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ccb4bff1
