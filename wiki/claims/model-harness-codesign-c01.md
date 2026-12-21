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
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-11-07
- **置信度**：0.9
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-07 确认——依据：VS Code 官方博客 2026-05-15 https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode ："The model is the engine. The harness is the car."

> VS Code 官方博客（2026-05-15）："The model is the engine. The harness is the car."——语言模型只会产出文本，不会编辑文件、执行命令、跑测试。Harness 承担三大职责：① Context assembly（模型能看见什么完全由 harness 决定）；② Tool exposure（声明可调用的工具，工具集按请求动态变化）；③ Tool execution（校验参数、真正执行、格式化结果喂回下一轮）。内核是 turn / round / run 三层的 tool-calling 循环，与 Claude Code 的内循环结构几乎一一对应——行业在 harness 架构上已经收敛。
