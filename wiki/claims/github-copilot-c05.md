---
title: "企业推广先查治理默认值和度量盲区——未配置的 GA 功能默认继承开启；usage metrics 依赖客户端遥测，impact dashboard 的合并率差异只是相关性"
id: github-copilot-c05
tags:
  - wiki
  - claim
---

### Claim: 企业推广先查治理默认值和度量盲区——未配置的 GA 功能默认继承开启；usage metrics 依赖客户端遥测，impact dashboard 的合并率差异只是相关性
- **ID**：github-copilot-c05
- **关于**：[[github-copilot]]
- **来源**：[[GitHub-Copilot系列01：产品全景与竞争格局]]
- **首次出现**：2026-11-03
- **最近更新**：2026-11-07
- **最近核实**：2026-11-03
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-03｜支持｜[[GitHub-Copilot系列01：产品全景与竞争格局]]
  - 官方文档｜2026-11-03｜支持｜[Copilot usage metrics](https://docs.github.com/en/copilot/concepts/copilot-usage-metrics/copilot-metrics)
  - 官方文档｜2026-11-03｜支持｜[Copilot impact dashboard 行业对比](https://github.blog/changelog/2026-10-22-industry-comparisons-in-the-copilot-impact-dashboard)

> 策略面：模型策略 REST API 可在企业、组织、团队、agent 应用各级读写；managed settings 在客户端启动时拉取最新策略、可要求最低客户端版本；本地沙箱策略经 Intune 等 MDM 下发、开发者无法削弱；尚未配置的 GA 功能默认继承"开启"，要提醒管理员改成默认关闭，否则新功能上线即对所有人可用；云端访问由"Copilot in the cloud"一条策略控制，session 默认只作用于一个组织。度量面：usage metrics API / NDJSON 导出提供企业到用户级明细，企业自建的 skills、custom agents、MCP server 现在按名字显示；但关遥测或代理拦截时少计，github.com 与 Mobile 上的 Chat 不计入；agentic 用户合并率更高是相关性，汇报要配开发者反馈和 PR 周期等证据。

## 修改记录

- 2026-12-23 11:18｜迁移（第 1 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2c14d80b
