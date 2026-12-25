---
title: "Agent = Model + Harness——模型是引擎，harness 是整辆车"
id: model-harness-codesign-c01
tags:
  - wiki
  - claim
---

### Claim: Agent = Model + Harness——模型是引擎，harness 是整辆车
- **ID**：model-harness-codesign-c01
- **关于**：[[model-harness-codesign]]、[[agent-harness]]
- **关于关系**：[[model-harness-codesign]] `extends` [[agent-harness]]
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[code.visualstudio.com/blogs/2026/05/15/agent-harne](https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode)｜厂商官方博客
  - 推断｜2026-07-08｜支持｜[[Agent=Model+Harness]]
- **复核**：2026-11-07 确认——依据：VS Code 官方博客 2026-05-15 https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode ："The model is the engine. The harness is the car."

> VS Code 官方博客（2026-05-15）："The model is the engine. The harness is the car."——语言模型只会产出文本，不会编辑文件、执行命令、跑测试。Harness 承担三大职责：① Context assembly（模型能看见什么完全由 harness 决定）；② Tool exposure（声明可调用的工具，工具集按请求动态变化）；③ Tool execution（校验参数、真正执行、格式化结果喂回下一轮）。内核是 turn / round / run 三层的 tool-calling 循环，与 Claude Code 的内循环结构几乎一一对应——行业在 harness 架构上已经收敛。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 2fa6b99a
- 2026-12-25 13:29｜/edge-claims｜关于关系 （无）→model-harness-codesign `extends` agent-…｜不变｜边 Claim 归位：论断说明 [[model-harness-codesign]] `extends` [[agent-harness]]（2026-12-25 用户确认按预判写回）｜校验 80798893
