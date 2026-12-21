---
title: "Agent-Reach 与 OpenCLI 在不同层面解决问题"
id: opencli-c04
tags:
  - wiki
  - claim
---

### Claim: Agent-Reach 与 OpenCLI 在不同层面解决问题
- **ID**：opencli-c04
- **关于**：[[opencli]]
- **来源**：[[Agent-Reach与OpenCLI]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-06
- **置信度**：0.7
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-12-06 确认——依据：[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) README：统一 `agent-reach <渠道> <动作>` 命令，每个渠道按顺序尝试一组上游工具（如 bili-cli 失败换 B站公开接口、Jina Reader 失败换 Exa），只读抓取，附 skill 说明文件——仍是工具编排与抓取脚手架；OpenCLI 规范仍只是接口描述（见上）。注意：Agent-Reach 致谢里的 OpenCLI 指 jackwener/opencli，与 opencli.org 规范同名不同物

> Agent-Reach 是工具编排 + scraping scaffold，OpenCLI 是标准化接口描述。Agent-Reach 的 SKILL.md 方式等价于 Google Skill Pattern 中的 Tool Wrapper。
