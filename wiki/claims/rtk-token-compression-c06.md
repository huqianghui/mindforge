---
title: "插在 agent 与工具之间的中间件，失败时必须退化成透传——RTK 三层回退：元命令报错、TOML 过滤器匹配、无匹配则无缓冲原样透传，退出码完整保留，\"rtk 任意命令\"永远是安全前缀"
id: rtk-token-compression-c06
tags:
  - wiki
  - claim
---

### Claim: 插在 agent 与工具之间的中间件，失败时必须退化成透传——RTK 三层回退：元命令报错、TOML 过滤器匹配、无匹配则无缓冲原样透传，退出码完整保留，"rtk 任意命令"永远是安全前缀
- **ID**：rtk-token-compression-c06
- **关于**：[[rtk-token-compression]]
- **来源**：[[RTK系列02：源码深度解析]]
- **首次出现**：2026-04-15
- **最近更新**：2026-11-16
- **置信度**：0.75
- **状态**：active
- **证据类型**：实测经验

> Clap 解析失败时：① 命令属于 RTK 自身元命令（gain、discover、learn、init、config）→ 展示参数错误；② 在 TOML 过滤器注册表里找到匹配 → 执行原命令、走 8 阶段 TOML 管道、按 `rtk:toml` 记追踪；③ 都没有 → `Stdio::inherit()` 流式透传，只记计时（0 token）供 `rtk gain --history` 分析。设计含义：压缩器出错的代价必须是"少省一点 token"，而不是"agent 的命令跑不了"——agent 无法判断工具层是不是自己出的错，任何阻塞都会被它当成任务失败去重试或绕路。hook 安装与安全检查也按同一原则：解析失败静默记录、不打断命令。
