---
title: "Agent Skills 规范只定义包格式不定义执行环境——scripts 层是 skill 可移植性的隐藏断层"
id: skill-runtime-c05
tags:
  - wiki
  - claim
---

### Claim: Agent Skills 规范只定义包格式不定义执行环境——scripts 层是 skill 可移植性的隐藏断层
- **ID**：skill-runtime-c05
- **关于**：[[skill-runtime]]
- **来源**：[[2026-08-10-周一]]
- **首次出现**：2026-08-10
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-10｜支持｜[[2026-08-10-周一]]
  - 规范｜2026-11-07｜支持｜[agentskills.io/specification](https://agentskills.io/specification)
- **复核**：2026-11-07 确认——依据：Agent Skills 官方规范 https://agentskills.io/specification ：仅定义 SKILL.md 包格式与 frontmatter；compatibility 字段仅为 ≤500 字符的环境需求说明，无执行机制

> Agent Skills 规范（agentskills.io）只定义 SKILL.md + bundled assets 的**包格式**，不定义执行环境——SKILL.md 里写 `Prerequisites: Python 3.x` 只是给模型看的散文，无机制保证 runtime 真有 Python。**skill 声明依赖，harness + runtime 决定依赖是否被满足**。由此产生可移植性断层：指令层（markdown）跨 harness 100% 可移植（Claude Code / Copilot / Codex 都认），scripts 层把 skill 悄悄绑回特定 runtime。各 runtime 实测差异（2026-08 查证）：Claude Code 本地=宿主机有啥用啥、可自装依赖；Claude API code execution 容器=预装固定包清单 + 默认无出站网络、`pip install` 不可用；GitHub Copilot coding agent（Actions 形态）=唯一给环境控制权的，走 `copilot-setup-steps.yml` 预装；Copilot Studio（Microsoft Copilot harness（原 GitHub Copilot harness））=内置 Python 引擎（与 code interpreter 同源）但无用户安装机制、Node.js 无官方承诺。社区 skill 市场上带脚本的 skill 都隐含未声明的 runtime 假设——装前要审的不只是安全性还有环境兼容性；规范缺一个类似 package.json `engines` 的运行时声明字段。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、规范/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 771d53e9
