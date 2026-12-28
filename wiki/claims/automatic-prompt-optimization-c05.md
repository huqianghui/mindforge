---
title: "APO 的 critic/editor 元提示词全部用 POML 写成——表示层与优化层正交互补"
id: automatic-prompt-optimization-c05
tags:
  - wiki
  - claim
---

### Claim: APO 的 critic/editor 元提示词全部用 POML 写成——表示层与优化层正交互补
- **ID**：automatic-prompt-optimization-c05
- **关于**：[[automatic-prompt-optimization]]
- **来源**：[[POML深度解析]]
- **首次出现**：2026-07-14
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-14｜支持｜[[POML深度解析]]
  - 官方文档｜2026-12-28｜限定｜[agent-lightning v0.3.0 源码 apo.py 与 prompts/*.poml](https://github.com/microsoft/agent-lightning/tree/v0.3.0/agentlightning/algorithm/apo)｜3 个 critic + 2 个 editor 的 .poml 变体、random.choice 抽取、poml.poml 渲染均核到
  - 官方文档｜2026-12-28｜限定｜[agent-lightning v1.0.4 README](https://github.com/microsoft/agent-lightning/blob/v1.0.4/README.md)｜v1.0 完全重构，旧版见 v0.x 分支；v1.0.4 文件树无 APO
- **复核**：2026-12-28 修订——依据：[agent-lightning v0.3.0 源码 apo.py 与 prompts/*.poml](https://github.com/microsoft/agent-lightning/tree/v0.3.0/agentlightning/algorithm/apo)、[agent-lightning v1.0.4 README](https://github.com/microsoft/agent-lightning/blob/v1.0.4/README.md)

> agent-lightning 0.x（核对至 v0.3.0；v1.0 重构后 APO 已不在主线，旧版保留在 v0.x 分支）APO 的两个核心 LLM 角色的元提示词不是硬编码字符串，而是随包分发的 `.poml` 文件（`agentlightning/algorithm/apo/prompts/`）：`text_gradient_variant01~03.poml`（3 个 critic 变体）+ `apply_edit_variant01~02.poml`（2 个 editor 变体），每轮迭代 `random.choice` 抽取。POML（微软开源提示词标记语言，"HTML+CSS"范式）的卖点在此全部用上：`<cp for>` 循环按结构块嵌入多条 rollout 实验、`<object data>` 挂深层 JSON traces、`whiteSpace="pre"` 保护被优化 prompt 的原始格式不被模板系统污染（格式本身可能就是被优化的变量——直击 format sensitivity）。另一层面：APO 优化对象 `PromptTemplate` 的 `engine` 字段把 `poml` 与 `jinja`/`f-string` 并列为一等公民（但 `format()` 尚只实现 f-string 路径，声明先行、实现跟进）。哲学上 DSPy 认为人不该写 prompt（prompt 是编译产物）、POML 认为人要像写 HTML 一样写 prompt——两条路线在 agent-lightning 里合流：被优化的 prompt 和优化器自己的 meta-prompt 都可以是 POML。**POML 是表示层（管写得好维护），APO 是优化层（管写得效果好），正交互补**。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.85→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0ca2afe2
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-07-14→2026-12-28；复核 2026-11-07 待定——依据：依据：POML 元提示词为 agent-l…→2026-12-28 修订——依据：[agent-lightning v0.3…；新增证据 官方文档/限定、官方文档/限定；引文改写｜状态 stale→active｜修订：POML 元提示词事实在 v0.3.0 源码里逐项核到；但 v1.0 起仓库已无 APO 与 prompts 目录，旧版保留在 v0.x 分支，Claim 需写明版本范围。｜校验 9004d4af
