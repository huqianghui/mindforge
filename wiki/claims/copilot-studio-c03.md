---
title: "一个连接池、三种用法——app、agent、workflow 共用连接与 DLP，区别在用谁的身份调；企业租户多数 Connector 被阻止，选型先查允许列表"
id: copilot-studio-c03
tags:
  - wiki
  - claim
---

### Claim: 一个连接池、三种用法——app、agent、workflow 共用连接与 DLP，区别在用谁的身份调；企业租户多数 Connector 被阻止，选型先查允许列表
- **ID**：copilot-studio-c03
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列02：Connector与连接]]
- **首次出现**：2026-10-27
- **最近更新**：2026-10-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列02：Connector与连接]]

> Connector 是 Power Platform 给 API 套的标准外壳，连接是某人对它的一次登录、保存凭据。实测 agent 用的连接就在 Power Platform 的连接池里。企业租户里约九成 Connector 被阻止；自定义 Connector 是接自有后端的正规途径，但常被 DLP 拦下。API key 类共享连接在 managed app 里须声明 `allowedActions` 白名单。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0d06145c
