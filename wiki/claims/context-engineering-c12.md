---
title: "空间本身也可以是上下文——Huabu 把节点的位置、大小、分组（Frame）和连线一起交给 Agent，Agent Node 放进哪个 Frame 就从那里出发理解任务，不用再写\"请参考以下材料\""
id: context-engineering-c12
tags:
  - wiki
  - claim
---

### Claim: 空间本身也可以是上下文——Huabu 把节点的位置、大小、分组（Frame）和连线一起交给 Agent，Agent Node 放进哪个 Frame 就从那里出发理解任务，不用再写"请参考以下材料"
- **ID**：context-engineering-c12
- **关于**：[[context-engineering]]
- **来源**：[[PKC系列03：Huabu与知识库的研究工作台]]
- **首次出现**：2026-12-11
- **最近更新**：2026-12-13
- **最近核实**：2026-12-13
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-12-13｜支持｜[microsoft.com/en-us/research/articles/huabu?lang=z](https://www.microsoft.com/en-us/research/articles/huabu?lang=zh-cn)
  - 官方文档｜2026-12-13｜支持｜[microsoft.github.io/Huabu/docs/work-with-ai](https://microsoft.github.io/Huabu/docs/work-with-ai)
  - 推断｜2026-12-11｜支持｜[[PKC系列03：Huabu与知识库的研究工作台]]
- **复核**：2026-12-13 核对一致——依据：微软研究院《从线性对话到二维协作，Huabu 探索 Agent 时代的"新桌面"》（"在Huabu里，位置是信息，大小也是信息，和谁放在一起同样是信息"；Agent 读取周边节点并沿连线获取关联素材）https://www.microsoft.com/en-us/research/articles/huabu?lang=zh-cn ；Huabu 手册 Work with AI（"Huabu sends references to the nodes you select, and the AI can inspect their content and the surrounding Space"；"Put the Agent Node inside the Frame you want it to understand"；Chat 只读、Agent 可建改移连删、改动进审查卡片可逐条 Keep / Revert）https://microsoft.github.io/Huabu/docs/work-with-ai

> 线性对话里想让 AI 聚焦某些素材，要手动复制、标注范围；空间上下文让选区、邻近和连线承担了指代。这和"上下文不是越多越好，而是边界清楚"一致——一个 Frame 就是一次任务的上下文边界。Obsidian Canvas 早有空间摆放，Huabu 多出来的是两件事：Agent 能把布局当上下文读，Agent 对画布的每处改动都能审查。

## 修改记录

- 2026-12-23 12:13｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、官方文档/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 9bbeab7c
