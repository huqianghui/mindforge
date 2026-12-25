---
title: "知识图谱可视化让 PKC 从文本走向交互式图谱"
id: personal-knowledge-compiler-c06
tags:
  - wiki
  - claim
---

### Claim: 知识图谱可视化让 PKC 从文本走向交互式图谱
- **ID**：personal-knowledge-compiler-c06
- **关于**：[[personal-knowledge-compiler]]、[[graph-engineering]]
- **关于关系**：[[graph-engineering]] `grounds` [[personal-knowledge-compiler]]
- **来源**：[[2026-04-15-周三]]
- **首次出现**：2026-04-15
- **最近更新**：2026-12-02
- **最近核实**：2026-11-07
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-15｜支持｜[[2026-04-15-周三]]
- **复核**：2026-11-07 修订——依据：wiki/wiki-graph.json 与 wiki/visualizer 目录存在，可视化持续使用；53 节点/141 关联/180 Claims 为 4 月时点
- **时点数字（2026-12-01）**：188 节点、878 条边、1161 条 Claim，边分九种类型（实现、基础、扩展、约束、对比、组成部分、使用、产出、解决）；网站图谱按关系类型上色，选中节点在右侧列出其 Claim 的置信度、状态与来源（[[Obsidian里的三种知识图谱]]）

> **修订说明（2026-11-07 修订）**：规模数字标注为 2026-04-15 时点，或更新为当前 export-graph 统计
>
> 以下为原记录：
> 通过 Python 导出脚本（wiki → JSON）+ React 力导向图（react-force-graph-2d），PKC 的 53 个节点、141 条关联、180 条 Claims 可在浏览器中交互式浏览。部署到 GitHub Pages 后可随时访问，不依赖本地环境。这是 PKC 从"编译知识"到"可视化知识生态"的关键一步。

## 修改记录

- 2026-12-23 11:54｜迁移（第 5 批）｜证据类型 实测经验→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d5dd19bd
- 2026-12-23 15:37｜Claude Code（用户授权）｜引文改写｜不变｜引文里的「现行结论」标记改为「修订说明」：标题已与修订一致｜校验 4ff7936a
- 2026-12-25 14:23｜/edge-claims｜关于 personal-knowledge-compiler→personal-knowledge-compiler、graph-engin…；关于关系 （无）→graph-engineering `grounds` personal-kn…｜不变｜边 Claim 归位：知识图谱可视化让 PKC 走向交互式图谱（2026-12-25 第三轮，用户确认准则）｜校验 9883d3bc
