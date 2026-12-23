---
title: "LLM Wiki 模型——LLM 是维护者不是问答者"
id: personal-knowledge-compiler-c02
tags:
  - wiki
  - claim
---

### Claim: LLM Wiki 模型——LLM 是维护者不是问答者
- **ID**：personal-knowledge-compiler-c02
- **关于**：[[personal-knowledge-compiler]]、[[llm-wiki]]、[[wiki-over-rag-for-personal-knowledge]]
- **关于关系**：[[personal-knowledge-compiler]] `implements` [[llm-wiki]]；[[llm-wiki]] `grounds` [[wiki-over-rag-for-personal-knowledge]]
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **最近核实**：2026-04-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-04-13｜支持｜[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
  - 著作｜2026-04-13｜支持｜[LLM Wiki（Karpathy）](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)｜模型提出者原文
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 'RAG = search'：wiki/concepts/llm-wiki.md、wiki/decisions/wiki-over-rag-for-personal-knowledge.md）

> "RAG = search, LLM Wiki = writing a book"。Karpathy 模型。

> 2026-12-23 合并重复 Claim：personal-knowledge-compiler-workflow-c02、wiki-over-rag-for-personal-knowledge-c02 并入本条（同一论断），来源、证据与「关于」已合并。

## 修改记录

- 2026-12-23 11:54｜迁移（第 5 批）｜证据类型 理论（长效）→（删）；时效类别 （无）→理论与方法；新增证据 推断/支持、著作/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 8f12b77a
- 2026-12-23 11:54｜Claude Code（合并重复）｜关于 personal-knowledge-compiler、llm-w…→personal-knowledge-compiler、llm-w…；引文改写｜不变｜同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt｜校验 fcbdc2f8
- 2026-12-23 13:02｜Claude Code（合并修复）｜关于关系 personal-knowledge-compiler `implem…→personal-knowledge-compiler `implem…｜不变｜合并重复时漏并被删条目的「关于关系」，从 git 历史取回补上｜校验 9cb7e937
- 2026-12-23 14:53｜人工（用户裁决，Claude Code 执行）｜关于 personal-knowledge-compiler、llm-wiki、pe…→personal-knowledge-compiler、llm-wiki、wi…；关于关系 personal-knowledge-compiler `implements…→personal-knowledge-compiler `implements…｜不变｜同义词合并：personal-knowledge-compiler-workflow 是 04-13 引入方法类时照着复制出的同一件事，并入 personal-knowledge-compiler；它的 grounds llm-wiki 方向写反，已由 PKC implements llm-wiki 表达，不迁入｜校验 cf35fc50
- 2026-12-23 15:12｜人工（用户裁决，Claude Code 执行）｜关于关系 personal-knowledge-compiler `implements…→personal-knowledge-compiler `implements…｜不变｜「关于关系」随边的方向修正一起改：关系方向规则：按用户裁决的清单删掉写反的重复边、把写反方向的边改成由概念指向决策（wiki/_relations.md「约束与校验」）｜校验 7f2d38d8
