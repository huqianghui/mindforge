---
title: "判断一个功能要不要放进 managed app，只问它是否需要知道\"你是谁\"，或需要一把不能放进前端的凭据"
id: copilot-managed-runtime-c08
tags:
  - wiki
  - claim
---

### Claim: 判断一个功能要不要放进 managed app，只问它是否需要知道"你是谁"，或需要一把不能放进前端的凭据
- **ID**：copilot-managed-runtime-c08
- **关于**：[[copilot-managed-runtime]]
- **来源**：[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]、[[Copilot-Managed-Runtime系列13：静态内容缓存与深链限制]]
- **首次出现**：2026-10-28
- **最近更新**：2026-10-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列12：方案回顾与Connector接入清单]]
  - 推断｜2026-10-28｜支持｜[[Copilot-Managed-Runtime系列13：静态内容缓存与深链限制]]

> 同一知识库同时发布成 GitHub Pages 静态站与 managed app，真正依赖平台的只有识别用户（`getUser`）、按用户跨设备保存（App state）、问答（Connector）三类；其余纯前端，两站共用，并在静态站给出退路。反之，纯前端功能不该为"在平台上"而引入 Connector——每多一个数据源，每个用户就多一项授权。补充：用户本来就在 Teams 里时，另起一个知识库 agent 往往比把人引到应用里更顺手，两个出口共用同一份内容。

## 修改记录

- 2026-12-23 11:15｜迁移（第 1 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.7→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0eb9cc3c
