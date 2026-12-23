---
title: "各 harness 放进\"harness 自己搭还是现成 × runtime 自己运营还是托管\"矩阵并不在同一格——Microsoft Copilot harness（原 GitHub Copilot harness）是现成 harness + 平台托管沙箱；2026-10 列出的 Copilot Chat 严格说不是独立 harness，官方现已不单列"
id: copilot-studio-harness-selection-c04
tags:
  - wiki
  - claim
---

### Claim: 各 harness 放进"harness 自己搭还是现成 × runtime 自己运营还是托管"矩阵并不在同一格——Microsoft Copilot harness（原 GitHub Copilot harness）是现成 harness + 平台托管沙箱；2026-10 列出的 Copilot Chat 严格说不是独立 harness，官方现已不单列
- **ID**：copilot-studio-harness-selection-c04
- **关于**：[[copilot-studio-harness-selection]]、[[agent-harness]]
- **关于关系**：[[copilot-studio-harness-selection]] `uses` [[agent-harness]]
- **来源**：[[Agent基础设施系列04：Framework层与三层串联]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列04：Framework层与三层串联]]

> （以下是 2026-10 四种口径下的分格；现行三种里 GitHub Copilot 一格对应 Microsoft Copilot harness，Copilot Chat 一格不再单列。）Standard：前身 PVA 的经典运行时，按 topics 与分支走，平台托管只能配置，接近确定性 workflow。GitHub Copilot：Agentic Runtime 上的自主 loop，带 Bash 容器与文件系统，与把 Claude Code 作为 kagent AgentHarness 跑进沙箱是同一形态，只是 runtime 由微软运营。Copilot Chat：往 M365 Copilot 编排器里加指令、知识与动作。Customer Conversation：联络中心场景的专用托管 harness。四种定义都存在 Dataverse，执行分在三套服务，所以不能互转——"选 harness 即选 runtime"的直接体现。组合用法：GitHub Copilot harness 后台定时做重活、Standard agent 前台答用户，与"framework 搭外层确定性流程、其中一步交给 harness"同一思路。

## 修改记录

- 2026-12-23 11:17｜迁移（第 1 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ec0209e7
