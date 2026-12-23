---
title: "浏览器里的 managed app 同步调不到任何 harness 的 agent；反方向——人在 Teams / M365 Copilot 里直接问 agent——是常规用法且不受 app 限制"
id: copilot-studio-c06
tags:
  - wiki
  - claim
---

### Claim: 浏览器里的 managed app 同步调不到任何 harness 的 agent；反方向——人在 Teams / M365 Copilot 里直接问 agent——是常规用法且不受 app 限制
- **ID**：copilot-studio-c06
- **关于**：[[copilot-studio]]、[[agent-harness]]、[[copilot-managed-runtime]]
- **关于关系**：[[copilot-studio]] `uses` [[copilot-managed-runtime]]
- **来源**：[[Copilot-Studio系列03：四种Harness对比与选型]]、[[Copilot-Studio系列06：Standard-Agent的配置与发布]]、[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-27
- **最近更新**：2026-12-21
- **最近核实**：2026-12-21
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]｜n=4（四种 harness 均无法从 managed app 同步调用）
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列03：四种Harness对比与选型]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列06：Standard-Agent的配置与发布]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **复核**：2026-12-21 修订（命名残留）——harness 名称按官方现行口径补括注

> Copilot Studio Connector 的 `ExecuteCopilotAsyncV2` 是回调式（必填 `notificationUrl`，给 Power Automate 设计），草稿 agent 被重定向到门户、被 CORS 拦下而 SDK 仍报 success；Work IQ `copilot_chat` 的 `agentId` 收下并回显但不生效。Microsoft Copilot harness（原 GitHub Copilot harness）在 Connector、协议（只回流式）、应用三层都被堵住。唯一剩下的程序化路径是经 workflow 异步中转。反过来，把同一批文章做成 Standard 知识库 agent 发布到 Teams，用户直接对话，不经过 app 的 CSP 与 Connector——同一份内容于是有 app（浏览、可视化、个人数据）与 agent（聊天里问答）两个出口。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 14303626
