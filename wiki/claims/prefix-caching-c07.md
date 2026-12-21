---
title: "GPT-5.6 把 prompt caching 变为一等机制——控制权/计费/报告三换轨，128N 是报告取整口径而非放置规则"
id: prefix-caching-c07
tags:
  - wiki
  - claim
---

### Claim: GPT-5.6 把 prompt caching 变为一等机制——控制权/计费/报告三换轨，128N 是报告取整口径而非放置规则
- **ID**：prefix-caching-c07
- **关于**：[[prefix-caching]]
- **来源**：[[Prompt-Cache系列01：两代缓存框架对比]]
- **首次出现**：2026-09-13
- **最近更新**：2026-11-24
- **置信度**：0.8（官方文档 2026-09-13 抓取 + Azure gpt-5.6-luna 实测印证）
- **状态**：active
- **证据类型**：产品与服务
- **复核**：2026-11-24 修订——依据：[Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)（现行版：GPT-5.6+ 默认 30 分钟寿命写入 1.25×，Responses API 可选 12 小时寿命写入 2.5×；读取多数模型 0.1×、GPT-6.2 Astra / Sol 与 GPT-6.1 Sol / Terra 为 0.05×；每请求最多四个写入槽位、implicit 占一个；`cached_tokens` 5.6+ 报精确 eligible 边界、更早模型向下取整到 128 倍数）

> 服务化封装层的两代框架分野（GPT-5.6 前后）体现为三个换轨：**控制权**——从服务按固定间隔（GPT-5.5 为 2,048 tokens）自动放断点，变为开发者可用 `prompt_cache_breakpoint` 显式指定（每请求最多 4 个写入槽位，implicit 断点占其一）或 implicit 模式在最新 eligible 消息末尾放断点；**计费**——写入从免费变为单独计费（默认 30 分钟寿命 1.25×；Responses API 可选 12 小时寿命 2.5×），读取 0.1×（GPT-6.2 Astra / Sol、GPT-6.1 Sol / Terra 为 0.05×）；**报告**——`cached_tokens` 从向下取整 128 倍数变为精确 eligible 边界。旧"128N"规律是**报告取整口径**，不是断点放置规则、更不是图片计量规则——GPT-5.6+ 上隐式缓存同样非 128N（实测读取值 5,677/5,678/4,797 无一是 128 倍数）。两代的本质差别是切分依据：旧框架**按 token 计数切**（结构无关，边界可落消息中间），新框架**按内容结构切**（eligible 消息末尾或显式 content block 边界）——代价是结构敏感：原地扩写一条旧消息会让缓存端点从"消息末尾"变"消息中间"而失效，这在旧框架反而不是问题。混用两代经验是实际排错中最常见的坑。
