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
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-15｜支持｜[[RTK系列02：源码深度解析]]
  - 官方文档｜2026-04-15｜支持｜[github.com/rtk-ai/rtk](https://github.com/rtk-ai/rtk)
  - 官方文档｜2026-12-28｜支持｜[rtk-ai/rtk README](https://github.com/rtk-ai/rtk)｜原句：Never blocks. If a filter fails, you get the raw output, and the command's exit code is passed through unchanged；rtk bypass 不过滤直接运行、仍计入 rtk gain。三层回退的具体分支顺序为 2026-04 读源码结论，本轮未重读
- **复核**：2026-12-28 确认——依据：[rtk-ai/rtk README](https://github.com/rtk-ai/rtk)

> Clap 解析失败时：① 命令属于 RTK 自身元命令（gain、discover、learn、init、config）→ 展示参数错误；② 在 TOML 过滤器注册表里找到匹配 → 执行原命令、走 8 阶段 TOML 管道、按 `rtk:toml` 记追踪；③ 都没有 → `Stdio::inherit()` 流式透传，只记计时（0 token）供 `rtk gain --history` 分析。设计含义：压缩器出错的代价必须是"少省一点 token"，而不是"agent 的命令跑不了"——agent 无法判断工具层是不是自己出的错，任何阻塞都会被它当成任务失败去重试或绕路。hook 安装与安全检查也按同一原则：解析失败静默记录、不打断命令。


> 2026-12-28 复核补充：README 把这条写成了产品承诺——"Never blocks"，过滤器失败就给原始输出、退出码原样传回；另加了 `rtk bypass`，不过滤直接跑一条命令、照样记进 `rtk gain`。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3ede85ae
- 2026-12-28 14:57｜/revalidate｜最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 确认——依据：[rtk-ai/rtk README](h…；新增证据 官方文档/支持；引文改写｜状态 stale→active｜确认：README 写明过滤器失败时返回原始输出、退出码原样传回；新增 rtk bypass｜校验 10ff5f85
