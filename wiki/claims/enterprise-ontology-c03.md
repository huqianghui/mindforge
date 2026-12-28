---
title: "Fabric IQ 的 Ontology 让数据可理解，但推理和行动需另靠其他组件"
id: enterprise-ontology-c03
tags:
  - wiki
  - claim
---

### Claim: Fabric IQ 的 Ontology 让数据可理解，但推理和行动需另靠其他组件
- **ID**：enterprise-ontology-c03
- **关于**：[[enterprise-ontology]]
- **来源**：[[Fabric-IQ本体管理实操]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[learn.microsoft.com/en-us/fabric/iq/ontology/how-t](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-rules)
  - 推断｜2026-04-13｜支持｜[[Fabric-IQ本体管理实操]]
- **复核**：2026-12-28 修订——依据：fabric-iq-c06 与 enterprise-ontology-c10 的 12-28 复核依据（Fabric 本体业务规则文档：The ontology new experience doesn't provide Activator integration）

> **原论断**：Ontology 将数据从"可查询"升级为"可理解、可推理、可行动"
>
> **修订说明（2026-12-06 修订）**："可理解"成立；"可推理、可行动"在 Fabric IQ 新版里不由本体本身提供——规则只存不执行、不执行动作，推理靠读到规则的 agent，行动要另配 operations agent 或 Activator。Palantir 的 Action Type 才是本体自带的"可行动"。详见 [[fabric-iq]]。
>
> 以下为原记录：
> 超越传统数据仓库的真正价值主张。


> 2026-12-28 口径统一：新版本体体验与 Activator 没有集成，行动要在底表上另配 Activator 或数据管道，或经 operations agent（预览）推荐动作并触发 Power Automate。

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 232be6ea
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 Ontology 将数据从"可查询"升级为"可理解、可推理、可行动"→Fabric IQ 的 Ontology 让数据可理解，但推理和行动需另靠其他…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 8341cf9b
- 2026-12-28 19:01｜人工（/detect-conflict 裁决）｜最近更新 2026-12-06→2026-12-28；复核 2026-11-07 长效——依据：库内无矛盾（查过 enterprise-o…→2026-12-28 修订——依据：fabric-iq-c06 与 enter…；引文改写｜不变｜修订：冲突 #8：统一口径——Activator 与新版本体无集成，在底表上或经 operations agent 另用｜校验 d8d1ee06
