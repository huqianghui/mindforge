---
title: "通用过滤器有天花板，个性化优化要从真实会话历史里找——上游 RTK 提供 discover（找漏压的命令）、learn（CLI 纠错）、verify（过滤器内联测试）、gain（度量），自动生成过滤器的 optimize 是基于它做的个人增强、不在上游主干"
id: rtk-token-compression-c07
tags:
  - wiki
  - claim
---

### Claim: 通用过滤器有天花板，个性化优化要从真实会话历史里找——上游 RTK 提供 discover（找漏压的命令）、learn（CLI 纠错）、verify（过滤器内联测试）、gain（度量），自动生成过滤器的 optimize 是基于它做的个人增强、不在上游主干
- **ID**：rtk-token-compression-c07
- **关于**：[[rtk-token-compression]]
- **来源**：[[RTK系列03：个性化优化引擎]]
- **首次出现**：2026-04-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-15｜支持｜[[RTK系列03：个性化优化引擎]]
  - 官方文档｜2026-12-28｜支持｜[rtk discover 文档](https://github.com/rtk-ai/rtk/blob/main/docs/guide/analytics/discover.md)｜rtk discover analyzes your Claude Code command history to identify commands that ran without RTK filtering, and estimates how much bash output RTK would have removed
  - 官方文档｜2026-12-28｜支持｜[rtk learn 模块说明](https://github.com/rtk-ai/rtk/blob/main/src/learn/README.md)｜rtk learn 分析 Claude Code 会话历史，找先失败后被纠正的 CLI 错误（UnknownFlag、WrongPath 等）
  - 官方文档｜2026-12-28｜支持｜[rtk-ai/rtk 主干代码树](https://github.com/rtk-ai/rtk/tree/main)｜主干代码树没有 optimize 命令；verify（跑 TOML 过滤器内联测试）与 gain（度量）在。来源文章系列 03 第 20 行写明 optimize 是个人功能增强方向
- **复核**：2026-12-28 修订——依据：[rtk discover 文档](https://github.com/rtk-ai/rtk/blob/main/docs/guide/analytics/discover.md)、[rtk learn 模块说明](https://github.com/rtk-ai/rtk/blob/main/src/learn/README.md)、[rtk-ai/rtk 主干代码树](https://github.com/rtk-ai/rtk/tree/main)

> **原论断**：通用过滤器有天花板，个性化优化要从真实会话历史里找——RTK 读 Claude Code 的 session 记录，按 discover → optimize → verify → gain 闭环生成、验证、度量过滤器
>
> **修订说明（2026-12-28 修订）**：原标题写成"RTK 读 session 记录、按 discover → optimize → verify → gain 闭环生成过滤器"，像是 RTK 自带的能力；来源文章系列 03 写明 optimize 是个人功能增强方向，上游主干没有这个命令。上游现在的四件事：discover 估算漏压命令、learn 找 CLI 纠错、verify 跑过滤器内联测试、gain 度量。
>
> 以下为原记录：
>
> 通用过滤器覆盖常见命令、节省 60~90%，但有四个盲区：未覆盖的命令（每天跑几十次的 `terraform plan` 全量透传）、对个人过于保守的配置（`head_lines=50` 而输出常年不到 25 行）、反复出现的 CLI 拼写错误、文本过滤器压不动的结构化 JSON 输出。`rtk optimize` 用四个分析器扫会话历史，生成过滤器与配置建议并应用；`rtk verify` 校验生成的过滤器、`rtk gain` 度量实际节省。这是把"工具层的调优"做成一个有度量的反馈闭环（见 [[feedback-loop]]），而不是靠人去猜哪些命令值得压。文章描述的是设计与实现，节省数字为项目自述。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 33bcd9ea
- 2026-12-28 14:57｜/revalidate｜论断 通用过滤器有天花板，个性化优化要从真实会话历史里找——RTK 读 Claude…→通用过滤器有天花板，个性化优化要从真实会话历史里找——上游 RTK 提供 di…；最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[rtk discover 文档](htt…；新增证据 官方文档/支持、官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：标题把自己的增强写成了 RTK 功能：rtk optimize 是系列 03 的个人增强、不在上游主干；上游现有 discover、learn、verify、gain｜校验 0f93b712
