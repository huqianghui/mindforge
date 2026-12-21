---
title: "与 OWL 互转保住的是信息、不是推理——FOAF 导入示例把 `owl:Person` 写成 `EntityType`，用 IRI 连回来源，把 `owl:equivalentClass` 的原文存进 `annotations`（支持注释的 PR 于 2026-11-19 合入）；等价类推理要由能解释这条公理的工具来做，Ossie 文档本身不执行"
id: apache-ossie-c06
tags:
  - wiki
  - claim
---

### Claim: 与 OWL 互转保住的是信息、不是推理——FOAF 导入示例把 `owl:Person` 写成 `EntityType`，用 IRI 连回来源，把 `owl:equivalentClass` 的原文存进 `annotations`（支持注释的 PR 于 2026-11-19 合入）；等价类推理要由能解释这条公理的工具来做，Ossie 文档本身不执行
- **ID**：apache-ossie-c06
- **关于**：[[apache-ossie]]、[[owl]]
- **关于关系**：[[apache-ossie]] `contrasts` [[owl]]；[[owl]] `contrasts` [[apache-ossie]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：开放规范与项目记录
- **复核**：2026-12-16 核对——依据：GitHub API apache/ossie PR #146 "Ontology: Add annotations (e.g. for OWL import)" `merged_at: 2026-11-19`；示例文件 https://github.com/apache/ossie/blob/main/examples/foaf_owl_import.yaml

> 这和 [[owl]] "推理机可以把推论预先物化"一条是一对：OWL 一侧靠推理机把 `equivalentClass` 之类的公理算成事实，Ossie 一侧只负责把公理原文带着走。要在接收方恢复推理，接收方得自己是 OWL 工具。
