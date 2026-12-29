---
title: "知识库 agent 要关掉 Allow ungrounded 与 Web Search，并把拒答句写进 Fallback topic——检索为空时不走生成，指令里的拒答句不会出现"
id: copilot-studio-c08
tags:
  - wiki
  - claim
---

### Claim: 知识库 agent 要关掉 Allow ungrounded 与 Web Search，并把拒答句写进 Fallback topic——检索为空时不走生成，指令里的拒答句不会出现
- **ID**：copilot-studio-c08
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-29
- **最近更新**：2026-12-29
- **最近核实**：2026-12-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-29｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]｜步骤：检索为空时观察到直接进入 Fallback topic
  - 官方文档｜2026-12-29｜支持｜[Knowledge sources summary - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio)｜原句：When you turn off this setting, the agent blocks any response generated in a turn where it didn't use a knowledge source or tool... In that case, the fallback topic triggers；另写关闭后只返回带文内引用的回答。默认值与 Web Search 开关未在此页核对
- **复核**：2026-12-29 确认——依据：[Knowledge sources summary - Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio)（Allow ungrounded responses 节）

> Standard harness 两条路：检索命中 → 生成式回答（指令在这里生效，`[n]` + "来源"段落）；检索为空 → 直接进 Fallback topic，用户看到默认的 "I'm sorry, I'm not sure how to help with that…"（连续 3 次还转"人工"），制作者在测试面板另见 "No information was found that could help answer this."。改法是 Fallback 只留一个 SendActivity 回固定句。默认值不可信：门户里 Web 开关新建显示 Off，另一环境新建的 agent 实测 `webBrowsing` 与 `useModelKnowledge` 都是 true，建完要到 Dataverse 核对。仍开着的问题：目录类问题只检索到目录片段（某系列 18 篇列出 6 篇）；中文问题偶尔用英文答；回答里曾混入 `cite…turn…search…` 内部标记（指令加一句后消失）。单 agent 实测。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 64f18b1f
- 2026-12-29 22:40｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 b28a5929
- 2026-12-29 22:42｜Loop⑥｜最近更新 2026-10-29→2026-12-29；复核 （无）→2026-12-29 确认——依据：[Knowledge sources su…；新增证据 官方文档/支持｜状态 stale→active｜确认：官方文档写明关闭 Allow ungrounded 后无知识源的回合被拦、转 Fallback topic｜校验 967b5d47
