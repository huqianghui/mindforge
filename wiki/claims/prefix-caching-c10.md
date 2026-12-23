---
title: "隐式断点的结构敏感性与 API 层分叉——\"共享前缀≠缓存前缀\"的多模态实测复刻，API 是缓存能力差异的独立变量"
id: prefix-caching-c10
tags:
  - wiki
  - claim
---

### Claim: 隐式断点的结构敏感性与 API 层分叉——"共享前缀≠缓存前缀"的多模态实测复刻，API 是缓存能力差异的独立变量
- **ID**：prefix-caching-c10
- **关于**：[[prefix-caching]]
- **来源**：[[Prompt-Cache系列03：Luna图文缓存实测]]
- **首次出现**：2026-09-13
- **最近更新**：2026-11-24
- **最近核实**：2026-11-24
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-09-13｜支持｜[[Prompt-Cache系列03：Luna图文缓存实测]]｜n=1899 次请求
  - 官方文档｜2026-11-24｜支持｜[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)｜现行版断点文档只围绕 Responses API
  - 推断｜2026-11-24｜限定｜作者判断｜Chat 图文异常未获厂商根因确认，限本资源本部署
- **复核**：2026-11-24 确认——依据：[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching) 现行版仍只围绕 Responses API 写断点，通篇未提 Chat Completions；[Prompt cache diagnostics](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics) 写明"Diagnostics are available in the Responses API for GPT-5.6 and later"。Chat 图文异常仍无厂商根因，措辞纪律不变，置信度不动

> 客户"固定长文字+每次新图"零命中要分两层剥离。**第一层是机制预期非 bug**：一条 user 消息内「文字块+图片块」结构下，唯一的隐式断点在消息末尾（图片之后），文字/图片交界处没有 lookup 边界——请求写入的是「文字+图A」整体，换图即在分叉点之前查无可查，这是官方 Gotcha #1（共享前缀≠缓存前缀）的多模态版本。修复实证：user 位置固定文字打显式断点把命中从 **0/69 拉到 62/68**；或把固定文字放进 developer/system 消息（初始连续 developer 块末尾是天然 lookup 边界，10~11/12 命中）。**第二层才是异常**：施加同样修复后 Responses API 行为与机制预测严丝合缝，而 **Chat API 在本资源全部修复配置下依然全零**（新图 0/421；串行 15s 复测 0/144 且 explicit 组连写入都为 0），同资源纯文字两轮 Chat 正常（44/48）、同图重复正常——**API 层是缓存能力差异的独立变量**：官方 GPT-5.6+ 断点/诊断文档通篇围绕 Responses 写，Chat 对图文消息断点语义是否完整实现文档未明说。定性措辞纪律：只能说"本资源/本部署持续复现、疑似实现或部署差异、待厂商确认"，不能推广为"Chat 缓存不可用"或"所有 Azure 部署都有此问题"。配套排查工具 `prompt_cache_diagnostics`（九种 miss 原因枚举）在本资源实测 6/6 字段整体缺失，能力差异同样待服务方确认。

## 修改记录

- 2026-12-23 10:52｜迁移（试跑）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持、推断/限定｜等级 （无）→已验证；置信度 0.75（1,899 次请求实测；Chat 图文异常未获厂商根因确认，限本资源本部署）→0.9｜按 wiki/_scoring.md 整理证据项，等级由脚本计算｜校验 bc010d93
