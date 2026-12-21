---
title: "自己掌控的云上沙箱有两种用法——agent 在本机、只把命令送进去（墙只围住被送进去的那部分执行），或 agent 整个住进去（循环、工具调用、会话状态都在墙里，本机只是遥控器）"
id: agent-sandbox-c25
tags:
  - wiki
  - claim
---

### Claim: 自己掌控的云上沙箱有两种用法——agent 在本机、只把命令送进去（墙只围住被送进去的那部分执行），或 agent 整个住进去（循环、工具调用、会话状态都在墙里，本机只是遥控器）
- **ID**：agent-sandbox-c25
- **关于**：[[agent-sandbox]]、[[agent-in-sandbox-remote-control]]
- **关于关系**：[[agent-sandbox]] `part-of` [[agent-in-sandbox-remote-control]]；[[agent-in-sandbox-remote-control]] `implements` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列15：几种沙箱的区分]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 前一种由 agent 的 skill 教它调 `aca sandbox exec`，必须另外禁止它在本机执行，key 也在本机；后一种见 [[agent-in-sandbox-remote-control]]，在沙箱里可以跳过所有审批，因为墙在外面。
