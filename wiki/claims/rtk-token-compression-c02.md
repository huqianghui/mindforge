---
title: "RTK 的策略引擎基于 TOML 配置实现可扩展压缩"
id: rtk-token-compression-c02
tags:
  - wiki
  - claim
---

### Claim: RTK 的策略引擎基于 TOML 配置实现可扩展压缩
- **ID**：rtk-token-compression-c02
- **关于**：[[rtk-token-compression]]
- **来源**：[[RTK系列02：源码深度解析]]、[[2026-04-15-周三]]
- **首次出现**：2026-04-15
- **最近更新**：2026-04-15
- **置信度**：0.7
- **状态**：stale
- **证据类型**：产品与服务
- **复核**：2026-11-07 待定——依据：官方仓库 README 未取到 '59 个 TOML 配置文件' 的计数，数字易变

> 59 个 TOML 配置文件定义了针对不同命令（git diff、cargo test、npm install 等）的压缩策略，包括行过滤、正则替换、重复折叠、截断等操作。用户可通过 Session 数据分析实际 token 消耗，定制个性化压缩规则。
