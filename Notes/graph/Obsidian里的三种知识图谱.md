---
title: Obsidian 里的三种知识图谱
description: Obsidian 自带的 Graph View 只是显示器，把文件之间的链接画成线；autograph-obsidian 是从论文关键词生成链接文件的数据生成器，用的也是同一个 Graph View；我自己的 wiki 图谱从页面里解析出关系类型和 Claim，再用自建网页显示。三者不在同一层，autograph 取代不了现有方案，值得借鉴的是用外部文献共现提示候选连接。
created: 2026-12-01
tags:
  - knowledge-graph
  - obsidian
  - graph-view
  - autograph
  - pkc
  - literature-based-discovery
---

# Obsidian 里的三种知识图谱

有人向我推荐 [autograph-obsidian](https://github.com/J-E-J-S/autograph-obsidian)，说它能"自动生成知识图谱"。我顺手打开 Obsidian 的 Graph View，点了一下 `voice-live-agent`，一大把紫色的线从它身上散出去，看着和 autograph README 里的动图差不多。我这才意识到，我一直把"显示图的工具"和"生成图的数据"当成一回事。拆开看，其实是三样东西：

- **Obsidian Graph View**：只负责显示，画的是文件之间的链接；
- **autograph-obsidian**：只负责生成数据，从论文里造出一批互相链接的文件，交给同一个 Graph View 显示；
- **我的 wiki 图谱**：从解析到显示都是自己做的，边带关系类型，节点带 Claim。

![三条出图的路径|900](../../asset/obsidian-three-graphs-pipeline-2026-12-01.svg)

## Graph View：喂什么文件，就画什么图

Graph View 是 Obsidian 内置的功能，自己不产生任何内容。它扫描 vault 里所有 `.md` 文件，一个文件画一个点，文件之间的 `[[wikilink]]` 或相对路径 markdown 链接画一条线。

![Obsidian Graph View 中选中 voice-live-agent|900](../../asset/obsidian-graph-view-voice-live-2026-12-01.png)

图中间那个紫色的点是 wiki 里的 [Voice Live Agent](../../wiki/concepts/voice-live-agent.md) 概念页。线这么多，是因为十几个概念页、几个方法页和决策页、index、周报、学习路径都用 `[[voice-live-agent]]` 链接到它，它自己也链接出去不少 Claim 来源和相关概念。背景里那一大片灰点，是日记、Notes 文章、asset 引用等所有文件。

所以它看起来确实是"按文章、主题和引用关系建出来的图"，但每条线都一样：Graph View 不知道某个链接是"组成部分"还是"对比"，也看不到页面里写了哪些论断、置信度多少。它能告诉我"这两个文件之间有链接"，说不出"它们是什么关系"。

只想看知识结构时，可以在 Graph View 右上角的 Filters 里输入下面这行，把日记和文章都滤掉：

```
path:wiki/concepts OR path:wiki/methods OR path:wiki/decisions
```

图会清楚很多，但线照样没有类型。

最近又装了一个新插件 [Galaxy View](https://github.com/longwind1984/galaxy-view)，把同一份链接数据画成可以飞行穿梭的 3D 星空：

![Galaxy View 中只看 Notes 文件夹并选中一篇文章|900](../../asset/obsidian-galaxy-view-2026-12-03.png)

左侧可以切换几种视觉风格，按文件夹筛选（这里只留了 Notes 下的 198 篇文章）；点中一篇文章，右侧卡片列出它的标签、入链和出链数量、日期和开头摘要，还能只看一度或二度相邻的文件。它比 Graph View 好看，交互也多一些，但读的还是文件之间的链接，线依旧不分类型，卡片里也看不到论断和置信度。换的是显示器，数据还是那一层。

## autograph：从论文关键词生成文件

autograph 的源码只有一个 Python 文件，大约 180 行，做的事情很直接：

1. 用 `pygetpapers` 到 Europe PMC 按检索词取论文，默认 500 篇；
2. 只取作者自己填的关键词（`keywordList`），没有关键词的论文跳过；
3. 每个关键词写一个 `.md` 文件，内容是出处论文的标题，加上同一篇论文里其他关键词的 `[[wikilink]]`；
4. 把这些文件放进一个新的 vault 文件夹，用 Obsidian 打开，看到的还是 Graph View。

也就是说，它画出来的是**外部论文里关键词的共现图**：两个词在同一篇论文里出现过，就连一条线。它的图和我截图里的图是同一个显示器画的，只是喂进去的文件不同。

放到我的场景里，有几处明显不合适：

- **数据源对不上**：Europe PMC 以生命科学为主。我关心的 Agent、语音、云平台方向的论文基本在 arXiv，多数也没有作者关键词，取出来会很稀。
- **线太密**：一篇论文的 N 个关键词两两互连，几百篇论文下来图会挤成一个球，适合看个大致轮廓，没法用来查询或推理。
- **生成的文件不能混进现有 vault**：上百个没有 frontmatter 的文件会混进 Graph View、搜索索引，甚至被 git 提交。
- **项目基本停更**：最后一次提交在 2023 年，依赖锁在很老的版本上。

## 我的 wiki 图谱：边有类型，节点有论断

我的知识库里，wiki 页面分概念、方法、决策三类，每页按固定格式写 Claim（论断、证据、来源、置信度、状态）和带类型的关系，比如：

```
- [[agent-protocol-stack]] — `part-of` agent 协议栈的一层
```

导出脚本只读这三类页面，解析出节点、边的类型和描述、每条 Claim 的置信度，生成一份图谱 JSON；网站上的 [Wiki 知识图谱](https://huqianghui.github.io/mindforge/wiki/#/graph) 再用这份数据画图。现在是 188 个节点、878 条边、1161 条 Claim，边分成实现、基础、扩展、约束、对比、组成部分、使用、产出、解决九种。

![mindforge 网站图谱中选中 Voice Live Agent|900](../../asset/mindforge-graph-voice-live-2026-12-01.png)

同样选中 Voice Live Agent，这里的线按关系类型上色，可以只看某几种关系；右侧面板列出这个概念的 28 条 Claim，每条都有置信度、状态和来源文章。Graph View 只能说"这两个文件有链接"，这里能说"它们是什么关系、凭什么这么说、有多大把握"。这套结构怎么一步步长出来的，见 [PKC 系列 01：从日记到知识库](../pkc/PKC系列01：从日记到知识库.md)。

## 放在一起比

| | Obsidian Graph View | Galaxy View | autograph-obsidian | 我的 wiki 图谱 |
|---|---|---|---|---|
| 角色 | 显示器 | 显示器（3D） | 数据生成器 | 生成 + 显示 |
| 数据从哪来 | vault 里所有文件 | vault 里所有文件，可按文件夹筛 | 外部论文的作者关键词 | 自己写的 wiki 页 |
| 线的含义 | 有一个链接 | 有一个链接 | 同一篇论文里出现过 | 九种关系类型，各带描述 |
| 节点的内容 | 文件本身 | 文件本身，卡片显示标签、入链出链数、摘要 | 只有论文标题 | Claim、证据、置信度、状态 |
| 会不会演进 | 随文件变化 | 随文件变化 | 一次性生成 | 持续提取、复核、标记过时 |

autograph 和 Graph View 并不是两个能互相替换的方案，一个造数据、一个负责显示。真正能拿来比的，是"autograph 生成的数据"和"我 wiki 里的数据"。按这一层比，autograph 没有关系类型，也没有 Claim 和复核机制，取代现有方案就是倒退；把它的文件放进同一个 vault 也只会添乱。

## 可以借鉴的是它的想法

autograph 的 README 提到，它受 Manfred Kochen 的启发，目的不只是给一个领域画张概览图，更是想**找到不同领域之间隐藏的联系**。这是文献挖掘里的老思路（常说的 ABC 模型）：A 和 B 经常在文献里一起出现，B 和 C 也经常一起出现，那 A 和 C 之间可能有联系，只是还没人写过。Swanson 当年就是这样从文献里推出鱼油可能缓解雷诺病的。

这一点正好戳中我图谱的局限：边全部来自我写过的东西，图谱只能反映"我已经想到的联系"。借鉴的方式我想的是这样：

1. **只产出候选边，不直接进图**：对 wiki 里两个还没连线的概念，用 OpenAlex 或 Semantic Scholar（对计算机和 AI 方向的覆盖比 Europe PMC 好得多）统计近两年它们一起出现的论文数，超过阈值的列为候选；
2. **交给我来审**：候选放进知识差距报告或待审清单，由我判断该不该连、连成哪种关系类型。外部共现只说明"值得看一眼"，不能当成证据；
3. **新领域可以临时看一眼**：准备进入一个陌生方向时，在 vault 之外用类似办法生成一张图，看看这个领域大致由哪些主题组成，看完就删，不并入知识库。

> [!NOTE]
> 三者的分工：Graph View 管显示，autograph 管从外部造数据，我的 wiki 图谱管把自己的理解结构化。要借的不是 autograph 这个工具，是"用外部文献提示我还没想到的联系"这个想法。
