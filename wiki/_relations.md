---
title: "Wiki 关系类型定义"
created: "2026-04-13"
updated: "2026-09-06"
tags:
  - wiki
  - meta
  - relations
---

# Wiki 关系类型定义

> 此文件是 wiki 节点之间关联类型的**单一信源**。所有模板、Agent、命令引用此处定义。
>
> 格式：`- [[page]] — \`relation-type\` 描述`

---

## 关系类型一览

| 类型 | 中文 | 含义 | 常见方向（参考，不强制） |
|------|------|------|----------|
| `implements` | 实现 | A 是 B 的具体实施 | method → concept, method → decision |
| `grounds` | 理论基础 | A 为 B 提供理论支撑 | concept → concept, concept → decision |
| `extends` | 扩展 | A 在 B 基础上扩展或细化 | concept → concept |
| `constrains` | 约束 | A 限制了 B 的选择空间 | concept → decision, concept → method |
| `contrasts` | 对比 | A 和 B 是替代方案或对立概念 | concept ↔ concept |
| `part-of` | 组成 | A 是 B 的组成部分 | concept → concept |
| `uses` | 使用 | A 依赖或使用 B 作为工具/组件 | method → concept, method → tool |
| `produces` | 产出 | A 的结论/决策产出了 B | decision → method, decision → concept |
| `addresses` | 解决 | A 解决/缓解 B 这个问题 | concept → concept, method → concept, decision → concept |

---

## 方向性约定（重要）

一行关联 `- [[B]] — \`type\` 描述` 表示一条**有向边** `当前节点(A) → B`，A 是 source、B 是 target。

**除 `contrasts` 外，其余 8 种关系都是有向的、不对称的**（"A 扩展 B" ≠ "B 扩展 A"）。因此：

1. **有向关系只在 source 侧声明一次**——按各类型的判断标准判定谁是 source（如 `extends` 里"更细化/派生的一方"是 source，`part-of` 里"部分"是 source，`grounds` 里"理论根基"是 source，`uses` 里"使用方"是 source，`addresses` 里"解决方案"是 source）。**禁止**在 target 节点再镜像声明一条同类型反向行——那会在图谱里生成两条矛盾的反向边。
2. **`contrasts` 是唯一双向对称类型**，可以（也建议）在两侧各声明一次，方向无所谓。
3. **可视化如何显示反向**：图谱前端在 target 节点的「入边」区自动以 `source —[类型]→` 的形式展示这条边（来源节点在前、箭头指向本节点），无需在 target 节点写反向行。
4. **需要在 target 节点表达关联**时，靠入边自动展示即可；确需在 target 节点正向声明，则改用语义方向正确的另一类型（如 A `uses` B，则 B 节点不重复写 `uses`）。

判断 source 的速记：读「常见方向」列，箭头**起点**那一侧就是应当声明该行的节点；两端的类不限，但「约束与校验」里禁止的三种组合一定是写反了。

**关于「常见方向」列的补充说明（2026-09-06，对齐实际用例；2026-12-23 列名由「典型方向」改为「常见方向」）**：「关系类型一览」表格的这一列列出的是各类型最初命名时设想的代表性场景（如 `implements`/`uses` 写成 method → concept），但全库实际统计显示**每种类型 concept → concept 都是最常见甚至占多数的方向**（例：`uses` 61 例 concept-sourced vs 18 例 method-sourced；`implements` 37 例 concept-sourced vs 22 例 method-sourced）——这符合预期，因为概念节点数量远超方法 / 决策节点，多数知识演进本就发生在概念之间。判断 source 时**不要被这一列字面的 method/decision 措辞限制**，只需按各类型的判断标准（如 `grounds` 看谁是"理论根基"、`uses` 看谁是"使用方"、`extends` 看谁是"更细化/派生的一方"）确定谁是 source，两侧节点的类不限（concept/method/decision 任意组合）。

---

## 详细说明与示例

### `implements` — 实现

A 将 B 的抽象概念转化为可执行的步骤或方案。

```markdown
## 关联概念（写在方法节点中）
- [[code-reuse-in-agent-era]] — `implements` 此方法实现了该概念的四层防线策略
```

**判断标准**：如果删除 A，B 的概念定义不变，但失去了"怎么做"的指导。

---

### `grounds` — 理论基础

A 是 B 存在的理论依据或认知前提。

```markdown
## 关联概念（写在 llm-wiki 节点中：理论根基是 source）
- [[wiki-over-rag-for-personal-knowledge]] — `grounds` 这个决策的理论基础
```

**判断标准**：如果 A 被推翻，B 的合理性需要重新评估。

---

### `extends` — 扩展

A 在 B 的基础上增加了新的维度、适用范围或深度。

```markdown
## 关联概念（写在概念节点中）
- [[harness-engineering]] — `extends` Context Engineering 是 Harness Engineering 的子集扩展
```

**判断标准**：A 包含 B 的核心内容，但比 B 范围更广或更深。

---

### `constrains` — 约束

A 限制了 B 的可行选项或设计空间。

```markdown
## 关联概念（写在 context-explosion 节点中：施加约束的一方是 source）
- [[spec-driven-vs-methodology-framework]] — `constrains` Context 爆炸限制了框架选型的可行方案
```

**判断标准**：A 的存在让 B 不得不排除某些选项。

---

### `contrasts` — 对比

A 和 B 解决同类问题但采用不同路径，是替代方案或对立观点。

```markdown
## 关联概念（写在决策节点中）
- [[rag-architecture-comparison]] — `contrasts` RAG 与 LLM Wiki 的架构对比
```

**判断标准**：在某个场景下，你需要在 A 和 B 之间二选一。方向是双向的。

---

### `part-of` — 组成

A 是 B 的一个组件、阶段或子系统。

```markdown
## 关联概念（写在概念节点中）
- [[speech-technology-stack]] — `part-of` VAD 是语音技术栈的组成部分
```

**判断标准**：A 不能脱离 B 的上下文独立存在（或独立意义有限）。

---

### `uses` — 使用

A 在执行过程中使用 B 作为工具、框架或依赖组件。

```markdown
## 关联概念（写在方法节点中）
- [[testcontainers]] — `uses` Step 4 集成测试使用 Testcontainers
```

**判断标准**：B 可以被替换为同类工具而不改变 A 的核心逻辑。

---

### `produces` — 产出

A 的决策或流程产出了 B 作为结果。

```markdown
## 关联方法（写在决策节点中）
- [[cascaded-pipeline]] — `produces` 基于此决策选定的级联架构
```

**判断标准**：B 的存在直接源于 A 的结论。如果 A 被推翻，B 需要重新评估。

---

### `addresses` — 解决

A 是针对问题 B 的解决方案或缓解手段。方向是**方案 → 问题**。

```markdown
## 关联概念（写在概念节点中）
- [[context-explosion]] — `addresses` 上下文投影是解决 Context 爆炸的核心机制
```

**判断标准**：B 是一个**问题/痛点/失效**，A 的存在意义就是消解 B。注意与 `constrains` 区分——`constrains` 是"问题限制方案的选择空间"（方向 问题→方案，负向），`addresses` 是"方案化解问题"（方向 方案→问题，正向），两者方向和语义都相反。

---

## 审批、依据与审计（2026-12-23 起）

关联和 Claim 用同一套思路管：**证据只在 Claim 那一层，边的可信度由支撑它的 Claim 算出来；Agent 提议，人批准；每次改动都留记录。** Claim 的证据与等级规则见 [[_scoring]]。

### 边的依据

一条边的依据，是在「关于关系」里指向它的 Claim（`contrasts` 两个方向都算）。脚本按这些 Claim 的等级算出三档，不存进文件、不单独打分：

| 依据 | 条件 |
|---|---|
| 有依据 | 至少一条「可用」或「已验证」的 Claim 支撑 |
| 依据弱 | 只有「待验证」的 Claim 支撑（含还没迁移到证据项的 Claim） |
| 无依据 | 没有 Claim 支撑 |

### 新边怎么进来

新边（上一次提交里没有的）要满足下面两条之一，否则 `claims.py check` 报错：

1. **有 Claim 支撑**：同一次改动里，有一条 Claim 的「关于关系」指向它。Agent 抽取时，边和说明它的 Claim 一起写，就可以直接写进节点；
2. **人工批准**：Agent 没有能说明它的 Claim 时，只能把它写成候选，关联行末尾加 `（候选）`：

```markdown
- [[agent-runtime]] — `uses` 承载层提供沙箱与身份（候选）
```

候选边在图谱里画成虚线，不进统计，不参与「关于关系」以外的计算。人在维护界面上（或用 `claims.py page-edit --actor 人工（…）`）去掉标记就是批准；拒绝就删掉这一行，理由记进节点修改记录。

改边的类型、删除已批准的边，同样要人裁决。

### 存量边

2026-12-23 之前的 928 条边都没有经过审批，其中 684 条没有 Claim 支撑。它们不删、不加标记，作为"存量、未审批"排进维护界面的审批清单，无依据的排在前面。逐条处理时三选一：补一条说明它的 Claim；人工批准；退役（删行，记理由）。

### 节点修改记录

概念、方法、决策节点的文件末尾加「修改记录」小节，格式与 Claim 的修改记录相同（六段：时间｜操作者｜改动｜等级变化｜理由｜校验），记结构上的改动：建页（连同批准建页的人）、改名、增删边、改边类型、批准或拒绝候选边。「等级变化」一段对节点记"—"。

摘要、正文等内容改动不进节点修改记录、不需要审批（git 历史里仍有）；节点里由脚本生成的 Claims 索引也不算改动。

### 谁能改

- **Agent**（Claude Code 里的 knowledge-extractor、knowledge-maintainer、各命令）：改 Claim 文件、改节点的关联行、新建节点，都必须经 `claims.py edit` / `claims.py page-edit`，并如实填操作者；新建节点的理由里写明谁批准建这个节点。直接用编辑工具做这几件事会被 `.claude/hooks/guard-wiki-write.py` 拦下；改节点的摘要和正文不受限制。
- **人**：可以用维护界面，也可以直接在 Obsidian 里改。直接改的，提交时由 `claims.py reconcile` 补记修改记录，操作者记"人工（直接编辑）"。因为 Agent 直接改会被钩子拦住，这个记法才可信。
- **已知缺口**：钩子只拦 Claude Code 的编辑工具。用 shell 命令改文件、或者其他 Agent 工具（如 Codex）改文件，钩子拦不住，会被记成人工直接编辑。企业版由数据库和登录身份解决这个问题。

## 约束与校验（2026-12-23 起）

图谱结构上的规定由 `claims.py check` 机器校验，违规就报错，提交前的钩子会拦下这次提交；怎么改由负责人裁决。

- **负责人**：个人版只有一个作者，所有节点、关系和术语口径的负责人默认是本人，不另设字段。多人共写时再按领域指定负责人。
- **层级不成环**：`part-of` 和 `extends` 是层级关系，沿同一类型一路走下去不能回到起点。成环说明环上至少有一条边方向写反或类型用错，`check` 报出整个环，由负责人判断改哪一条。`uses`、`grounds` 等不算层级，互相依赖是正常的，不查环。
- **同义词合并**：一个术语只对应一个节点。`wiki/scripts/synonyms.py` 把每个节点的 slug、标题（括号里的别称拆开）和别名归一化后比较，列出同名（同一个名字落在两个节点上）和近名（名字高度相似）的候选对；`claims.py check` 对同名给出警告。负责人逐对裁决三选一：
  - **合并**：保留 Claim 和引用多的那个节点，用 `wiki/scripts/merge-nodes.py <保留> <并掉>` 先出草稿、核对后加 `--apply`：迁入别名、保留节点没有的章节、关联、来源与演进记录，Claim 的「关于」「关于关系」和全库链接改指保留节点，证据项的出处按"标失效 + 追加"改指；判定为错边的用 `--skip-edge 类型:目标` 不迁入。被并掉的 slug 登记在 `wiki/scripts/retired-pages.txt`，永不复用。节点文件被删除却没有登记，`check` 报错。
  - **挪走别名**：名字挂错了节点（例如上层节点挂着子节点的名字），从不该有它的节点上去掉。
  - **不是同义词**：记进 `wiki/scripts/synonym-decisions.txt`（写明理由），之后不再列出。
- **关系方向**：两端的类整体不限（沿用 2026-09-06 的约定，「常见方向」只作参考）——概念这一类很宽，产品、协议、技术都在里面，按类管等于没管。只禁三种必然写反的组合，`check` 报错：
  - 决策做 `grounds` / `constrains` / `implements` 的源头：理论依据、约束、实现都是**指向**决策的（"X 支撑 / 约束了这个决策"），要写在概念或方法一侧；
  - `part-of` 指向决策：决策归属于某个概念，写成"决策 `part-of` 概念"；
  - A `implements` B 的同时又写了 B `part-of` A：抽象不是它的实现的一部分，`part-of` 是写反了的重复，删掉。

  2026-12-23 首次开启时修正了 25 条：删 11 条重复或写反的边，反向 14 条。多数源自本文件旧版里 `grounds`、`constrains` 两个写反方向的示例，示例已改正。

---

## 扩展指南

需要新增关系类型时：

1. 确认现有 9 种类型无法表达该关系
2. 在本文件的「关系类型一览」表格中添加新行
3. 在「详细说明与示例」中补充定义、示例和判断标准
4. 更新 `.claude/agents/knowledge-extractor.md` 中的关系类型表
5. 通知 `/evolve-wiki` 在下次维护时应用新类型

**命名规则**：小写英文、用连字符连接（如 `part-of`）、不超过 2 个单词。
