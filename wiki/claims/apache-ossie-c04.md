---
title: "版本碎片——唯一正式版是 `0.1.1`（2025-12-11）；开发草案 `0.3.0.dev0` 写明没有 0.2.0 正式版、声明 `0.2.0.dev0` 的文档都要改成 `0.3.0.dev0`，并带一批不兼容修改（`custom_extensions` → `nonportable_extensions`、表达式 `dialects` → `nonportable_dialects`、一份文档只放一个模型、`semantic_model` 数组移除）；而 Snowflake 语义视图返回 `0.1.1`、Fabric 语义视图与 OntologyBench 用 `0.2.0.dev0`、Microsoft 转换器跟到 `0.3.0.dev0`——\"都支持 Ossie\"不等于能直接互换，接之前先对版本"
id: apache-ossie-c04
tags:
  - wiki
  - claim
---

### Claim: 版本碎片——唯一正式版是 `0.1.1`（2025-12-11）；开发草案 `0.3.0.dev0` 写明没有 0.2.0 正式版、声明 `0.2.0.dev0` 的文档都要改成 `0.3.0.dev0`，并带一批不兼容修改（`custom_extensions` → `nonportable_extensions`、表达式 `dialects` → `nonportable_dialects`、一份文档只放一个模型、`semantic_model` 数组移除）；而 Snowflake 语义视图返回 `0.1.1`、Fabric 语义视图与 OntologyBench 用 `0.2.0.dev0`、Microsoft 转换器跟到 `0.3.0.dev0`——"都支持 Ossie"不等于能直接互换，接之前先对版本
- **ID**：apache-ossie-c04
- **关于**：[[apache-ossie]]
- **来源**：[[Ontology系列04：语义模型、本体、映射和图]]、[[2026-12-14-LLM能把本体建到哪一步]]（OntologyBench 用 `0.2.0.dev0` 与 `custom_extensions`）
- **首次出现**：2026-12-15
- **最近更新**：2026-12-16
- **最近核实**：2026-12-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-16｜支持｜[github.com/apache/ossie/blob/main/core-spec/spec.m](https://github.com/apache/ossie/blob/main/core-spec/spec.md)｜官方仓库
  - 官方文档｜2026-12-16｜支持｜[github.com/apache/ossie-converters/blob/main/micro](https://github.com/apache/ossie-converters/blob/main/microsoft/README.md)｜官方仓库
  - 推断｜2026-12-15｜支持｜[[Ontology系列04：语义模型、本体、映射和图]]
  - 推断｜2026-12-15｜支持｜[[2026-12-14-LLM能把本体建到哪一步]]
- **复核**：2026-12-16 核对——依据：核心规范 Version History https://github.com/apache/ossie/blob/main/core-spec/spec.md ："0.1.1 (2025-12-11): Initial release"；"0.3.0.dev0 (Unreleased) … Replaces 0.2.0.dev0: there is no 0.2.0 release … Breaking: custom_extensions is renamed to nonportable_extensions … dialects … renamed to nonportable_dialects … each standalone document contains one model directly at the root; the semantic_model array is removed"；Microsoft 转换器 README https://github.com/apache/ossie-converters/blob/main/microsoft/README.md ："The converter targets Ossie 0.3.0.dev0"，并接受 Snowflake Semantic Views 返回的 "0.1.1 document with one model in a semantic_model array"；Fabric 语义视图 YAML 参考示例声明 `version: 0.2.0.dev0`

> 0.3.0.dev0 还改了表达式语义（`DATEDIFF` 按边界计数、`ROUND` 半远离零、`/` 为真除法、`DAYOFWEEK` 按 ISO 8601）和名字解析（度量与键引用数据集字段而不是源列），这些都会让旧版文档在新实现上算出不同结果。GitHub Releases 页没有发布记录，版本以规范内的 Version History 为准。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 开放规范（时效性强，版本会很快变化）→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0f15bb9f
