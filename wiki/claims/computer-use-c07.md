---
title: "服务端工具断供要分两层判断——端点层有无执行器 × harness 层肯不肯发声明，断供点越上游可补位层越少"
id: computer-use-c07
tags:
  - wiki
  - claim
---

### Claim: 服务端工具断供要分两层判断——端点层有无执行器 × harness 层肯不肯发声明，断供点越上游可补位层越少
- **ID**：computer-use-c07
- **关于**：[[computer-use]]、[[agent-harness]]
- **来源**：[[Computer-Use与Browser-Use系列07：搜索与浏览器操作的分界]]
- **首次出现**：2026-08-30
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[`core/src/tools/spec_plan.rs`](https://github.com/openai/codex/blob/main/codex-rs/core/src/tools/spec_plan.rs)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[`model-provider/src/capabilities.rs`](https://github.com/openai/codex/blob/main/codex-rs/model-provider/src/capabilities.rs)｜官方仓库
  - 官方文档｜2026-11-24｜支持｜[`ext/web-search/src/extension.rs`](https://github.com/openai/codex/blob/main/codex-rs/ext/web-search/src/extension.rs)｜官方仓库
  - 第三方文章｜2026-11-24｜支持｜[openai/codex#40256](https://github.com/openai/codex/issues/40256)
  - 第三方文章｜2026-11-24｜支持｜[#33250](https://github.com/openai/codex/issues/33250)
  - 推断｜2026-08-30｜支持｜[[Computer-Use与Browser-Use系列07：搜索与浏览器操作的分界]]
- **复核**：2026-11-24 修订——依据：openai/codex 当前源码 [`core/src/tools/spec_plan.rs`](https://github.com/openai/codex/blob/main/codex-rs/core/src/tools/spec_plan.rs)（托管 web_search 在 provider 能力位 `web_search` 为真且没有可用的独立搜索时发出）、[`model-provider/src/capabilities.rs`](https://github.com/openai/codex/blob/main/codex-rs/model-provider/src/capabilities.rs)（`web_search` 默认对所有 provider 为 true，2026-10-02 起可按自定义 provider 覆盖）、[`ext/web-search/src/extension.rs`](https://github.com/openai/codex/blob/main/codex-rs/ext/web-search/src/extension.rs)（第一方独立搜索 `web.run` 只给 OpenAI、OpenAI 认证或声明 `supports_standalone_web_search` 的 provider）；相关 issue [openai/codex#40256](https://github.com/openai/codex/issues/40256)、[#33250](https://github.com/openai/codex/issues/33250)。原记录引的 #3851 实为 OpenRouter 路由的 issue，引错了。源码阅读，未重新实测

> Codex + Azure OpenAI 断供解剖补出第二层：Azure Responses API 端点层其实有阉割版 `web_search` 执行器（`external_web_access` 恒 false，搜预建索引），但 2026-09 时的 Codex harness **只在默认 OpenAI provider 时才附加工具声明**——声明根本不出门，端点侧有执行器也无用。对照 Claude Code + Databricks 是"端点无执行器、声明发了没人执行"。两层判断框架的推论：**断供点越靠上游，下游可补位的层就越少**——LiteLLM 代理层拦截只救"断在端点层"的场景（声明得先出门才有物可拦），harness 层断供只剩客户端补位；客户端补位最通用正因为它在整条链路最上游。现场实锤（2026-09）：Codex App 配 Azure provider 后模型自述"当前会话没有向我暴露 web_search 工具"——连第一方 App 形态也断供，能力归属跟请求落点走、不跟产品形态走。附带暴露最隐蔽的代价：工具缺失时模型可能凭训练知识一本正经作答过期数据，用户不追问根本发现不了。（2026-11-24 修订：按当前源码，harness 这道门已改成按 provider 能力位判断——托管 `web_search` 默认对所有 provider 都发，10-02 起可在自定义 provider 的 `capabilities` 里关掉；新的第一方独立搜索 `web.run` 只给 OpenAI 认证或声明 `supports_standalone_web_search` 的 provider，其他 provider 拿不到，#40256 讲的就是自定义 provider 下 `web_search = "live"` 静默缺了 `web.run`。两层判断框架本身不变，变的是 harness 层的断供点。）

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、官方文档/支持、第三方文章/支持、第三方文章/支持、推断/支持｜等级 （无）→可用；置信度 0.85→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 6dddd19e
