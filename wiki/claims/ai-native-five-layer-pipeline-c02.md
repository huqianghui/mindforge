---
title: "每阶段输出的 context 类型完全不同"
id: ai-native-five-layer-pipeline-c02
tags:
  - wiki
  - claim
---

### Claim: 每阶段输出的 context 类型完全不同
- **ID**：ai-native-five-layer-pipeline-c02
- **关于**：[[ai-native-five-layer-pipeline]]
- **来源**：[[Vibe-Coding系列03：AI-Native开发实践|Vibe Coding系列03]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Vibe-Coding系列03：AI-Native开发实践|Vibe Coding系列03]]
- **复核**：2026-11-07 长效——依据：库内无矛盾：grep 过 五层 Pipeline（Notes/Azure/paper/wiki），最新命中仅为 wiki 索引与学习路径页，无与之冲突的更新文章

> Design AI → Spec AI → Coding AI → Testing AI → Review AI，每个阶段产出的信息类型（视觉/需求/变更/测试/审查）各不相同。

> 2026-12-23 合并重复 Claim：ai-native-pipeline-c03 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 13:01｜迁移（第 8 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 97ecba95
- 2026-12-23 13:01｜Claude Code（合并重复）｜关于 ai-native-five-layer-pipeline→ai-native-five-layer-pipeline、ai-…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 9e309258
- 2026-12-23 14:50｜人工（用户裁决，Claude Code 执行）｜关于 ai-native-five-layer-pipeline、ai-native…→ai-native-five-layer-pipeline｜不变｜同义词合并：ai-native-pipeline 是 04-13 引入方法类时照着复制出的同一件事，并入方法节点 ai-native-five-layer-pipeline｜校验 0f8a2dae
