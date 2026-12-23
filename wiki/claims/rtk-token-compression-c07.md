---
title: "通用过滤器有天花板，个性化优化要从真实会话历史里找——RTK 读 Claude Code 的 session 记录，按 discover → optimize → verify → gain 闭环生成、验证、度量过滤器"
id: rtk-token-compression-c07
tags:
  - wiki
  - claim
---

### Claim: 通用过滤器有天花板，个性化优化要从真实会话历史里找——RTK 读 Claude Code 的 session 记录，按 discover → optimize → verify → gain 闭环生成、验证、度量过滤器
- **ID**：rtk-token-compression-c07
- **关于**：[[rtk-token-compression]]
- **来源**：[[RTK系列03：个性化优化引擎]]
- **首次出现**：2026-04-15
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-15｜支持｜[[RTK系列03：个性化优化引擎]]

> 通用过滤器覆盖常见命令、节省 60~90%，但有四个盲区：未覆盖的命令（每天跑几十次的 `terraform plan` 全量透传）、对个人过于保守的配置（`head_lines=50` 而输出常年不到 25 行）、反复出现的 CLI 拼写错误、文本过滤器压不动的结构化 JSON 输出。`rtk optimize` 用四个分析器扫会话历史，生成过滤器与配置建议并应用；`rtk verify` 校验生成的过滤器、`rtk gain` 度量实际节省。这是把"工具层的调优"做成一个有度量的反馈闭环（见 [[feedback-loop]]），而不是靠人去猜哪些命令值得压。文章描述的是设计与实现，节省数字为项目自述。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 33bcd9ea
