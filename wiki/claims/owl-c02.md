---
title: "OWL 是用来定义、表达本体的语言，本体是用它写出来的产物——中文应译\"Web 本体语言\"，不译\"本体描述语言\""
id: owl-c02
tags:
  - wiki
  - claim
---

### Claim: OWL 是用来定义、表达本体的语言，本体是用它写出来的产物——中文应译"Web 本体语言"，不译"本体描述语言"
- **ID**：owl-c02
- **关于**：[[owl]]
- **来源**：[[Ontology系列02：本体能翻译成多少SQL]]、[[Microsoft-Fabric-IQ与本体论]]（DTDL 是模型定义语言，12-11 同批改正）
- **首次出现**：2026-12-11
- **最近更新**：2026-12-11
- **最近核实**：2026-12-11
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 规范｜2026-12-11｜支持｜[w3.org/TR/owl-features/](https://www.w3.org/TR/owl-features/)
  - 第三方文章｜2026-12-11｜支持｜[lib.szu.edu.cn/nkos/OWL2/OWL2OverviewSimplifiedChi](https://www.lib.szu.edu.cn/nkos/OWL2/OWL2OverviewSimplifiedChinese.htm)
  - 推断｜2026-12-11｜支持｜[[Ontology系列02：本体能翻译成多少SQL]]
  - 推断｜2026-12-11｜支持｜[[Microsoft-Fabric-IQ与本体论]]
- **复核**：2026-12-11 确认——依据：W3C OWL Overview 第 1 节 https://www.w3.org/TR/owl-features/ ："OWL can be used to explicitly represent the meaning of terms in vocabularies and the relationships between those terms. This representation of terms and their interrelationships is called an ontology."；经 W3C Translations 发布的中文译本均作"OWL Web 本体语言"（如 https://www.lib.szu.edu.cn/nkos/OWL2/OWL2OverviewSimplifiedChinese.htm ）

> 用 OWL 把术语的含义和关系表示出来，表示出来的那份东西才叫本体：OWL 与本体的关系，相当于 SQL DDL 与它建出来的 schema、Java 与用它写的程序。"本体描述语言"把语言说成在描述一个已存在的本体，层次弄反了；而且"描述"在语义网里已有固定所指——RDF 是资源描述框架（Resource Description Framework），OWL 的形式基础是描述逻辑（Description Logic），再叫"描述语言"会让一个词在三个层次各指一物。英文名本身也不含 Description：正式名称是 Web Ontology Language，缩写 OWL 来自 Finin 的提议（见上一条），不是从用途逐词推出来的。同理，DTDL 是 Digital Twins Definition Language，也是"定义语言"。（2026-12-15 由 [[enterprise-ontology]] 移入）

## 修改记录

- 2026-12-23 11:51｜迁移（第 5 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 规范/支持、第三方文章/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 946cadef
