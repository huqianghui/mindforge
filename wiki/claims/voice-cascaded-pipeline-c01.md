---
title: "低延迟关键在于组件重叠执行"
id: voice-cascaded-pipeline-c01
tags:
  - wiki
  - claim
---

### Claim: 低延迟关键在于组件重叠执行
- **ID**：voice-cascaded-pipeline-c01
- **关于**：[[cascaded-pipeline]]、[[voice-live-agent]]
- **来源**：[[Voice-Live系列01：Agent实现架构]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Voice-Live系列01：Agent实现架构]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 streaming（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> 不是让单个组件更快，而是 streaming + pipelining。sentence buffer 是 LLM token 输出到 TTS 句子输入的关键管线节点。

> 2026-12-23 合并重复 Claim：voice-live-agent-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:28｜迁移（第 2 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0b0aae88
- 2026-12-23 11:42｜Claude Code（合并重复）｜关于 voice-cascaded-pipeline→voice-cascaded-pipeline、voice-liv…；引文改写｜不变｜同一论断重复建了多条，按 extractor 规则并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 e2b8d8eb
- 2026-12-23 14:43｜人工（用户裁决，Claude Code 执行）｜关于 voice-cascaded-pipeline、voice-live-agent→cascaded-pipeline、voice-live-agent｜不变｜同义词合并：节点 voice-cascaded-pipeline 并入 cascaded-pipeline，「关于」改指保留的节点｜校验 6b70ee89
