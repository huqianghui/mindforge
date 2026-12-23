---
title: "provider 层是可撬的第三个接入操作面——目录别名 + 本机回环网关可在 Codex 不知情的情况下做透明模型路由；项目级 config 覆盖全局是菜单\"选中即回退\"的根因"
id: codex-desktop-architecture-c04
tags:
  - wiki
  - claim
---

### Claim: provider 层是可撬的第三个接入操作面——目录别名 + 本机回环网关可在 Codex 不知情的情况下做透明模型路由；项目级 config 覆盖全局是菜单"选中即回退"的根因
- **ID**：codex-desktop-architecture-c04
- **关于**：[[codex-desktop-architecture]]、[[model-routing]]
- **关于关系**：[[codex-desktop-architecture]] `uses` [[model-routing]]
- **来源**：[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **最近核实**：2026-09-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-27｜支持｜[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]｜步骤：目录别名 + 本机回环网关实现模型与推理强度路由

> 系列07 在模型菜单加 `auto-jev` 条目：目录层给一个别名，provider 地址指向本机回环 HTTP 服务（launchd 常驻，不随 Codex 启停），网关读请求自带的 `thread_id`/`turn_id`/`context_window_id` 做任务级绑定后转发 Azure 七个部署之一并流式回传——Codex 侧完全透明，与 CodexSaver 的 MCP 路径（agent 主动派发）是两条路。安装器改三处文件并备份，先起服务再改配置、哈希校验回滚。实测坑：Desktop 菜单可见但选择后回退，原因是项目级 config 固定了模型覆盖全局（已移除）——与系列02"全局配置菜单"暗线同族。CLI `-m auto-jev` 走正式配置。已实测/已实现未启用/待校准三类事实见 [[model-routing]] 与 [[decision-policy-executor-split]]。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.75→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 79626a11
