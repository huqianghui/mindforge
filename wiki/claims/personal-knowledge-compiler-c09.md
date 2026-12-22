---
title: "获取前端与编译后端分离——Codex 管拿回来、Claude Code 管知识化，交接走落盘协议"
id: personal-knowledge-compiler-c09
tags:
  - wiki
  - claim
---

### Claim: 获取前端与编译后端分离——Codex 管拿回来、Claude Code 管知识化，交接走落盘协议
- **ID**：personal-knowledge-compiler-c09
- **关于**：[[personal-knowledge-compiler]]
- **来源**：[[Computer-Use与Browser-Use系列05：最佳实践]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：库内无矛盾（inbox/codex 协议已写入 CLAUDE.md Codex Handoff，与分工描述同向）

> PKC 管线四环（获取→落盘→编译→检索）中最痛的获取环由 Codex 原生浏览器能力承接（登录页面/字幕导出/搜索汇总），编译环留在 Claude Code（vault 规则、agent 路由、wiki schema、loop engineering 是多年 harness 资产，不随获取工具切换）。分工的工程落地是 **inbox/codex 交接协议**（commit 71025b3）：Codex 按约定落盘 `status: raw` 完整问答，Claude Code 取料成文后回写 `processed` + output 溯源——已在 Computer Use 系列六成文中首次走通全链路。这不是二选一，而是按环节用所长：不同 harness 有不同原生能力禀赋，路由到擅长的环节。
