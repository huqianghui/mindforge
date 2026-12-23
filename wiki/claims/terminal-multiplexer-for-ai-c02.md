---
title: "Orca 遥控执行模型——手机是遥控器，执行永远在电脑"
id: terminal-multiplexer-for-ai-c02
tags:
  - wiki
  - claim
---

### Claim: Orca 遥控执行模型——手机是遥控器，执行永远在电脑
- **ID**：terminal-multiplexer-for-ai-c02
- **关于**：[[terminal-multiplexer-for-ai]]
- **来源**：[[Orca使用笔记01：多Agent编排与远程互动]]
- **首次出现**：2026-07-25
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/stablyai/orca/blob/main/docs/site/conte](https://github.com/stablyai/orca/blob/main/docs/site/content/docs/remote-servers.mdx)｜官方仓库
  - 官方文档｜2026-11-07｜支持｜[github.com/stablyai/orca](https://github.com/stablyai/orca)｜官方仓库
  - 推断｜2026-07-25｜支持｜[[Orca使用笔记01：多Agent编排与远程互动]]
- **复核**：2026-11-07 确认——依据：Orca 官方文档 https://github.com/stablyai/orca/blob/main/docs/site/content/docs/remote-servers.mdx 与 ways-to-run.mdx ：Remote Orca Server 持有项目/worktree/终端/agent 会话，客户端只提供 UI，经 Tailscale；仓库 README https://github.com/stablyai/orca 的 Parallel Worktrees 与 Mobile Compa…

> Orca Mobile 是 read-mostly 遥控器：浏览会话、下指令、审阅 diff、批准提交，但 Agent 执行永远发生在 desktop/server 上——这是 tmux"会话与窗口解耦"范式的产品化延伸。跨网络不走云中继，靠 Tailscale 组一张私有网；Remote Orca Server 模式把运行时归属从"我的 Mac"翻转到"远端常驻服务器"，四种连接模式覆盖本机/局域网/Tailscale/远端服务器。每个任务独立 git worktree 隔离，支持 fan-out 并行跑多个 Agent 再 pick the winner——终端复用从"人访问会话"进化为"人调度 Agent 编队"。

## 修改记录

- 2026-12-23 13:07｜迁移（第 9 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2d3b012a
