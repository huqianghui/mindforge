---
title: "Caveman 通过三重防线解决长对话中的风格回退问题"
id: caveman-token-compression-c04
tags:
  - wiki
  - claim
---

### Claim: Caveman 通过三重防线解决长对话中的风格回退问题
- **ID**：caveman-token-compression-c04
- **关于**：[[caveman-token-compression]]
- **来源**：[[Caveman系列01：深度解析]]
- **首次出现**：2026-04-30
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-30｜支持｜[[Caveman系列01：深度解析]]
  - 官方文档｜2026-12-28｜支持｜[caveman docs/technical/skills-hooks-and-plugins.md](https://github.com/JuliusBrussee/caveman/blob/main/docs/technical/skills-hooks-and-plugins.md)｜SessionStart 注入整份 SKILL.md；UserPromptSubmit 的 caveman-mode-tracker.js 负责 per-prompt reminder，可用 reinforce 关掉；模式存 $CLAUDE_CONFIG_DIR/.caveman-sessions/<session_id>.mode，.caveman-active 是 last-write-wins mirror kept for older hooks and statuslines；SKILL.md Persistence 节：Every response, whole session
- **复核**：2026-12-28 修订——依据：[caveman docs/technical/skills-hooks-and-plugins.md](https://github.com/JuliusBrussee/caveman/blob/main/docs/technical/skills-hooks-and-plugins.md)

> 第一层：规则文本持续性声明（"ACTIVE EVERY RESPONSE"）；第二层：UserPrompt Hook 每轮输出 per-turn reinforcement；第三层：状态文件跨轮次通信。
>
> 2026-12-28 复核（插件 v5.1.0）：第一层现写为"Every response, whole session"；第二层仍是 UserPromptSubmit 钩子的每轮提醒，可用 `reinforce` 配置关掉；第三层改为每个会话一份 `.caveman-sessions/<session_id>.mode`，`.caveman-active` 只剩给旧版钩子和状态栏用的镜像。另加了 SessionStart / SubagentStart 钩子，会话开始和子 agent 启动时注入整份 skill。仓库自己不叫"三重防线"，这是来源文章的归纳；Caveman 现在定位为 Skill 加本地 proxy，重心也转到压缩工具输出。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 5b2f22d1
- 2026-12-28 11:29｜/revalidate｜最近更新 2026-04-30→2026-12-28；复核 2026-11-07 待定——依据：本轮未取到 Caveman hook/状态…→2026-12-28 修订——依据：[caveman docs/technic…；新增证据 官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：三层思路不变；状态层改为按会话的 .caveman-sessions/<session_id>.mode，.caveman-active 只作旧版镜像；补 SessionStart / SubagentStart 注入与 reinforce 开关（插件 v5.1.0）｜校验 aef056ea
