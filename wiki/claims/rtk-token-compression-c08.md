---
title: "CLI 输出是为人设计的，对 LLM 大部分是噪声——按命令写专用过滤器比通用压缩有效，测试类输出只在失败时展开，因为通过的用例对下一步决策没有边际信息"
id: rtk-token-compression-c08
tags:
  - wiki
  - claim
---

### Claim: CLI 输出是为人设计的，对 LLM 大部分是噪声——按命令写专用过滤器比通用压缩有效，测试类输出只在失败时展开，因为通过的用例对下一步决策没有边际信息
- **ID**：rtk-token-compression-c08
- **关于**：[[rtk-token-compression]]
- **来源**：[[RTK系列01：Rust-Token-Killer简介]]
- **首次出现**：2026-04-14
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-14｜支持｜[[RTK系列01：Rust-Token-Killer简介]]
  - 官方文档｜2026-12-28｜支持｜[rtk-ai/rtk README](https://github.com/rtk-ai/rtk)｜100+ commands，written against real command output, and every filter has to cut at least 20% to ship
  - 官方文档｜2026-12-28｜限定｜[How RTK Savings Work](https://github.com/rtk-ai/rtk/blob/main/docs/guide/resources/savings-explained.md)｜RTK cuts up to 90% of the bash output；rtk gain estimates tokens as bytes / 4，RTK ships no tokenizer；the reduction dilutes at every step——bash 输出只是输入 token 的一部分，90% 的输出削减不等于账单少 90%
- **复核**：2026-12-28 确认——依据：[rtk-ai/rtk README](https://github.com/rtk-ai/rtk)、[How RTK Savings Work](https://github.com/rtk-ai/rtk/blob/main/docs/guide/resources/savings-explained.md)

> 人需要、LLM 不需要的东西：ANSI 颜色、"use git add…"这类操作提示、进度条、详细的权限位与时间戳、每一个通过的测试用例。过滤器做的是"人类可读格式"到"LLM 可用格式"的转换，两种格式信息密度差距大，所以压缩率高。它不做通用文本压缩，而是给 100 多种命令各写领域过滤器，类似专用编解码之于 gzip：`git status` 的过滤器知道"Changes not staged"是噪声，`git diff` 的过滤器知道 hunk header 有用。测试输出用"失败才展开"：262 个用例全部通过时 `cargo test` 从 4823 token 降到 11 token。项目自述的 2900 多条真实命令统计里，30 分钟内常见命令合计从约 9.9 万 token 降到约 2.3 万（−77%）。


> 2026-12-28 复核补充：这些节省数字是 `rtk gain` 按字节数除以 4 估算的（RTK 不带 tokenizer），省的是 bash 输出；bash 输出只是输入 token 的一部分，折到总输入 token 和费用时会被稀释，官方说明页专门讲了这一点。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 22ab75ef
- 2026-12-28 14:57｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：[rtk-ai/rtk README](h…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：按命令写专用过滤器由 README 支持；加限定：节省数字按字节数除以 4 估算，省的是 bash 输出，折到总输入 token 与费用会被稀释｜校验 ea4f3609
