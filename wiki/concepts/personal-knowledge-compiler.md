---
title: "Personal Knowledge Compiler"
created: "2026-04-13"
updated: "2026-12-06"
tags:
  - wiki
  - concept
  - knowledge-management
  - obsidian
  - omc
aliases:
  - "Knowledge Management"
  - "知识管理"
  - "个人知识编译器"
  - "PKC"
related:
  - "[[llm-wiki]]"
  - "[[notion-as-ai-layer]]"
  - "[[spatial-intelligence]]"
  - "[[graph-engineering]]"
  - "[[graphrag]]"
---

# Personal Knowledge Compiler

## 摘要

个人知识编译器（PKC）是将日记/笔记/文章通过 LLM 编译为结构化知识库的实践。核心洞察：日记按时间线写但按主题消费，存在根本性结构错配。Karpathy 的 LLM Wiki 模型将 LLM 视为知识维护者（像 Wikipedia 编辑）而非问答者——"RAG = search, LLM Wiki = writing a book"。

## Claims

### Claim: 日记存在写入与消费的结构错配
- **ID**：personal-knowledge-compiler-c01
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 写后即沉：wiki/concepts/personal-knowledge-compiler.md）

> 日记按时间线写但按主题消费，线性增长没有网络效应，大多笔记"写后即沉"。

### Claim: LLM Wiki 模型——LLM 是维护者不是问答者
- **ID**：personal-knowledge-compiler-c02
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 'RAG = search'：wiki/concepts/llm-wiki.md、wiki/decisions/wiki-over-rag-for-personal-knowledge.md）

> "RAG = search, LLM Wiki = writing a book"。Karpathy 模型。

### Claim: 知识碎片化问题及解法
- **ID**：personal-knowledge-compiler-c03
- **来源**：[[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：OMC wiki 与 vault 并存问题已由 vault 的 wiki/ 目录取代（CLAUDE.md 当前以 wiki/ 为唯一存储）；wiki/decisions/wiki-over-rag-for-personal-knowledge.md

> **现行结论（2026-11-07 修订）**：该解法已落地，当前 wiki/ 为唯一知识存储，不再使用 .omc/wiki
>
> 以下为原记录：
> OMC Wiki（.omc/wiki/）与 Obsidian vault（Notes/）并存导致同一概念可能存在两处。解法：将 LLM Wiki 概念直接整合到 Obsidian vault 的 wiki/ 目录。

### Claim: PKC 四层知识模型——Concept/Method/Decision/Typed Relations
- **ID**：personal-knowledge-compiler-c04
- **来源**：[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：wiki/index.md 当前规模已远超 40 concepts + 8 methods + 4 decisions；CLAUDE.md 与近期 commit 显示已有学习路径等新层级

> **现行结论（2026-11-07 修订）**：规模数字改为引用当前 wiki/index.md 的统计，或标注'2026-04-13 时点'
>
> 以下为原记录：
> PKC 从单一概念层演进为四层模型：Concept（What）→ Method（How）→ Decision（Why）→ Typed Relations（How connected）。每层解决不同类型的知识问题：概念页记录声明式知识，方法页记录步骤化过程知识，决策页记录选型论证，8 种类型化关联记录知识间的语义关系。当前规模：40 concepts + 8 methods + 4 decisions + ~160 claims。

### Claim: 五项高维度改进构成 PKC 持续演进机制
- **ID**：personal-knowledge-compiler-c05
- **来源**：[[2026-04-13-周一]]
- **首次出现**：2026-04-13
- **最近更新**：2026-04-13
- **置信度**：0.7
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 PKC 改进、类型化关联：wiki/concepts/personal-knowledge-compiler.md）

> 实践反馈闭环（方法→实践→置信度回写）、知识成熟度模型（6维度×4级别）、Why/决策层、类型化关联（8种）、跨切面查询（6种查询类型）——五项改进将 PKC 从"提取→记录"升级为"提取→验证→演进→查询"的完整知识管理循环。

### Claim: 知识图谱可视化让 PKC 从文本走向交互式图谱
- **ID**：personal-knowledge-compiler-c06
- **来源**：[[2026-04-15-周三]]
- **首次出现**：2026-04-15
- **最近更新**：2026-12-02
- **置信度**：0.7
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 修订——依据：wiki/wiki-graph.json 与 wiki/visualizer 目录存在，可视化持续使用；53 节点/141 关联/180 Claims 为 4 月时点
- **时点数字（2026-12-01）**：188 节点、878 条边、1161 条 Claim，边分九种类型（实现、基础、扩展、约束、对比、组成部分、使用、产出、解决）；网站图谱按关系类型上色，选中节点在右侧列出其 Claim 的置信度、状态与来源（[[Obsidian里的三种知识图谱]]）

> **现行结论（2026-11-07 修订）**：规模数字标注为 2026-04-15 时点，或更新为当前 export-graph 统计
>
> 以下为原记录：
> 通过 Python 导出脚本（wiki → JSON）+ React 力导向图（react-force-graph-2d），PKC 的 53 个节点、141 条关联、180 条 Claims 可在浏览器中交互式浏览。部署到 GitHub Pages 后可随时访问，不依赖本地环境。这是 PKC 从"编译知识"到"可视化知识生态"的关键一步。

### Claim: 一个维护良好的 wikilink vault 已经是 80% 的 GraphRAG 索引——实体消解从构造上解决、索引成本为零
- **ID**：personal-knowledge-compiler-c07
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-08-16
- **置信度**：0.8
- **状态**：active
- **证据类型**：理论（长效）
- **复核**：2026-11-07 长效——依据：库内无矛盾（查过 wikilink、GraphRAG、实体消解：Notes/ 中 Graph-Engineering 文章）；33,000 美元为引用的第三方估算，未复核

> The AI Operator（2026-07-21）的核心洞察：GraphRAG 抽取管道花掉的大部分工程预算，是在恢复 wikilink 免费给你的东西。① **实体消解从构造上解决**——写下 `[[ADR-007]]` 的瞬间消解就完成了，零模糊合并、零复合误差（对照自动抽取：判定 "Dr. John Smith"/"J. Smith"/"John" 同一节点的错误率沿跳数乘法复合，每跳 95% 准确率 5 跳链只剩 77% 可信）；② **索引成本为零**——图在写入时构建，没有"每 chunk 一次 LLM 调用"的账单（对照 Microsoft GraphRAG 单个大型企业数据集约 33,000 美元索引估算，其修正版 LazyGraphRAG 把索引成本降到 0.1% 印证：便宜的结构图 + 查询时聪明遍历拿到大部分价值）。Graphiti（arXiv 2501.13956）的双时间线方案（"facts expire, not die"——新信息矛盾旧边时不删除而是关闭有效区间）正是 PKC Claims 的 outdated/stale 生命周期语义的图数据库实现。

### Claim: PKC 站在全球空白的 gap 中——typed edges + 时间演替都在做，缺的是类型化边 linter 与 typed vs untyped 检索 eval
- **ID**：personal-knowledge-compiler-c08
- **来源**：[[Graph-Engineering的三重含义]]
- **首次出现**：2026-08-07
- **最近更新**：2026-08-16
- **置信度**：0.75
- **状态**：stale
- **证据类型**：实测经验
- **复核**：2026-11-07 待定——依据：'全球空白'依赖 2026-07 时点的全网检索，本轮未重新检索；原文已记录作者一周后补了 linter

> 截至 2026 年 7 月全世界没人做过的两样：① **类型化边的 linter**（校验未知类型、悬空目标、缺失逆关系、矛盾环）——零工具（The AI Operator 作者一周后在 obsidian-second-brain 补了 linter，eval 仍空缺）；② **类型化 vs 非类型化检索的对照 eval**——没有任何已发表证据证明 typed links 可度量地改善 agent 回答，零命中。现有工具全缺一条腿：Basic Memory 类型是自由字符串无校验、Breadcrumbs 有真图工程但无 AI 接口、Penfield 把图路由进自家云。本 vault 的 8 种类型化关系 + Claims 置信度/生命周期恰好站在 gap 里，差的正好是那两块——关系类型校验器（现靠 agent 自觉遵守 schema；08-08 hygiene 报告 grounds 反向三轮三中，正是缺 linter 的实证）与检索质量 eval。这两项是 PKC 的候选差异化工作项。旁证（loop-weekly 08-09）：Karpathy LLM Wiki 社区插件与 obsidian-wiki 同周上架，PKC 进入"有竞品可对照"阶段，linter + eval 是当前仍独有的差异化点。

### Claim: 获取前端与编译后端分离——Codex 管拿回来、Claude Code 管知识化，交接走落盘协议
- **ID**：personal-knowledge-compiler-c09
- **来源**：[[Computer-Use与Browser-Use系列五：最佳实践]]
- **首次出现**：2026-08-29
- **最近更新**：2026-11-07
- **置信度**：0.8
- **状态**：active
- **证据类型**：实测经验
- **复核**：2026-11-07 确认——依据：库内无矛盾（inbox/codex 协议已写入 CLAUDE.md Codex Handoff，与分工描述同向）

> PKC 管线四环（获取→落盘→编译→检索）中最痛的获取环由 Codex 原生浏览器能力承接（登录页面/字幕导出/搜索汇总），编译环留在 Claude Code（vault 规则、agent 路由、wiki schema、loop engineering 是多年 harness 资产，不随获取工具切换）。分工的工程落地是 **inbox/codex 交接协议**（commit 71025b3）：Codex 按约定落盘 `status: raw` 完整问答，Claude Code 取料成文后回写 `processed` + output 溯源——已在 Computer Use 系列六成文中首次走通全链路。这不是二选一，而是按环节用所长：不同 harness 有不同原生能力禀赋，路由到擅长的环节。

### Claim: Spatial Memory 的数据库式消费与"编译一次、持续查询"同构——知识编译原则的空间域实例
- **ID**：personal-knowledge-compiler-c10
- **来源**：[[空间智能系列02：显式与隐式空间表达]]
- **首次出现**：2026-09-20
- **最近更新**：2026-09-25
- **置信度**：0.65
- **状态**：active

> Spatial Memory（3D+语义+时间的可查询数据库）的消费方式：Agent 发空间查询 `objects where class=camera` 直接出答案，而不是让 VLM 把 500 张历史图像重看一遍——与 PKC"知识编译一次保持最新、不在每次查询时重新推导"是同一原则：把昂贵的一次性构建（重建/提取）与廉价的高频查询分离。跨域旁证：编译式知识管理的适用条件是查询频率 ≫ 更新频率，空间域（机器人持续查地图）与知识域（wiki 持续被检索）都满足。

### Claim: PKC 的风险是让 AI 替我消化——要防三件事：确认偏差（批准了却讲不出来）、只记录不应用、先问 AI 再思考；对策是无参考解释测试、记录知识在哪里被用过、先写下自己的判断再让 AI 补盲区
- **ID**：personal-knowledge-compiler-c11
- **来源**：[[与AI相处之道：从工具到认知伙伴]]
- **首次出现**：2026-05
- **最近更新**：2026-11-16
- **置信度**：0.6
- **状态**：active
- **证据类型**：实测经验

> 分水岭不在会不会用 AI，而在用它逃避思考还是加速思考（引子：Mark Cuban 的"两种用 AI 的人"，以及"专业幻觉"——AI 让人感觉更能干、底层能力却在流失）。PKC 做得对的：日记 → 提取 → 结构化 → 人工审核，自己是主体；每条 Claim 有来源、置信度、状态，是"我的知识系统"；用 harness 约束 AI；有冲突检测与演进的闭环。要改进的三项：① 确认偏差——几百条 Claim 有多少能脱口讲清？每周挑 3~5 条做不看 wiki 的解释测试（`wiki/paths` 的学习路径题库就是这件事的实现）；② 只进不出——给重要概念记录何时何处实际用过，否则是"高级收藏"；③ 顺序——重要主题先花 15 分钟写下"我已知道什么、初步判断是什么"，再用 AI 扩展。

### Claim: wiki 图谱的边全部来自自己写过的东西，只能反映"已经想到的联系"——这是编译式知识库的结构性局限，补法是让外部文献共现提示候选边、由自己定关系类型
- **ID**：personal-knowledge-compiler-c12
- **来源**：[[Obsidian里的三种知识图谱]]
- **首次出现**：2026-12-01
- **最近更新**：2026-12-06
- **置信度**：0.5
- **状态**：active
- **复核**：2026-12-06 漂移复核——来源文章 12-03 只补了 Galaxy View 截图与对比表一列，结论不变
- **证据类型**：理论

> 与 Graph View 比，wiki 图谱能说"它们是什么关系、凭什么这么说、有多大把握"（导出脚本只读概念、方法、决策三类页，解析节点、边的类型与描述、每条 Claim 的置信度）；但它看不到自己没写过的联系。补法与边界见 [[graph-engineering]] 的"候选边"Claim：外部共现只说明值得看一眼，不能直接进图，也不把生成的文件并进 vault。

## 冲突与演进

- 2026-12-06：与新建的 [[graphrag]] 互指 `contrasts`；"边只来自自己写过的东西"一条漂移复核，结论不变。
- 2026-12-02：《Obsidian 里的三种知识图谱》补"边只来自自己写过的东西"这一局限；"知识图谱可视化"Claim 补 12-01 时点数字。
- 2026-11-16：完备性补抽 [[与AI相处之道：从工具到认知伙伴]]，新增 1 条 Claim。
- 2026-08-30：注入获取/编译分工 Claim（Computer Use 系列五 + inbox/codex 协议实际走通）。
- 2026-08-16：Graph Engineering 讨论把 PKC 置入 GraphRAG 坐标系——wikilink vault=80% 图索引、PKC 位于 linter+eval 全球空白 gap 中。4 月的基础 Claims 维持 stale，等 PKC 系列新文复核。
- 2026-11-07：/revalidate 全库复核（证据分类）——长效 4、待定 1、确认 1

## 关联概念

- [[llm-wiki]] — `implements` PKC 是 LLM Wiki 的实践方法论
- [[notion-as-ai-layer]] — `contrasts` Notion 在知识管理中的替代方案
- [[graphrag]] — `contrasts` 九类关系各带描述、自己写出来的图 vs 模型抽取、关系无类型的图
- [[spatial-intelligence]] — `contrasts` Spatial Memory 的"数据库式消费"与 PKC"编译一次持续查询"是同一原则在空间域与知识域的两个实例

## 来源日记

- [[与AI相处之道：从工具到认知伙伴]] — 用 AI 学习还是用 AI 偷懒，以及 PKC 自评
- [[PKC系列01：从日记到知识库|从日记到知识库：Obsidian × oh-my-claudecode × LLM Wiki 的个人知识编译实践]] — PKC 实践文章
- [[2026-04-13-周一]] — 四层知识模型演进、五项高维度改进实施
- [[Graph-Engineering的三重含义]] — wikilink vault=80% GraphRAG 索引、实体消解从构造上解决、linter+eval 全球空白 gap
- [[Obsidian里的三种知识图谱]] — 与 Graph View、autograph 的分层对比，图谱现状数字与结构性局限
