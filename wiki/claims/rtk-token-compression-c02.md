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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-15｜支持｜[[RTK系列02：源码深度解析]]
  - 推断｜2026-04-15｜支持｜[[2026-04-15-周三]]
  - 官方文档｜2026-04-15｜支持｜[github.com/rtk-ai/rtk](https://github.com/rtk-ai/rtk)
  - 官方文档｜2026-12-28｜支持｜[rtk-ai/rtk 主干代码树](https://github.com/rtk-ai/rtk/tree/main)｜src/filters 下按命令各一个 TOML 过滤器（2026-12-26 主干 62 个）；[rtk verify 实现](https://github.com/rtk-ai/rtk/blob/main/src/hooks/verify_cmd.rs) 注释：Runs TOML filter inline tests to make sure filter rules work correctly；README：every filter has to cut at least 20% to ship
- **复核**：2026-12-28 修订——依据：[rtk-ai/rtk 主干代码树](https://github.com/rtk-ai/rtk/tree/main)、[rtk verify 实现](https://github.com/rtk-ai/rtk/blob/main/src/hooks/verify_cmd.rs)

> 每类命令一个 TOML 过滤器（几十个，覆盖 git diff、cargo test、npm install 等；数量随版本变，2026-12-28 复核去掉具体个数）定义压缩策略，每个过滤器带内联测试、用 `rtk verify` 跑，包括行过滤、正则替换、重复折叠、截断等操作。用户可通过 Session 数据分析实际 token 消耗，定制个性化压缩规则。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 59cf6def
- 2026-12-28 14:57｜/revalidate｜最近更新 2026-04-15→2026-12-28；复核 2026-11-07 待定——依据：官方仓库 README 未取到 '59 个…→2026-12-28 修订——依据：[rtk-ai/rtk 主干代码树](ht…；新增证据 官方文档/支持；引文改写｜状态 stale→active｜修订：TOML 过滤器仍是压缩策略的载体，数量随版本变（2026-12 主干 60 多个），去掉具体个数；每个过滤器带内联测试、用 rtk verify 跑｜校验 6a29eda5
