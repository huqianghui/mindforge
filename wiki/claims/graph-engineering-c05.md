---
title: "\"知识图谱\"工具要先分清在哪一层——显示器（Obsidian Graph View，线只表示\"有一个链接\"）、数据生成器（autograph-obsidian，按论文关键词共现造文件）、生成 + 显示（类型化边 + Claim 的 wiki 图谱）；能拿来比的只有数据层"
id: graph-engineering-c05
tags:
  - wiki
  - claim
---

### Claim: "知识图谱"工具要先分清在哪一层——显示器（Obsidian Graph View，线只表示"有一个链接"）、数据生成器（autograph-obsidian，按论文关键词共现造文件）、生成 + 显示（类型化边 + Claim 的 wiki 图谱）；能拿来比的只有数据层
- **ID**：graph-engineering-c05
- **关于**：[[graph-engineering]]
- **来源**：[[Obsidian里的三种知识图谱]]
- **首次出现**：2026-12-01
- **最近更新**：2026-12-06
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-12-01｜支持｜[[Obsidian里的三种知识图谱]]
- **复核**：2026-12-06 漂移复核——来源文章 12-03 补了 Galaxy View（3D 星空显示插件）截图、仓库链接与对比表一列；它读的仍是文件间链接、线不分类型，归入"显示器"一层，结论不变

> Graph View 扫描 vault 里所有 `.md`，一个文件一个点、一个链接一条线，不知道链接是"组成部分"还是"对比"，也看不到页面里的论断与置信度；Filters 用 `path:wiki/concepts OR path:wiki/methods OR path:wiki/decisions` 能滤掉日记和文章，但线照样没有类型。autograph 源码约 180 行：用 pygetpapers 从 Europe PMC 取论文（默认 500 篇），只取作者关键词 `keywordList`，一个关键词一个文件、同篇论文的其他关键词互链，再交给同一个 Graph View 显示。放到 AI 方向有四处不合适：数据源偏生命科学、N 个关键词两两互连使图挤成一个球、上百个无 frontmatter 的文件会混进 vault 与索引、2023 年后停更。按数据层比，它没有关系类型、Claim 和复核，取代现有方案是倒退。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e70dc39a
