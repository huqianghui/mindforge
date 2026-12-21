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
- **置信度**：0.8
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：RTK 官方仓库 https://github.com/rtk-ai/rtk ：CLI proxy，重写命令并过滤压缩输出，100+ 命令，<10ms 开销；注意其是改写命令（rtk git status）的钩子方式

> RTK 在 Agent 和 OS 之间插入代理层，拦截 Bash/Read/Glob/Grep/Ls 等工具调用的输出，通过策略引擎裁剪、压缩、重组数据后返回给 Agent。Agent 无需任何修改即可获得压缩后的输出。
