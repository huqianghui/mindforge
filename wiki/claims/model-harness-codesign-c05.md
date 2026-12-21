---
title: "MCP 把工具异构的接入成本转换为治理成本，而治理恰是第一方占优的领域"
id: model-harness-codesign-c05
tags:
  - wiki
  - claim
---

### Claim: MCP 把工具异构的接入成本转换为治理成本，而治理恰是第一方占优的领域
- **ID**：model-harness-codesign-c05
- **关于**：[[model-harness-codesign]]、[[model-context-protocol]]
- **关于关系**：[[model-context-protocol]] `extends` [[model-harness-codesign]]
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-08
- **最近更新**：2026-07-14
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾：qmd search 关键词命中的仅为来源文章与本页自身（Notes/ wiki/ paper/ book/），无更新文章反驳

> "MCP 降低适配税"的论点要打折扣：MCP 不是免费的，只是把成本换了形态。① Context 膨胀——每个 server 的 JSON schema + description 注入 prompt，工具异构税变成 context 税；② 描述冲突——协议只标准化了"怎么调用"，没有标准化"怎么描述"，多 server 命名撞车（`search`/`fetch`/`query`）使模型选择准确率下降；③ 治理负担转嫁用户（选装、排查、认证、控量）。第一方内置工具集可做训练时对齐 + 统一文案治理，MCP 工具在任何 harness 里都是"客座"待遇。
