---
title: "搜索挂载点决定覆盖面——挂推理 API 随模型走、挂应用入口只随入口走；能力归属跟请求落点走、不跟产品形态走"
id: model-harness-codesign-c09
tags:
  - wiki
  - claim
---

### Claim: 搜索挂载点决定覆盖面——挂推理 API 随模型走、挂应用入口只随入口走；能力归属跟请求落点走、不跟产品形态走
- **ID**：model-harness-codesign-c09
- **关于**：[[model-harness-codesign]]
- **来源**：[[Computer-Use与Browser-Use系列07：搜索与浏览器操作的分界]]
- **首次出现**：2026-08-30
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-24｜支持｜[Responsible use of GitHub Copilot Chat in your IDE](https://docs.github.com/en/copilot/responsible-use/chat-in-your-ide)
  - 官方文档｜2026-11-24｜支持｜[Improved web search in Copilot on github.com](https://github.blog/changelog/2026-02-25-improved-web-search-in-copilot-on-github-com)
  - 推断｜2026-08-30｜支持｜[[Computer-Use与Browser-Use系列07：搜索与浏览器操作的分界]]
- **复核**：2026-11-24 确认——依据：[Responsible use of GitHub Copilot Chat in your IDE](https://docs.github.com/en/copilot/responsible-use/chat-in-your-ide)（IDE 里经 `@github` 参与者才能用 Bing，且需管理员开启）；[Improved web search in Copilot on github.com](https://github.blog/changelog/2026-02-25-improved-web-search-in-copilot-on-github-com)（github.com 上部分模型改用模型自带搜索，其余仍走 Bing）

> Copilot 同一产品内演示了四种搜索挂载点：`@github #web`（应用层，Bing 执行器钉死在 chat participant 服务端管道，agent 循环够不着）→ "Web Search for Copilot" 扩展（客户端工具层补裂缝，微软自家出品却由 Tavily 驱动、用户自带 key）→ model-native search（推理层，2026-02 起对 GPT-5.x 系启用，agent 循环天然继承）→ Azure Grounding with Bing（执行在服务端、账单在用户侧的第三计费形态）。规律：**挂载点越靠上层覆盖面越窄**，同一产品内部越容易出现"这里有、那里没有"的裂缝；`#web`→Tavily 扩展→model-native 的时间线就是挂载点一路下移、覆盖面扩大的过程。Microsoft Scout 提供第三形态镜像：本地 harness 整体挂靠 GitHub Copilot 闭环（烧 Copilot credits、继承模型目录），web research 开箱即用——与 Codex + Azure 把请求指出闭环、工具随之断供恰成镜像，**能力归属跟请求落点走、不跟产品形态走**在两个方向都成立。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.8→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1f563aff
