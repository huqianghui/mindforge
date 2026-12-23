---
title: "OpenCLI 分离描述与执行"
id: opencli-c03
tags:
  - wiki
  - claim
---

### Claim: OpenCLI 分离描述与执行
- **ID**：opencli-c03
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
  - 推断｜2026-04-13｜支持｜[[OpenCLI：万物皆可CLI]]
- **复核**：2026-12-06 确认——依据：[OpenCLI Specification v0.1](https://opencli.org/) 全部对象（Document / CliInfo / Command / Option / Argument / ExitCode / Metadata）都只描述命令、参数、类型与退出码，规范中没有任何执行、编排字段

> spec 层描述 commands/arguments/types，不处理实际工具编排 pipeline。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 规范/支持、推断/支持｜等级 （无）→可用；置信度 0.6→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b8f7614d
