---
title: "发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 M365 系渠道；勾选\"在 M365 Copilot 中可用\"后 agent 才有 titleId，人才能在 Teams 和 M365 Copilot 里直接用它"
id: copilot-studio-c05
tags:
  - wiki
  - claim
---

### Claim: 发布依赖渠道、渠道依赖认证——Microsoft 认证下只剩 M365 系渠道；勾选"在 M365 Copilot 中可用"后 agent 才有 titleId，人才能在 Teams 和 M365 Copilot 里直接用它
- **ID**：copilot-studio-c05
- **关于**：[[copilot-studio]]
- **来源**：[[Copilot-Studio系列06：Standard-Agent的配置与发布]]、[[Copilot-Studio系列08：把文章库发布成Teams知识库Agent]]
- **首次出现**：2026-10-28
- **最近更新**：2026-10-29
- **置信度**：0.75
- **状态**：active

> Publish 按钮在配置至少一个渠道之前是灰的。titleId（`T_…`）是第三套标识（显示名、schema name、bot GUID 之外），用途是拼"打开与该 agent 对话"的链接，不是程序调用的 id。以 Dataverse `bots.publishedon` 有值为准判断发布成功；界面可能卡在 "Turning on Teams…"（一次 6 分钟、另一次约 1 分钟）。新版门户 Channels 在顶部标签 "+2" 菜单里，`/channels` 路径是空白页。索引没完成也能发布，但发布后检索不到任何内容。
