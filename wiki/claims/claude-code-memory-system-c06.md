---
title: "压缩之后不是所有指令都还在——根目录 CLAUDE.md、MEMORY.md 索引与无 paths 的 rules 从磁盘重新注入；子目录 CLAUDE.md、带 paths 的 rules 会丢到下次按需重载，必须长期生效的规则不能放在后者"
id: claude-code-memory-system-c06
tags:
  - wiki
  - claim
---

### Claim: 压缩之后不是所有指令都还在——根目录 CLAUDE.md、MEMORY.md 索引与无 paths 的 rules 从磁盘重新注入；子目录 CLAUDE.md、带 paths 的 rules 会丢到下次按需重载，必须长期生效的规则不能放在后者
- **ID**：claude-code-memory-system-c06
- **关于**：[[claude-code-memory-system]]
- **来源**：[[Claude-Code系列05：六层记忆体系]]
- **首次出现**：2026-04-13
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-04-13｜支持｜[[Claude-Code系列05：六层记忆体系]]
  - 官方文档｜2026-04-13｜支持｜[code.claude.com/docs/en/memory](https://code.claude.com/docs/en/memory)｜压缩后重新加载哪些记忆
  - 官方文档｜2026-12-28｜限定｜[Explore the context window](https://code.claude.com/docs/en/context-window.md#what-survives-compaction)｜skill 描述列表重建重载（v2.1.304+）；子目录 CLAUDE.md 与带 paths 的 rules 按需重载；项目根 CLAUDE.md、无 paths 的 rules、auto memory 从磁盘重载
  - 官方文档｜2026-12-28｜限定｜[How Claude remembers your project](https://code.claude.com/docs/en/memory.md#import-additional-files)｜import 最大深度四跳
  - 官方文档｜2026-12-28｜支持｜[Skills](https://code.claude.com/docs/en/skills.md)｜调用过的 skill 每个保留前 5,000 token，合计 25,000，最旧的先丢
- **复核**：2026-12-28 修订——依据：[Explore the context window](https://code.claude.com/docs/en/context-window.md#what-survives-compaction)、[How Claude remembers your project](https://code.claude.com/docs/en/memory.md#import-additional-files)、[Skills](https://code.claude.com/docs/en/skills.md)

> **原论断**：压缩之后不是所有指令都还在——根目录 CLAUDE.md、用户级 CLAUDE.md、MEMORY.md 索引与无 paths 的 rules 从磁盘重新注入；子目录 CLAUDE.md、带 paths 的 rules、skill 描述列表会丢，必须长期生效的规则不能放在后者
>
> **修订说明（2026-12-28 修订）**：原来把 skill 描述列表归入"压缩后丢失"并作为不要依赖的对象；官方现在说它会重建重载，只剩子目录 CLAUDE.md 与带 paths 的 rules 是按需重载；同时去掉未核到的"用户级"说法。
>
> 以下为原记录：
>
> 加载策略：CLAUDE.md 全文常驻、`@import` 启动时全量展开（最多 4 跳）；MEMORY.md 只加载前 200 行 / 25KB，主题文件不加载，由模型用 Read 按需读；skill 启动时只加载一行描述（合计约 450 tokens），调用时才展开全文。压缩时：根目录 CLAUDE.md、MEMORY.md 索引、无 `paths:` 的 rules 从磁盘重新注入（用户级 CLAUDE.md 官方文档未明说）；子目录 CLAUDE.md 与带 `paths:` 的 rules 丢失，下次读到匹配文件才重载；skill 描述列表早期版本丢失，v2.1.304 起由当前 skills 重建后重载；已调用的 skill 正文重新注入但有上限（每个 5K、合计 25K，最旧的先丢）。多层 CLAUDE.md 是拼接而不是语义合并——确定性优于智能性，代价是没有去重、没有条件加载。产品行为会随版本变化，具体数字以官方文档为准。

## 修改记录

- 2026-12-23 11:46｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.7→0.75；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 423912d8
- 2026-12-28 16:57｜/revalidate｜论断 压缩之后不是所有指令都还在——根目录 CLAUDE.md、用户级 CLAUDE…→压缩之后不是所有指令都还在——根目录 CLAUDE.md、MEMORY.md …；最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Explore the context …；新增证据 官方文档/限定、官方文档/限定、官方文档/支持；引文改写｜状态 stale→active｜修订：官方文档当前写明 skill 描述列表压缩后会重建并重载（v2.1.304 起），"skill 描述列表丢失"已不成立；@import 深度现为四跳而非 5 层；"用户级 CLAUDE.md 压缩后重注入"官方文档未明说。｜校验 921c1152
