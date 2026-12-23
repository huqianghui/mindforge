---
title: "OpenCLI 是 CLI 的 OpenAPI"
id: opencli-c01
tags:
  - wiki
  - claim
---

### Claim: OpenCLI 是 CLI 的 OpenAPI
- **ID**：opencli-c01
- **关于**：[[opencli]]
- **来源**：[[OpenCLI：万物皆可CLI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **最近核实**：2026-12-06
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 规范｜2026-12-06｜支持｜[OpenCLI Specification v0.1](https://opencli.org/)
  - 官方文档｜2026-12-06｜支持｜[spectreconsole/open-cli](https://github.com/spectreconsole/open-cli)｜官方仓库
  - 推断｜2026-04-13｜支持｜[[OpenCLI：万物皆可CLI]]
- **复核**：2026-12-06 确认——依据：[OpenCLI Specification v0.1](https://opencli.org/)："heavily influenced by the OpenAPI specification"，OpenCLI Description 是单个 JSON 或 YAML 文档，让人和机器不看源码与文档就知道如何调用 CLI；[spectreconsole/open-cli](https://github.com/spectreconsole/open-cli) README 仍标 draft，2026-04-19 起根命令改为 Command Object

> 接口描述层，不是框架不是 agent，让机器通过结构化 JSON/YAML schema 理解如何调用任何 CLI 工具。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 规范/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b3ba094d
