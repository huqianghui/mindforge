---
title: "co-design 下沉到硅层——模型+软件栈+芯片同司联合优化；服务端工具全家桶是第一方绑定的隐性福利"
id: model-harness-codesign-c08
tags:
  - wiki
  - claim
---

### Claim: co-design 下沉到硅层——模型+软件栈+芯片同司联合优化；服务端工具全家桶是第一方绑定的隐性福利
- **ID**：model-harness-codesign-c08
- **关于**：[[model-harness-codesign]]
- **来源**：[[OpenAI-Jalapeño推理芯片解读]]
- **首次出现**：2026-08-26
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-08-26｜支持｜[[OpenAI-Jalapeño推理芯片解读]]
  - 官方文档｜2026-12-28｜支持｜[Jalapeño's first results | OpenAI](https://openai.com/index/jalapeno-first-results)｜"design the full system together"，模型、服务软件、芯片、内存、网络一起设计
  - 官方文档｜2026-12-28｜支持｜[microsoft/vscode-websearchforcopilot](https://github.com/microsoft/vscode-websearchforcopilot)｜微软给 GitHub Copilot 补的搜索扩展由 Tavily 提供，需用户自带 API key
- **复核**：2026-12-28 确认——依据：[Jalapeño's first results | OpenAI](https://openai.com/index/jalapeno-first-results)、[microsoft/vscode-websearchforcopilot](https://github.com/microsoft/vscode-websearchforcopilot)

> 两条独立证据延伸第一方绑定路线的边界：① **硬件层**（Jalapeño）——模型、推理软件栈（continuous batching/KV Cache/prefill-decode 分离）、芯片架构由 OpenAI 一家联合优化，官方原话 "design the full system together"；头部模型厂商自研 ASIC 成趋势后，co-design 的纵深从 model+harness 拉长到 model+软件栈+硅。② **服务端工具层**（Computer Use 系列六/七实证）——web search、code execution、computer use runtime 都长在第一方服务端：Claude Code 换到 Bedrock/Vertex/Databricks 代理后 `web_search` 声明无人执行、Codex CLI 无 `@oai/sky` runtime；第一方闭环产品"天然自带"这些能力，多模型适配路线省下绑定、付出的是每个服务端工具都要在客户端重新长一遍（Tavily MCP/Orca 补位）。连微软给自家 Copilot agent 层补搜索都走"Tavily+用户自带 key"，坐实了平台不为开放工具层垫付成本的商业逻辑。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9eba77ef
- 2026-12-28 16:48｜/revalidate｜最近更新 2026-09-12→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Jalapeño's first res…；新增证据 官方文档/支持、官方文档/支持｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜确认：Jalapeño 官方原文的措辞与引文一致（"design the full system together"），且列出模型、服务软件、芯片、内存、网络一起设计；工具层是库内实证，未被后续推翻。｜校验 f7aa9b0a
