---
title: "RTK 通过 CLI 代理实现透明 token 压缩"
id: rtk-token-compression-c01
tags:
  - wiki
  - claim
---

### Claim: RTK 通过 CLI 代理实现透明 token 压缩
- **ID**：rtk-token-compression-c01
- **关于**：[[rtk-token-compression]]
- **来源**：[[RTK系列01：Rust-Token-Killer简介]]、[[2026-04-14-周二]]
- **首次出现**：2026-04-14
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/rtk-ai/rtk](https://github.com/rtk-ai/rtk)｜官方仓库
  - 推断｜2026-04-14｜支持｜[[RTK系列01：Rust-Token-Killer简介]]
  - 推断｜2026-04-14｜支持｜[[2026-04-14-周二]]
- **复核**：2026-11-07 确认——依据：RTK 官方仓库 https://github.com/rtk-ai/rtk ：CLI proxy，重写命令并过滤压缩输出，100+ 命令，<10ms 开销；注意其是改写命令（rtk git status）的钩子方式

> RTK 在 Agent 和 OS 之间插入代理层，拦截 Bash/Read/Glob/Grep/Ls 等工具调用的输出，通过策略引擎裁剪、压缩、重组数据后返回给 Agent。Agent 无需任何修改即可获得压缩后的输出。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1b28c256
