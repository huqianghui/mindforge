---
title: "prompt-optimizer 是 L1 典型实现——除单次改写外，还支持测试、评估和版本历史等功能"
id: prompt-optimization-maturity-ladder-c04
tags:
  - wiki
  - claim
---

### Claim: prompt-optimizer 是 L1 典型实现——除单次改写外，还支持测试、评估和版本历史等功能
- **ID**：prompt-optimization-maturity-ladder-c04
- **关于**：[[prompt-optimization-maturity-ladder]]
- **来源**：[[Prompt优化系列02：成熟度阶梯]]
- **首次出现**：2026-07-30
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-07｜支持｜[github.com/linshenkx/prompt-optimizer](https://github.com/linshenkx/prompt-optimizer)｜官方仓库
  - 官方文档｜2026-11-07｜支持｜[github.com/linshenkx/prompt-optimizer/releases](https://github.com/linshenkx/prompt-optimizer/releases)｜官方仓库
  - 推断｜2026-07-30｜支持｜[[Prompt优化系列02：成熟度阶梯]]
- **复核**：2026-11-07 修订——依据：依据：GitHub linshenkx/prompt-optimizer README 与 Releases https://github.com/linshenkx/prompt-optimizer https://github.com/linshenkx/prompt-optimizer/releases

> **原论断**：prompt-optimizer 是 L1 典型实现——meta-prompt 模板驱动单次改写，模板分语言不分模型
>
> **修订说明（2026-11-07 修订）**：L1 定位成立。但它已不止“单次改写”：现在支持测试、评估、收藏版本历史、图像模板、高级模板（消息数组）和 Prompt Garden 来源；“内置模板只分语言不分模型”本轮未能从 README 核实。
>
> 以下为原记录：
> 工作流是"原始 prompt + 优化模板（meta-prompt）→ 优化器 LLM → 改写后 prompt"的一次指令化改写。优化模板不是被优化对象，而是指挥优化器如何改写的指令（如 `general-optimize` 约 70 行结构化改写指令，按 Role/Profile/Skills/Rules/Workflows 骨架重组）。内置模板只分语言（zh/en）不分模型——Claude 偏好 XML tags、GPT/Gemini 各有官方风格，这类差异未覆盖，是它相对粗糙的一点。区分 system prompt（长期资产、影响所有请求、需部署控制权）与 user prompt（一次性）两个优化入口。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 89db7216
- 2026-12-23 15:37｜Claude Code（用户授权）｜论断 prompt-optimizer 是 L1 典型实现——meta-prompt…→prompt-optimizer 是 L1 典型实现——除单次改写外，还支持测…；引文改写｜不变｜含义修订：标题改为复核时写下的现行结论，原论断留在引文里｜校验 e07a2566
