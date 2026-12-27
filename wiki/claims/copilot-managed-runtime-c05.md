---
title: "在 managed app 里调 AI 只能经 Connector——Work IQ Copilot MCP 与 Azure OpenAI Connector 走得通，Copilot Studio agent 走不通；回答只有纯文本，引用靠提示词约定输出协议"
id: copilot-managed-runtime-c05
tags:
  - wiki
  - claim
---

### Claim: 在 managed app 里调 AI 只能经 Connector——Work IQ Copilot MCP 与 Azure OpenAI Connector 走得通，Copilot Studio agent 走不通；回答只有纯文本，引用靠提示词约定输出协议
- **ID**：copilot-managed-runtime-c05
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]、[[Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答]]、[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]、[[Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型]]、[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
- **首次出现**：2026-10-27
- **最近更新**：2026-11-29
- **最近核实**：2026-10-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 本人实测｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列05：在应用里调用AI的几条路]]｜n=3（三条路线各实测：Copilot Studio agent 不通，Work IQ 与 Azure OpenAI Connector 通）
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列09：本地检索加Work-IQ的问答]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列10：调用Copilot-Studio-Agent为何走不通]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列11：用Azure-OpenAI-Connector直调模型]]
  - 推断｜2026-10-27｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]

> 检索在浏览器里做（英文词 + 中文二元组、idf × 字段权重），提示词约定 SOURCES + 行内 `[n]` + `RELATED:` 行由应用解析。Work IQ：以用户身份调 M365 Copilot，回答要剥六层包装，首次授权约 74 秒、之后 15~20 秒，要求每人有 Copilot 许可证，提示词里的网址会被抽成 grounding 文件（要去掉）。Azure OpenAI：只能用 API Key 共享连接（Entra 连接报 AADSTS50011），部署名是每次调用的参数，同问题 4.6 秒、快 3~5 倍，成为默认后端。Copilot Studio agent：Connector 回调式、Work IQ `agentId` 被忽略，四种 harness 都调不到（详见 [[copilot-studio]]）。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 本人实测/支持、推断/支持、推断/支持、推断/支持、推断/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 a8aa5d4f
- 2026-12-27 19:23｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 c94024f4
