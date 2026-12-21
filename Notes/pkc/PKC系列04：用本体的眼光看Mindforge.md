---
title: PKC 系列 04：用本体的眼光看 Mindforge
description: Mindforge 是一个带轻量本体的知识图谱。三类页面和九种关系就是 RDFS 层面的类与属性，关联行就是三元组，立场接近 SKOS，图里的节点是知识单元而不是业务对象。Claim 不是概念的属性，而是一个单独的类，置信度、来源、状态是 Claim 的属性，结构接近 nanopublication；骨架形式化、论断正文保留自然语言。实例属于哪个类靠 rdf 的 type 声明，不靠存放位置；Mindforge 用目录、关联行和小节三种方式区分，Claim 原本没有稳定 ID，现在补上了 ID 与校验；结构稳定、Claim 流动，Claim 是人和 AI 一起迭代的主体。走向企业时结论反过来，多人写、Agent 执行、出错代价高就要往上走，按四级逐步加约束和数据绑定，先在自己身上做样板，再拿一个小领域做对比试点。
created: 2026-12-21
tags:
  - personal-knowledge-compiler
  - ontology
  - knowledge-graph
  - rdf
  - rdfs
  - skos
  - llm-wiki
---

# PKC 系列 04：用本体的眼光看 Mindforge

> **PKC 系列文章**
> 1. [PKC 系列 01：从日记到知识库](PKC系列01：从日记到知识库.md)（痛点分析与初步方案）
> 2. [PKC 系列 02：个人知识编译器进化](PKC系列02：个人知识编译器进化.md)（系统演进与实践）
> 3. [PKC 系列 03：Huabu 与知识库的研究工作台](PKC系列03：Huabu与知识库的研究工作台.md)（从发现差距到拿到证据）
> 4. **本文：用本体的眼光看 Mindforge**（它算不算本体，怎么走向企业）

最近读到一篇[知识与本体（Ontology）的演进探索](https://mp.weixin.qq.com/s?__biz=MzY5NTM2Nzg3MA==&mid=2247486541&idx=1&sn=a16bbf94a92aac0fae96e4473023be9f)，讲知识在符号、参数、上下文三种形态之间循环，本体从"知识的载体"转成"地基与护栏"。很多地方和 Mindforge 的做法是通的：知识先编译成显式的一层，用的时候再装进上下文；AI 生成的结论要带证据、会过期，不能直接变成常识。

对照着想的时候，我反而卡在几个更基础的问题上：Mindforge 到底算不算一个本体？概念、方法、决策三类页面加九种关系类型，能不能看成 RDFS？页面里的内容是不是 RDF？Claim 是不是本体的一个属性？这几个问题想清楚之后，往企业里推荐这套做法时该从哪里讲、从哪里试，也就清楚了。

## 先分清几个词

**本体**（Ontology）按 Gruber 的定义是"对概念化的显式规约"。落到工程上，它规定的是有哪些类、类之间有哪些关系类型、有什么约束。比如"部件 —组成→ 设备"，两端必须是什么类，一台设备最多装在一个变电站。它定的是**栏目**，不管具体内容。[Ontology 系列 01](../Ontology/Ontology系列01：本体不只是外键.md) 里我把它总结为一层按业务含义组织、和存储解耦的语义层。

**知识图谱**（Knowledge Graph）是实例和边：这台变压器、那个变电站、它们之间的一条"安装于"。它填的是**内容**。一个像样的知识图谱通常带一个 schema 来规定节点和边能是什么，这个 schema 就是本体，只是往往比较轻。2012 年谷歌知识图谱之后，大多数图谱里的本体就是这种轻量 schema。

这两者的分界，描述逻辑里有一对现成的术语：

- **TBox**（Terminological Box，术语部分）：有哪些类、哪些关系、什么约束，比如"变压器是一种设备""安装于的两端是设备和变电站"；
- **ABox**（Assertional Box，断言部分）：关于具体个体的陈述，比如"T-01 是一台变压器""T-01 安装于 A 站"。

严格说，**本体指的是 TBox**；**知识图谱是 ABox，再加上它所依据的那个 TBox**，描述逻辑里把两者合起来叫一个知识库。实际用法要松一些：OWL 文件里常常顺手写几个个体，产品里也常把 TBox 和绑定的数据合起来叫"本体"，比如 Palantir 会把实例数据索引进自己的对象存储，它说的 Ontology 就包含实例。所以听到"本体"时先问一句：说的是定义那一层，还是连数据一起？下文说"本体"都指 TBox。

**GraphRAG 的图**是一种特殊的知识图谱：实体有类型，关系只有起点、终点、一段描述和权重，没有关系类型。[GraphRAG 系列 01](../graph/GraphRAG系列01：GraphRAG的图和本体的图.md) 里我把它和本体对照过：一边有内容没栏目，一边有栏目没内容。所以"GraphRAG 本质上是本体加图谱"这个说法不成立，它恰恰缺了本体那一层。

剩下几个词是写这些东西用的**语言和词汇**，都是 W3C 的标准：

- **RDF**（Resource Description Framework，资源描述框架）：数据模型。一切都写成"主语、谓语、宾语"三元组。本体和知识图谱都能用它写。
- **RDFS**（RDF Schema，规范标题里也叫 RDF Vocabulary Description Language）：写轻量本体的词汇，提供类、属性、子类、定义域、值域。
- **OWL**（Web Ontology Language，Web 本体语言）：在 RDFS 之上加推理能力，比如传递、对称、互斥、基数。
- **SKOS**（Simple Knowledge Organization System，简单知识组织系统）：给叙词表、分类表、主题词表用的词汇，有"概念""别名""上位 / 下位"。
- **SHACL**（Shapes Constraint Language，形状约束语言）：校验数据是否符合规定，违反就报出来。

把 Mindforge 放进来一起比：

| | 本体 | 知识图谱 | GraphRAG 的图 | Mindforge 的 wiki |
|---|---|---|---|---|
| 主要内容 | 类、关系类型、约束 | 实例和边 | 实体、关系描述、社区报告 | 概念 / 方法 / 决策页、Claims、关联 |
| 节点是什么 | 类 | 业务对象 | 抽出来的实体 | 知识单元 |
| 关系有没有类型 | 定义关系类型本身 | 有（按 schema） | 没有，只有描述 | 有，九种，每条还带一句描述 |
| 有没有约束 | 有 | 看 schema | 没有 | 只有约定，没有强制 |
| 谁来写 | 领域专家 | 映射、抽取、规则 | 模型自动抽取 | 我和 LLM 一起编译 |

## Mindforge 的本体描述的是知识本身

按 Gruber 的定义，Mindforge 算本体。我明确规定了有哪几类东西、它们之间可以有哪些关系，写在 `_relations.md` 和三个模板里，这就是显式规约。

真正要分清的是：它描述的是哪个领域。任何本体都有自己的领域，看它的类在描述什么就知道：

- **如果它是 AI 领域的本体**（Mindforge 的内容大多是 AI），类应该是 RAG 方法、检索器、索引这些东西。GraphRAG 会是一个**类**，LazyGraphRAG 是它的子类，某次具体部署是一个实例。
- **Mindforge 的类是概念、方法、决策和 Claim。** 它们描述的是"知识"这件事本身：一个知识单元是什么，一条论断有什么证据、有多可信、什么时候过期。GraphRAG 只是"概念"这个类的**一个实例**；AI、语音、本体这些主题，只出现在实例和正文里。GraphRAG 页的 `aliases` 里写着 LazyGraphRAG，这放在 AI 领域本体里说不通（子类不是别名），放在知识组织里就很自然。

所以把学习、知识组织本身看作一个领域，Mindforge 就是这个领域的本体，这么说没有错。准确的说法是：**它的领域是知识本身，而不是知识所讲的那些主题。**图书馆编目用的本体是同一类：书、作者、主题词是它的类，书里讲化学还是讲历史，它不管。SKOS、Dublin Core、PROV-O 也都属于这一类。按 Guarino 1998 年把本体分成顶层、领域、任务、应用四种的分法，Mindforge 更接近为"知识编译"这项任务服务的任务本体或应用本体。

这个区分不只是叫法，有三个实际后果：

1. **能回答的问题不同。** Mindforge 能结构化地回答"关于 GraphRAG 有哪些论断、各自多可信、它和哪个概念对立"；回答不了"GraphRAG 的索引阶段有哪些步骤、各用什么组件"，这些写在正文里，要靠 LLM 去读。AI 领域本体能把后一类问题也结构化。
2. **推理不同。** 领域本体里 LazyGraphRAG 是 GraphRAG 的子类，就自动继承 GraphRAG 的全部属性；Mindforge 里的 `extends` 只是一条有类型的边，不带继承的意思。
3. **可以叠在领域本体上面。** 因为和主题无关，这一层换到哪个领域都能用。企业里，领域本体（订单、设备、供应商）管"有什么"，Mindforge 这一层管"关于它们说了什么、有多可信"，Claim 的 `about` 直接指向领域本体里的对象就行。这正是后文"结构和论断分开"的另一种说法。

这也是 SKOS 的立场：每个 `skos:Concept` 都是个体，层级用 `broader` / `narrower`，而不是 `subClassOf`。所以对 Mindforge 最准确的描述是：

> **Mindforge 是一个知识图谱，它有自己的一个轻量本体；这个本体描述的是知识本身怎么组织，接近 SKOS，不描述知识所讲的那些主题。**

这句话的分寸要拿准。说"wiki 就是一个 AI 领域本体"，懂行的人会追问"GraphRAG 的子类在哪"；说"wiki 只是一堆笔记"，又把类型化关系、证据和生命周期这些真正有结构的部分丢掉了。

## 结构层就是 RDFS

把 Mindforge 的各个部分和 RDF 词汇对一下：

| Mindforge 里的东西 | 对应的 RDF 词汇 | 说明 |
|---|---|---|
| 概念、方法、决策三类页面 | `rdfs:Class` | 三个类 |
| 九种关系类型 | `rdf:Property` | 九个属性 |
| `_relations.md` 的"典型方向" | `rdfs:domain` / `rdfs:range` | 箭头左端 / 右端是什么类 |
| 关系的中文名、含义 | `rdfs:label` / `rdfs:comment` | 给人看的名字和说明 |
| 页面的 `aliases` | `skos:altLabel` | 别名 |
| 页面文件名 | IRI 的末段 | 页面的身份 |
| 每条 Claim | `mf:Claim` 的一个实例 | 一个单独的类，见后文 |
| 置信度、来源、状态、日期 | Claim 的属性 | 不是概念的属性 |

`_relations.md` 写成 Turtle（Terse RDF Triple Language，RDF 最常用的文本写法），开头几行是这样：

```turtle
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix mf:   <https://huqianghui.github.io/mindforge/ontology#> .
@prefix wiki: <https://huqianghui.github.io/mindforge/wiki/> .

mf:Concept  a rdfs:Class ;
    rdfs:label   "概念"@zh ;
    rdfs:comment "知识库的核心单元，包含摘要、Claims 和关联"@zh .

mf:partOf   a rdf:Property ;
    rdfs:label   "组成"@zh , "part of"@en ;
    rdfs:comment "A 是 B 的组成部分；部分一方是主语"@zh ;
    rdfs:domain  mf:Concept ;
    rdfs:range   mf:Concept .
```

（`mf:` 和 `wiki:` 的网址是示例，还没有真的发布。）

第一次读这种文件，下面几件事要先弄清楚。

### 前缀是网址的缩写

`rdf:`、`rdfs:`、`mf:` 这些前缀都在文件开头用 `@prefix` 声明，每个前缀代表一个长网址，冒号后面的部分接到网址后面，拼起来就是一个全局唯一的名字（IRI，Internationalized Resource Identifier，国际化资源标识符，可以理解为允许中文等字符的 URI）。`rdfs:domain` 就是 `http://www.w3.org/2000/01/rdf-schema#domain`，`wiki:graphrag` 就是 `https://huqianghui.github.io/mindforge/wiki/graphrag`。

用网址当名字，是为了全局唯一：两家都定义一个 `Concept`，只要域名不同就不会撞。这个网址不要求一定能打开，但好的做法是让它能打开，并且返回这些词的定义。

前缀叫什么是文件自己的事，把 `rdfs:` 改成 `abc:` 意思完全不变，`rdf`、`rdfs`、`skos` 只是大家默认遵守的叫法。真正决定意思的是后面那个网址：

- **`rdf:` 和 `rdfs:` 的词由 W3C 定义。** `rdf:type`、`rdf:Property` 在 *RDF 1.1 Concepts* 里，`rdfs:Class`、`rdfs:domain`、`rdfs:range`、`rdfs:label`、`rdfs:comment`、`rdfs:subClassOf` 在 *RDF Schema 1.1* 里。`Property` 在 rdf 里、`Class` 却在 rdfs 里，是历史原因：RDF 核心只需要"类型"和"属性"就能写三元组，类、定义域、值域这些建模用的词是后来的 RDFS 补上的。这两个命名空间的网址本身也能打开，返回的是一份用 RDF 写的词汇表，RDFS 是用 RDF 描述它自己的。
- **`mf:` 的词由我定义。** 定义的办法就是写几条关于它们的三元组，放进本体文件，也就是上面那段。
- **`wiki:` 的实例不需要单独定义。** 它被用到就存在了，它的含义就是所有以它为主语的三元组。Mindforge 里冒号后面那段直接取页面文件名。

命名的惯例是类首字母大写（`Class`、`Concept`），属性用小写驼峰（`domain`、`partOf`）。所以 Mindforge 的 `part-of` 写成了 `partOf`，IRI 里写连字符也合法，只是不合惯例。

### 分号、句号、逗号

Turtle 里每条陈述原本要写满三段，最后加句号。同一个主语有好几条陈述时，用标点省掉重复的部分：

- **`;`** 主语不变，接着写下一组"谓语 宾语"；
- **`.`** 关于这个主语的陈述到此结束；
- **`,`** 主语和谓语都不变，再给一个宾语。

所以 `mf:partOf` 那一段展开就是独立的六条三元组：

```turtle
mf:partOf  rdf:type      rdf:Property .
mf:partOf  rdfs:label    "组成"@zh .
mf:partOf  rdfs:label    "part of"@en .
mf:partOf  rdfs:comment  "A 是 B 的组成部分；部分一方是主语"@zh .
mf:partOf  rdfs:domain   mf:Concept .
mf:partOf  rdfs:range    mf:Concept .
```

`a` 是 `rdf:type` 的简写。第一行 `a rdf:Property` 和后面几行地位一样，只是习惯放在最前面，先告诉读的人"这是个什么东西"；顺序换了、缩进去掉，意思都不变。

### 加引号的是值，不加引号的是东西

`"组成"@zh` 加了引号，是一个**字面值**：一段文字或一个数字，本身不是"东西"，不能再拿来当主语。`@zh` 是语言标签，表示这段文字是中文；不同语言各给一个，工具按界面语言挑着显示。

`mf:Concept` 没加引号，是一个 **IRI**，指向一个东西，这个东西还可以有自己的陈述。所以 `rdfs:range mf:Concept` 是把两个东西连起来，`rdfs:label "组成"@zh` 只是给 partOf 挂上一段文字。label 和 comment 是给人看的，机器只负责保存和展示，不去理解里面的话。

### domain 和 range 是一个关系的两端

这两行的主语是 `partOf`，说的是"partOf 的定义域是概念""partOf 的值域是概念"。把关系想成一根箭头 `A —partOf→ B`：

- **domain**（定义域）管箭头**起点**，也就是主语必须是什么类；
- **range**（值域）管箭头**终点**，也就是宾语必须是什么类。

名字直接借自数学的函数 `f: X → Y`。一个关系有两端，所以要两条陈述。partOf 的"部分"和"整体"恰好都是概念，两行才看起来一样。换一个两端不同的关系就看得清楚：

```turtle
mf:implements  rdfs:domain  mf:Method .    # 起点：方法
mf:implements  rdfs:range   mf:Concept .   # 终点：概念

mf:confidence  rdfs:domain  mf:Claim .     # 谁有置信度：Claim
mf:confidence  rdfs:range   xsd:decimal .  # 值是什么：一个小数
```

对照 `_relations.md` 的"典型方向"列，箭头左边是 domain，右边是 range。

### 写两个 range 是"并且"，不是"二选一"

`_relations.md` 里有些关系列了好几个方向，比如 `implements` 是 method → concept，也可以是 method → decision。直觉上会写两行 range，一行概念、一行决策。但在 RDFS 里，多条 range 是**并且**：宾语同时是概念又是决策。要表达"二选一"，要么定义一个上层类（比如 `mf:KnowledgePage`，让三类页面都是它的子类）再把 range 写成它，要么用 OWL 的 `owl:unionOf`。

这件事在 Mindforge 里不是理论问题。`_relations.md` 自己的统计显示，九种关系实际都是 concept → concept 用得最多，"典型方向"只是命名时设想的场景。真写 domain 和 range，大部分关系只能写那个上层类。是收紧用法让关系符合典型方向，还是承认现在就是这么宽，需要单独决定。

### RDFS 用来推理，不用来校验

有了 domain 和 range，数据里写一条 `wiki:graphrag mf:partOf wiki:rag-architecture-comparison .`，按 RDFS 的规则能推出两条新陈述：两边都是 `mf:Concept`。也就是说，没写"GraphRAG 是概念"也没关系，用了 partOf 就意味着它是。

反过来，如果 graphrag 其实是方法页，RDFS **不会报错**，只会得出"它既是方法又是概念"。OWL 也一样，它基于开放世界假设，不拒绝数据，只推出新结论。想要"违反就报出来"，要用 SHACL；像"part-of 不能成环"这种整条路径上的规则，用 SHACL 的 SPARQL（SPARQL Protocol and RDF Query Language，RDF 的查询语言）约束或者一段校验脚本来查。

## 类本身也是实例：三层

在 RDF 里一切都是资源，"概念"这个类本身也是一个东西，它是 `rdfs:Class` 的实例。于是有三层，每一层都是上一层的实例，靠的是同一个机制 `rdf:type`：

- **元层**：`rdfs:Class`、`rdf:Property`，W3C 定义；
- **本体层**（TBox）：四个类是 `rdfs:Class` 的实例，九种关系和 Claim 的几个属性是 `rdf:Property` 的实例；
- **数据层**（ABox）：GraphRAG 是 `mf:Concept` 的实例，一条 Claim 是 `mf:Claim` 的实例，`graphrag —partOf→ rag-architecture-comparison` 是 partOf 的一次使用。

![RDF 的三层与它们在 Mindforge 里的落点|900](../../asset/mindforge-ontology-three-layers-2026-12-21.svg)

**一个实例属于哪个类，靠的是一条声明，不靠它放在哪里。** 所有三元组可以放在同一个文件、同一张表里，RDF 底层其实就是一张三列表，"GraphRAG 是概念"只是其中谓语为 `rdf:type` 的一行。实践中会把本体层和数据层分开存放，本体层很少改，数据层天天变，分开好管理、好做版本。但这是管理上的分开，合并起来意思完全不变。

关系数据库是另一种思路：类是表，实例是行，属性是列，关系是外键或关联表。实例属于哪个类，取决于它**在哪张表里**，位置就是类型。所以一行只能属于一张表，加一个类就要建表迁移；RDF 里类型只是一条声明，一个东西可以同时有几个类型，也可以事后再补。

Mindforge 现在三种东西用了三种区分方式：

- **页面靠目录**，和数据库一样是"位置即类型"。`wiki/concepts/`、`methods/`、`decisions/` 三个目录，导出图谱的脚本就是按目录判定类型的；frontmatter 的 tags 里也写了 concept / method / decision，数量和目录完全对得上，但只是冗余信息。
- **关系靠所在页面和行格式**。一行 ``- [[B]] — `part-of` 描述`` 写在哪页的关联小节里，那页就是主语，反引号里是谓语，方括号里是宾语。
- **Claim 靠小节标题**。它属于哪个概念，靠的是写在哪一页里；它是 Claim，靠的是 `### Claim:` 这个前缀；标题下第一行是它的 ID。

## 关联行就是三元组，还多带一句话

把 GraphRAG 页拆开看，就能看出 Markdown 只是 RDF 的另一种写法：

![一个概念页拆成三元组|900](../../asset/mindforge-page-to-triples-2026-12-21.svg)

frontmatter 里的创建日期、别名是字面值属性；每一行关联是一条三元组，导出的 `wiki-graph.json` 里每条边就是 source、relation_type、target 三个字段，加个命名空间前缀就能直接转成 Turtle。

多出来的是每条边上的那句描述，比如 enterprise-ontology 那条 `contrasts` 后面写着"有内容没栏目 vs 有栏目没内容"。这是一句**关于这条三元组的陈述**，标准 RDF 要用具化（reification）或 RDF 1.2 的三元组项（triple terms）才能表达。和 GraphRAG 对照很有意思：GraphRAG 的边只有描述没有类型，Mindforge 的边既有类型又有描述。

摘要和 Claim 正文是自然语言，不是 RDF，在三元组里就是一个长长的字面值。

## Claim 不是属性，是一个类

我一开始的理解是"Claim 就是本体的一个属性"。想清楚之后发现不是。

属性是挂在一个东西上的值，它没有自己的身份。GraphRAG 页的第一条 Claim 是"GraphRAG 的输出里实体有类型、关系没有类型"，下面写着来源、首次出现、最近更新、置信度 0.85、状态 active。它有自己的证据和生命周期，能和另一条 Claim 冲突，能被复核、被降级、被退役。能被这样单独引用、单独管理的东西，在本体里应该是**一个类的实例**：

```turtle
mf:Claim       a rdfs:Class ; rdfs:label "论断"@zh .
mf:about       a rdf:Property ; rdfs:domain mf:Claim ; rdfs:range mf:Concept .
mf:confidence  a rdf:Property ; rdfs:domain mf:Claim ; rdfs:range xsd:decimal .

wiki:graphrag-c01  a mf:Claim ;
    mf:about       wiki:graphrag ;
    mf:text        "GraphRAG 的输出里实体有类型、关系没有类型……"@zh ;
    mf:source      wiki:GraphRAG系列01 ;
    mf:firstSeen   "2026-12-03"^^xsd:date ;
    mf:confidence  0.85 ;
    mf:status      "active" .
```

**置信度、来源、状态才是属性，而且是 Claim 的属性，不是概念的属性。** 概念和 Claim 之间是 `about` 关系。

还有一层：Claim 的正文没有拆成三元组。"GraphRAG 的关系没有类型"并没有写成 `graphrag hasTypedRelations false`。这是有意的取舍：骨架是形式化的（类、关系、Claim 的元数据），内容保留成自然语言，理解和推理交给 LLM，不交给推理机。那篇文章说未来的本体是"核心骨架保留严格语义，外围允许概率化表示"的混合体，Mindforge 其实已经是这样一个例子。

"一条论断 + 它的出处 + 发布信息"这种结构，学界有现成的对应物，叫 **nanopublication**（Groth 等人 2010 年提出），出处部分常用 W3C 的 PROV-O（PROV Ontology，溯源本体）词汇描述。Claim 的设计不是凭空想出来的，往外讲时可以拿它来对标。

### 给 Claim 补上稳定 ID

把三种东西的身份对一遍，就发现了一个缺口：页面有文件名，关系可以用"主语、类型、宾语"唯一确定，**只有 Claim 原来没有身份**，标识它的就是标题那句话本身。个人用的时候不明显，一到需要引用 Claim 的地方就露出来：

- Claim 修订时标题改了一个字，它就成了"另一条 Claim"，历史接不上；
- 冲突检测要记"A 和 B 冲突"，只能拿两大段原文去指代；
- 导出 RDF 时只能临时编号，下次导出编号可能就变了；
- 到了企业里，审计、引用、"这条结论被谁复核过"，都要求论断有稳定的身份。

所以我先补了这一块，给全库 1361 条 Claim 都分配了 ID，写在标题下第一行：

```markdown
### Claim: GraphRAG 的输出里实体有类型、关系没有类型……
- **ID**：graphrag-c01
- **来源**：[[GraphRAG系列01：GraphRAG的图和本体的图]]
- **置信度**：0.85
- **状态**：active
```

规则只有几条，但每条都是为"身份"服务的：

1. **格式是"页面名 + c + 编号"**，前缀取这条 Claim 最初所在的页面，一眼能看出它从哪来。
2. **分配后永不修改。** 论断改写、置信度变化、状态改成 outdated，甚至挪到别的页面，ID 都不变。所以 ID 前缀和当前页面不一致是允许的，它记录的是出身，不是住址。
3. **全库唯一，不复用。** 新编号取同前缀用过的最大编号加一，已经删掉的编号也不再发。
4. **退役不删除。** Claim 过时了改状态、留正文，ID 跟着留下，引用它的冲突记录和复核记录就不会断。
5. **新 Claim 不手写 ID。** 提取时先写其他字段，写完由脚本统一分配。

校验也是同一个脚本：不带参数运行就扫一遍全库，缺 ID、一条 Claim 有两个 ID、ID 不在标题下第一行、格式不对、两条 Claim 撞了同一个 ID，都会报错并返回非零；上一次提交里有、现在却找不到的 ID 单独报警告，因为那多半是有人把 Claim 删了，而不是退役。知识提取、冲突检测、复核和每周的保鲜循环都接上了它，冲突报告和复核表里引用 Claim 时写的也是 ID，不再复制标题原文。

## Claim 才是 Mindforge 的主体

把前面几节串起来，Mindforge 的各部分是这样分工的：

- **概念、方法、决策（加上 Claim）这几个类，用 RDFS 来定义**，是本体层；
- **一个个具体的页面是数据层的实例**，和本体层一样都可以写成 RDF，两层合起来是一个知识图谱；
- **九种关系类型规定了图里能有哪些边**，是关系的 schema，也划定了这个知识图谱的范围；
- **Claim 是挂在这些节点上的论断**，人和 AI 一起写、一起改，不断迭代。

所以说它是一个"弱本体、弱知识图谱"，这个"弱"有两层意思。一是**表达弱**：只有类、关系和典型方向，没有 OWL 那些传递、互斥、基数之类的公理；二是**执行弱**：典型方向只是约定，写错了没有东西会拦。表达弱是有意的选择，个人知识库用不着推理机；执行弱是可以补的，下一步给关系加上校验，就和刚才给 Claim 加 ID 一样。

在这个分工里，Claim 比结构更重要。看数字就知道：209 个页面上挂着 1361 条 Claim，知识的绝大部分在 Claim 里，页面结构变化很慢，变的几乎都是 Claim。所有维护动作也都落在 Claim 上：提取新增 Claim，复核确认或修订 Claim，冲突检测比较两条 Claim，置信度和生命周期是 Claim 的字段。我和 AI 一起编辑的，正是这一层，每一次修改都有证据、有日期、有状态，这才是这套东西和一堆笔记、一个检索库的根本区别。

但重要不等于结构可有可无。结构是坐标系，Claim 是坐标系上的测量值，每个测量值带着误差（置信度）和时间。没有 `about` 把 Claim 钉在某个概念上，冲突检测就不知道两条论断是不是在说同一件事，复核就找不到该查的相关论断，Claim 会退化成检索库里一个个孤立的文本块。结构定下"在说什么"，Claim 承载"说了什么、有多可信"，两者缺一不可，只是迭代的重心在 Claim。

## 走向企业级

### 结论在企业里反过来

个人知识库可以停在轻量 schema。只有我一个人写，九种关系怎么用心里有数，用的人也是我自己，错了自己改。严谨性交给 Claim 的证据规则就够了。

企业不一样。判断要不要往上走，看三个问题：

1. **谁来写？** 一个人还是很多人。多人写，同一个词的意思马上就会分叉。
2. **谁来用？** 人读还是 Agent 执行。人读时可以自己纠偏，Agent 照着结构去查数据、做动作，结构错了动作就错了。
3. **错了代价多大？** 写一段方案经验，错了还能改；一条操作越权，就是事故。

三个问题的答案越靠后，越需要往上走。可以分四级：

![企业知识的四级台阶|900](../../asset/mindforge-enterprise-ladder-2026-12-21.svg)

- **第 1 级，文档加检索。** 大多数企业现在在这里。能搜到，但不知道哪句话可信。
- **第 2 级，轻量结构加 Claim。** 页面分类型，关系有类型，论断带证据和生命周期。Mindforge 现在在这一级，适合方案经验、最佳实践、技术判断这类知识。
- **第 3 级，约束和归属。** 关系两端有规定，层级不许成环，同义词合并成一个术语，每个口径有负责人。约束由机器校验，冲突交给负责人裁决。只要是多人共同写，就要走到这一级。
- **第 4 级，绑定数据和动作。** 本体里的对象映射到真实的表和系统，Agent 按本体去查、去做动作。这是数字员工的场景，Fabric IQ 的映射层、Palantir 的 Action Types 做的就是这一级。

有一点要事先说清：Mindforge 是一个人写的，"单一写入者"是它的前提。企业版到了第 3 级，一定要有负责人和裁决流程，这是个人版没有、也不需要的部分。

### 讲给企业时，核心是把结构和论断分开

给企业讲这套做法，我不会从"本体"两个字开始。一提本体，听的人会想到 OWL、语义网、几十年没建完的常识库，觉得又重又虚。从他们已经碰到的事讲起更好：数据在湖里已经统一了，语义还是碎的，"客户""订单"每个部门一个意思；人人都用 AI 写方案写总结，错的结论被反复引用，慢慢就成了"大家都知道"的事；Agent 开始替人办事，它得知道对象之间是什么关系、什么操作不能做。

然后讲最核心的一点：**结构和论断是两样东西，要分开管。** 用同一个例子讲两层最清楚：

- "退货率"怎么定义、口径归谁、和订单是什么关系，这是**结构**，相对稳定，要有人负责；
- "上季度退货率上升主要因为物流时效"，这是**论断**，会过时，要有证据、有置信度、有复核。

市场上的空白也正在这里：本体类产品（Fabric IQ、Palantir）主要管结构，RAG 和知识库产品主要管文档检索，几乎没有产品认真管论断的生命周期。Mindforge 一直在做的就是这一层。所以要推荐的是两层组合，结构层可以就用企业已有的本体或知识图谱，论断层接在上面，而不是"再建一套本体"。

### 怎么开始

**先在 Mindforge 自己身上做出第 3 级，当样板。** 三件事：给每条 Claim 分配稳定 ID（已经做完）；把 `_relations.md` 的典型方向写成 RDFS 的 domain 和 range，再用 SHACL 或校验脚本把违反的地方报出来；把页面、关联和 Claim 导出成 Turtle。做完之后手里有一个能演示的东西：同一个 wiki，加约束前后各查出多少问题，导出的 RDF 能直接放进标准工具里查。顺带也能看清加约束会多出多少维护工作，后面和客户谈投入时用得上。

**再拿一个小领域做对比试点。** 选领域看四个条件：口径争议多、内容变得快、有明确负责人、已经有一批文档。售前方案经验、运维排障经验、产品技术问答都是合适的类型。规模压小：一个领域，二三十到五十个核心概念，三到五位专家，一位兼职做知识运营，四到六周。

1. **先收问题，再建结构。** 收三五十个真实问题，人会问的、Agent 要答的，附上标准答案。这是验收集，后面每一步都拿它衡量，问题用不到的概念不建。
2. **LLM 出候选，专家审定。** 从文档里抽概念、关系和论断，专家只做三件事：定概念表，把关系类型压在八到十种，给每个口径指定负责人。
3. **加约束。** 直接用在 Mindforge 上验证过的那套规则和校验。
4. **建论断层。** 每条论断带来源、置信度和日期，定好复核周期，冲突交负责人裁决。
5. **三组对比。** 同一套问题跑三组：只用检索、检索加结构、检索加结构再加论断，看答对率、答案能追溯到来源的比例、引用过期或错误内容的次数。再专门跑一组故意写错的结构，看会不会把答案带偏。

第二步要特别小心"LLM 帮忙建本体，成本降了一个数量级"这类说法。[论文阅读：LLM 能把本体建到哪一步](../../paper/2026-12-14-LLM能把本体建到哪一步.md)里读的 OntologyBench 给了更冷静的结果：核验过的本体对每个 Agent 都有帮助，自动构建的本体还没有显著帮助，错误的本体会把 Agent 带偏；LLM 擅长词汇和层级，弱在关系、公理和与真实数据的绑定。所以能建出来，不等于建出来就能用，专家审定这一步省不掉。

试点结束后看结果决定下一步：

- 第三组明显好于第一组，专家每周花的审定时间也能接受：扩到下一个领域，开始考虑第 4 级；
- 第二、三组和第一组差不多：说明这类问题用不着结构，停在第 2 级，只保留论断的证据和复核，这本身也是一个有用的结论；
- 专家抽不出时间审定：先停下，没人审定的自动本体按现有证据看帮不上忙。

最容易出的问题有两个。一是建得太多，一开始就想把整个领域建全，用验收集卡住。二是多人同时写、冲突没人管，负责人和裁决流程要在第二步就定下来，不能拖到后面。

## 相关阅读

- [PKC 系列 02：个人知识编译器进化](PKC系列02：个人知识编译器进化.md)——Claim、置信度和关系类型是怎么来的
- [Ontology 系列 01：本体不只是外键](../Ontology/Ontology系列01：本体不只是外键.md)——本体和第三范式的差别在意思写在哪里
- [Ontology 系列 02：本体能翻译成多少 SQL](../Ontology/Ontology系列02：本体能翻译成多少SQL.md)——OWL 2 QL 为了改写成 SQL 砍掉了什么
- [Ontology 系列 04：语义模型、本体、映射和图](../Ontology/Ontology系列04：语义模型、本体、映射和图.md)——同一组数据分四问，各层管什么
- [GraphRAG 系列 01：GraphRAG 的图和本体的图](../graph/GraphRAG系列01：GraphRAG的图和本体的图.md)——有内容没栏目与有栏目没内容
- [Obsidian 里的三种知识图谱](../graph/Obsidian里的三种知识图谱.md)——Mindforge 自建图谱和其他图谱的区别
- [论文阅读：LLM 能把本体建到哪一步](../../paper/2026-12-14-LLM能把本体建到哪一步.md)——自动构建本体的实测边界
- [Claim-Based Schema](../../wiki/concepts/claim-based-schema.md)
- [Enterprise Ontology](../../wiki/concepts/enterprise-ontology.md)
- [知识与本体（Ontology）的演进探索](https://mp.weixin.qq.com/s?__biz=MzY5NTM2Nzg3MA==&mid=2247486541&idx=1&sn=a16bbf94a92aac0fae96e4473023be9f)
- [RDF 1.1 Concepts and Abstract Syntax](https://www.w3.org/TR/rdf11-concepts/)
- [RDF Schema 1.1](https://www.w3.org/TR/rdf-schema/)
- [SKOS Simple Knowledge Organization System Reference](https://www.w3.org/TR/skos-reference/)
- [Shapes Constraint Language (SHACL)](https://www.w3.org/TR/shacl/)
- [The anatomy of a nanopublication](https://doi.org/10.3233/ISU-2010-0613)
