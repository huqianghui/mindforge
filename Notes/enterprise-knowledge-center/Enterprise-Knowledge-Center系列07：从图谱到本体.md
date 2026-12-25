---
title: Enterprise Knowledge Center 系列 07：从图谱到本体
description: 图谱里早就有类、关系和论断，缺的是机器能执行的规则——规则写在给人看的文档里，只有我自己的脚本认得。把规则写成标准文件以后，OWL 本体交给推理机，SHACL 形状交给校验引擎，SPARQL 去查，外部工具不用读我的代码就知道哪些关系能传递、数据必须长什么样。十一种关系按逻辑性质分三组，只有"是一种"可传递，"对比"对称，组成、扩展、归属都不传递；两个标准文件都由同一张关系表生成，表改了文件没跟上，提交就被拒绝。全库导出 28,661 个三元组，SHACL 违反 0 条，埋 10 类错全部报出。
created: 2026-12-24
tags:
  - enterprise-knowledge-center
  - knowledge-governance
  - ontology
  - rdf
  - owl
  - shacl
  - sparql
---

# Enterprise Knowledge Center 系列 07：从图谱到本体

> **Enterprise Knowledge Center 系列文章**
> 1. [Enterprise Knowledge Center 系列 01：设计初衷与原则](Enterprise-Knowledge-Center系列01：设计初衷与原则.md)（为什么要编译知识，六条原则）
> 2. [Enterprise Knowledge Center 系列 02：节点与关系的定义](Enterprise-Knowledge-Center系列02：节点与关系的定义.md)（什么值得成为节点、能连哪些边、边凭什么成立）
> 3. [Enterprise Knowledge Center 系列 03：Claim 的定义](Enterprise-Knowledge-Center系列03：Claim的定义.md)（一条 Claim 由什么组成、证据怎么记、什么句子才算）
> 4. [Enterprise Knowledge Center 系列 04：打分与演进](Enterprise-Knowledge-Center系列04：打分与演进.md)（等级怎么算、什么时候过期、怎么随证据变化）
> 5. [Enterprise Knowledge Center 系列 05：使用与维护](Enterprise-Knowledge-Center系列05：使用与维护.md)（别人怎么用、划不划算、日常怎么维护）
> 6. [Enterprise Knowledge Center 系列 06：本体和图是什么关系](Enterprise-Knowledge-Center系列06：本体和图是什么关系.md)（图、本体、校验各管什么，为什么不只是 GraphRAG）
> 7. **本文：从图谱到本体**（把规则写成标准文件，让推理机、校验引擎和查询直接用）
> 8. [Enterprise Knowledge Center 系列 08：企业级落地的架构与边界](Enterprise-Knowledge-Center系列08：企业级落地的架构与边界.md)（正本留在原处、图和本体进 SQL、检索进 AI Search；app 只调存储过程，同步无状态）
> 9. [Enterprise Knowledge Center 系列 09：知识怎么进库](Enterprise-Knowledge-Center系列09：知识怎么进库.md)（24 张表怎么分、三条写入路径、怎么对账、同步怎么做到无状态）
> 10. [Enterprise Knowledge Center 系列 10：问题怎么被回答](Enterprise-Knowledge-Center系列10：问题怎么被回答.md)（九步落成三次存储过程调用、相关度与门槛、三组评测、耗时与调优抓手）
>
> 个人版是怎么一路改过来的，见 [PKC 系列 01：从日记到知识库](../pkc/PKC系列01：从日记到知识库.md) 起的四篇。

我的图谱里，节点分概念、方法、决策三类，节点之间有十一种关系，每条论断带着证据和等级。按 [PKC 系列 04](../pkc/PKC系列04：用本体的眼光看Mindforge.md) 的说法，这些合起来已经是一个本体：类、关系、实例都在。可它的规则写在 `_relations.md` 这样给人看的文档里，机器只认得我自己写的校验脚本。换一个工具来读，它不知道"组成"能不能沿着推，也不知道一条 Claim 必须有几个等级。

从图谱走到本体，要补的是这一步：把规则写成标准文件，让推理机、校验引擎、查询语言这些现成的工具直接拿去用。

## 一、先认识五个名词

### RDF：一切都写成三元组

RDF（Resource Description Framework）是 W3C 定的数据模型，只有一种结构：**主语、谓语、宾语**，叫三元组。每样东西有一个全局唯一的标识 IRI，长得像网址。

Kata Containers 这个节点里有一行关联：

```markdown
- [[agent-sandbox]] — `part-of` 执行平面里的隔离原语
```

写成 RDF，就是一个三元组：

| 主语 | 谓语 | 宾语 |
|---|---|---|
| `…/node/kata-containers` | `…/ontology#partOf` | `…/node/agent-sandbox` |

### Turtle：RDF 的一种写法

RDF 只规定结构，不规定怎么写进文件。Turtle 是最常用的文本写法：先声明前缀，把长长的 IRI 缩短，一行一个三元组，句号结尾。

```turtle
@prefix mf: <https://huqianghui.github.io/mindforge/ontology#> .
@prefix n:  <https://huqianghui.github.io/mindforge/node/> .

n:kata-containers mf:partOf n:agent-sandbox .
```

后面出现的三个文件（本体、形状、数据）都是 Turtle 文件，里面全是三元组。

### OWL：在 RDF 上写规则

OWL（Web Ontology Language，Web 本体语言）也是 W3C 的标准，用来声明"有哪些类、有哪些关系、关系有什么性质"。它本身也写成三元组。比如声明"是一种"可以传递：

```turtle
mf:isA a owl:ObjectProperty , owl:TransitiveProperty .
```

`owl:TransitiveProperty` 是标准里规定好含义的词：属性 p 可传递，有 x p y、y p z，就推出 x p z。

**推理机**就是按这些词的含义去补三元组的程序库。我用的是 Python 的 owlrl，Java 那边常见的有 HermiT、Pellet。推理机不懂"是一种"是什么意思，它只认 OWL 标准里那几个词：读到 `mf:isA` 被声明为 `owl:TransitiveProperty`，就对它套用"可传递"那条规则。读到 OA-RAG 是一种 Agentic RAG、Agentic RAG 是一种 RAG，它补出 OA-RAG 是一种 RAG。

所以分工是：**哪些关系可传递、哪些对称，由我声明；声明之后怎么推，由标准规定，推理机照做。**声明错了，它照样推，错误也跟着放大。

**OWL 2 RL** 是什么：OWL 第一版 2004 年发布，第二版（OWL 2）2009 年发布、2012 年修订。OWL 2 规定了三个子集（profile），各在表达力和推理速度之间做不同取舍，RL 是其中之一，意思是 Rule Language：只保留能写成"如果……就……"规则的那部分，推理可以逐条套规则完成，速度有保证，适合批量算。W3C 把这些规则列成了表，可传递那条叫 `prp-trp`，对称那条叫 `prp-symp`。我用到的几样——可传递、对称、子属性、类互斥——都在 RL 里，owlrl 实现的就是这一套。

### SHACL：规定数据必须长什么样

SHACL（Shapes Constraint Language，形状约束语言）是 W3C 2017 年发布的标准。**形状**（shape）就是对一类东西"应该长什么样"的描述，由两部分组成：目标（管哪些东西）和约束（它们必须满足什么）。

每条 Claim 都有一个"等级"字段，由脚本按证据算出来，只能是待验证、可用、已验证三档之一。对应的形状是：

```turtle
mf:ClaimShape a sh:NodeShape ;
    sh:targetClass mf:Claim ;
    sh:property [ sh:path mf:grade ; sh:minCount 1 ; sh:maxCount 1 ;
                  sh:in ( "待验证" "可用" "已验证" ) ; sh:message "等级不在三档里" ] .
```

意思是：所有 Claim，等级至少一个、至多一个，只能取这三个值。哪条缺了、写了两个、或写成"很可信"，SHACL 引擎就报一条违反。

这些检查我的 `claims.py` 本来就在做。区别在规则写在哪：写在 Python 里，只有这个程序懂；写成 SHACL 形状，任何 SHACL 引擎都能拿它去校验同一份 RDF 数据。

### SPARQL：查询三元组

SPARQL 是 RDF 的查询语言，写法像 SQL，做的是三元组的模式匹配。比如找所有"是一种 RAG"的节点：

```sparql
SELECT ?x WHERE { ?x mf:isA+ n:rag-architecture-comparison }
```

在全库上跑，返回 GraphRAG、PIKE-RAG、Agentic RAG、OA-RAG、OG-RAG 五个。

这里的 `+` 是 SPARQL 1.1 的**属性路径**语法，意思和正则表达式的 `+` 一样：沿这条边走一步或多步，一直走到没有边为止。OA-RAG 被找出来，是因为查询自己走了两步——OA-RAG 是一种 Agentic RAG，Agentic RAG 是一种 RAG。图里并没有"OA-RAG 是一种 RAG"这条边，这还不是推理。

SPARQL 也能查本体，因为**本体本身也是三元组**："是一种可以传递"就是 `mf:isA a owl:TransitiveProperty` 这一行，和数据存在同一张图里。所以下面这句查的是规则本身，返回 `mf:isA`：

```sparql
SELECT ?p WHERE { ?p a owl:TransitiveProperty }
```

**推理**是另一回事：推理机按本体里的声明，把隐含的事实变成图里实际存在的三元组。读到"是一种可传递"，它把"OA-RAG 是一种 RAG"真正补进图里，之后不带 `+` 的普通查询也能直接看到。全库对照：

| 查询 | 原始数据 | 推理后 |
|---|---|---|
| 谁"是一种 RAG"（只走一步，不带 `+`） | 4 个，没有 OA-RAG | 5 个 |
| 谁"是一种 RAG"（带 `+`，查询自己走） | 5 个 | 5 个 |
| 谁和 GraphRAG 对比 | 5 个 | 6 个，多了 Fabric IQ |
| 和 Kata Containers 有任何关联的（`mf:relatedTo`） | 0 个 | 3 个 |

后两行属性路径帮不上忙：只有 Fabric IQ 那边写了"对比 GraphRAG"，推理机按"对比是对称的"补出了反向；没有人写过 `relatedTo`，推理机按"十一种关系都是它的子属性"把所有边归到它下面。两者的区别在四处：

- **规则写在哪**：属性路径写在每一条查询里，换一条查询就得再写；推理的规则写在本体里，写一次，所有查询、所有工具都受益。
- **能做什么**：属性路径只会沿边走（再加反向 `^`、"或" `|`）；推理还能按对称补反向、按子属性归类、按类互斥找出矛盾，比如一个节点既被标成概念又被标成方法。
- **结果留不留**：属性路径的结果只在这一次查询里；推理补出的边留在图里。
- **谁对结果负责**：属性路径对任何关系都能用，对"扩展"写 `extends+`，引擎照样走，推出的话对不对它不管；推理只对本体里声明了可传递的关系才做。

SPARQL 自己不做推理，推理有两种接法：

- **先推理再查**：推理机先把推得出的三元组全部补进图里，SPARQL 再查补全后的图。我现在就是这样，用 owlrl。
- **查询时推理**：交给三元组库。GraphDB 在数据写入时就按规则集把推理结果全部算出来存进库（官方叫 total materialization）；Stardog 不存推理结果，查询时按规则改写查询。这两个我都还没实测。

查询时改写，也可以自己做：给可传递的关系加 `+`，给对称的关系并上 `^` 反向（`mf:contrasts|^mf:contrasts`），把子属性用 `|` 并列写出来。按现在这份本体，三条规则都能这样改写，在全库原始数据上查，结果和推理后的一样。但只能按本体的声明来改：给"扩展"也加上 `+`，从推理芯片出发会查出 agent harness，等于推出"推理芯片扩展了 agent harness"。所以规则仍写在 `ontology.ttl` 里，改写交给程序按本体生成，不靠每个写查询的人记住哪些关系能传递，也不是默认处处带 `+`。

两种方式的取舍：先推理、结果存进图，查询简单，所有工具都看得到推出的边，代价是数据膨胀、改一条边要重算它推出的结果；查询时改写，图里只存人写下的边，代价是每次查询都要改写，规则复杂了不好改写。规则少、数据小的时候两种都行；问答检索本来就在查询时沿边走，接本体时用改写更自然。

SPARQL、Cypher、GQL 这些图查询语言，本身都只是**图层面的查询**：做模式匹配，沿边走。Cypher 写 `-[:PART_OF*]->`、GQL 写量化路径，和 SPARQL 的 `+` 一样，图里有什么边就走什么边，语言本身不知道哪种关系该走、哪种不该走。差别在旁边有没有标准的语义层：

- **RDF 这一侧**，OWL 和 SHACL 都是 W3C 标准，规则和数据一样是三元组，存在同一张图里；W3C 还专门规定了 SPARQL 在 RDFS、OWL 2 RL 等推理语义下怎么回答查询（SPARQL 1.1 Entailment Regimes）。
- **属性图这一侧**，GQL（ISO/IEC 39075:2024）的"图类型"能规定有哪些节点类型、边类型、边的两端能接什么，管的是校验，没有"哪种关系可传递"这类推理语义。Neo4j 的 neosemantics 能导入 OWL，只做基础的 RDFS 推理（标签推断、子类层级）；维护者明确说不打算做完整的 OWL 推理，要的话在外面推理完再把结果导进来。

### 推理和校验是两回事

OWL 和 SHACL 都读同一份数据，做的事方向相反：

- **OWL 往外推**，按"开放世界"理解数据：没写的不等于不存在。声明了"关于"的另一端是节点，遇到一个没写类型的东西，它推断"那它就是节点"，不报错。
- **SHACL 往里查**，按"封闭世界"检查：要求必须有的，缺了就报违反，只检查，不补任何东西。

![规则、数据、推理、校验、查询：五样东西怎么连起来|900](../../asset/ekc-ontology-pipeline-2026-12-24.svg)

把这两件事混在一起，就会踩坑。我最早写"Claim 的「关于」必须指向一个节点"，用的是 `sh:class mf:Node`。可本体里声明了"关于"的另一端是节点，校验前又开了 RDFS 推理，推理机先把任何值都推成了节点，这条检查于是永远通过。指向一个不存在的节点，它也不报。改成"值必须是概念、方法、决策三个具体类之一"才报出来。推理用来补全，校验要查的是推理之前写下的东西。

## 二、把 Mindforge 写成 RDF

映射本身没有遇到表达不了的东西：

- **节点**是个体，属于概念、方法、决策三类之一，三类两两互斥；
- **关系**是对象属性，十一种都是总关系 `mf:relatedTo` 的子属性，问"两个节点有没有任何关联"时一条查询就能覆盖；
- **Claim** 和**证据项**是两个类，字段写成数据属性；
- **边要有自己的身份**。三元组本身没有身份，一条 Claim 要声明"我说明的是哪条边"，就得把边做成一个对象，带起点、终点、类型和依据。这和 RDF-star、具名图解决的是同一个问题。落到关系库里就是一张边表：代理键做主键，起点、类型、终点三者唯一，改类型等于退役旧边、建新边（见 [09](Enterprise-Knowledge-Center系列09：知识怎么进库.md)）。

"是一种"没有用 OWL 自带的 `rdfs:subClassOf`。`subClassOf` 要求两端都是类，可我的节点是个体：PIKE-RAG 是一个具体的节点，不是一个类。硬用就成了 OWL 里的"双关"（同一个 IRI 既当类又当个体），推理机的行为不好预期。所以"是一种"写成一个可传递的对象属性 `mf:isA`，效果相同，语义干净。

全库导出 207 个节点、870 条边、1317 条 Claim，共 28,661 个三元组，约 1 秒。

## 三、十一种关系，按逻辑性质分三组

不加约束时，任何边都能一路走下去，几乎每个节点都连得到其他所有节点；GraphRAG 靠跳数、权重、社区摘要在统计上压住这种噪声，本体则先定好哪种关系能走。这部分的数字和两种做法的对比见 [06](Enterprise-Knowledge-Center系列06：本体和图是什么关系.md)，这里只讲哪种关系能走。

[02](Enterprise-Knowledge-Center系列02：节点与关系的定义.md) 里十一种关系是按意思分的，每种有一条判断标准。到了本体里，要再按另一个维度分一次：**逻辑性质**。推理机不认意思，只认性质：

| 组 | 关系 | 本体里怎么写 | 推理机拿它做什么 |
|---|---|---|---|
| 可传递 | 是一种 | `owl:TransitiveProperty` | A 是一种 B、B 是一种 C，补出 A 是一种 C |
| 对称 | 对比 | `owl:SymmetricProperty` | 只写了 A 对比 B，补出 B 对比 A |
| 无 | 组成、归属、扩展、实现、使用、理论基础、约束、产出、解决 | 只是 `owl:ObjectProperty` | 不补任何东西 |

全库推理一次约 5 秒："是一种"补出 1 条，"对比"按对称补出 23 条，其余不变。

分组的依据，是看沿着走下去推出的那句话成不成立：

![哪些关系能沿着走下去|900](../../asset/ekc-transitivity-chains-2026-12-24.png)

**是一种可以传递。**B 的定义对 A 全都成立，C 的定义对 B 全都成立，所以 C 的定义对 A 也成立。OA-RAG 是一种 Agentic RAG，Agentic RAG 是一种 RAG，OA-RAG 就是一种 RAG。

**组成不传递。**组成有两种用法：

- **组件**：A 是 B 的组件、层、阶段。组件的组件还是组件，Kata 是沙箱的隔离原语，沙箱是 runtime 的执行平面，Kata 也是 runtime 的一部分。
- **子主题**：A 是 B 这个领域里讨论的话题。这是分类上的归入，每一级都是一次相关性判断，隔两三级就淡了："RAG 归在上下文工程下，上下文工程归在 harness 工程下"，推不出"RAG 是 harness 工程的组成部分"有什么意义。两种用法接在一起更糟："MCP 与 CLI 的取舍"是 MCP 下面的子话题，MCP 是 agent 协议栈的一层，推出"这次取舍是协议栈的组成部分"，读不通。

两种用法没有拆成两种关系，所以组成整体不声明传递。真要一整棵子树时，在查询里写 `mf:partOf+`，由写查询的人判断走得对不对。这和 W3C 的 SKOS（表达分类体系、主题词表的标准）是同一个做法：它的"上位词" `skos:broader` 本身不可传递，另设一个可传递的 `skos:broaderTransitive`，需要整棵树时才用。

**扩展不传递。**A 把 B 往新方向推了一步，不等于 A 把 B 的上层也推了一步。推理芯片把"模型与 harness 协同设计"延伸到了芯片层，协同设计又把 harness 工程延伸到了产品战略，可"推理芯片扩展了 harness 工程"不成立。

**归属不传递，也不是组成。**决策要有一个上层，过去写成"决策组成它所属的概念"。可决策不是概念的组成部分，是在它的范围里做的一次选择。所以单独成一种关系"归属"：起点必须是决策，不传递。一个沙箱选型归属 agent-sandbox，不等于它归属 agent-runtime。

这几条背后是本体里最基本的两种区分：**部分与整体**（组成），**子类与父类**（是一种）。前者回答"它是谁的一块"，后者回答"它属于哪一类"。早期九种关系里没有一种能干净地表达子类关系，"PIKE-RAG 是一种 RAG"这类边只好被混写进组成和扩展，第十种"是一种"就是为此加的，见 02。

## 四、规则只有一个来源

规则写成标准文件以后，最怕的是两边不一致：文档里改了，生成的文件没跟上；或者有人在节点里用了一种表里没有的关系。我的做法是让规则只有一个来源，生成的文件不手改：

1. **关系表是源头。**`_relations.md` 的「关系类型一览」每一行除了判断标准，还有一列"逻辑性质"，只能填可传递、对称、无三者之一。
2. **两个标准文件由脚本生成。**`ontology.py` 读这张表，加上 `claims.py` 里的层级和方向规则、打分模块里的等级和状态枚举，生成 `ontology.ttl`（OWL 本体）和 `shapes.ttl`（SHACL 形状），两个文件都进 git。
3. **提交时由校验把关。**`claims.py check` 会拦下四种情况：表里某种关系没写逻辑性质，或写了三者之外的值；节点里用了表外的关系类型；两个生成的文件和规则不一致；导出图谱的脚本漏了某种类型。以后新增关系类型，不写清逻辑性质就提交不了。
4. **用标准引擎跑全库。**`rdf_check.py` 把全库导出成 RDF，用 pySHACL 按 `shapes.ttl` 校验，再用 owlrl 按 `ontology.ttl` 推理。它依赖第三方库，不放进提交钩子，手动跑。

现在全库校验约 36 秒，违反 0 条。光看 0 条说明不了形状写对了，所以另有一个自测：每类错误往数据里埋一处，看对应的形状能不能报出来。镜像边、层级成环、关系指向不存在的节点、决策做理论基础的起点、决策出现在组成两端、归属的起点不是决策、等级不在三档里、「关于」指向不存在的节点、「关于关系」指向不存在的边、证据类型不在枚举里，10 类全部报出。

落地过程中又踩到两处：

- **按节点类型规定方向，会把近一半正确的边判错。**关系定义表最初给每种关系写了"典型方向"，比如"实现"从方法指向概念。写成 SHACL 一校验，44% 的边不合这个方向，而且绝大多数是对的，最多的是"概念使用概念""概念实现概念"。关系成立靠语义，不靠两端是什么类型的节点，所以方向规则只禁三种必然写反的组合（决策做理论基础、约束、实现的起点；决策出现在组成两端；归属的起点不是决策），不写成按类型的 domain 和 range。
- **数字的类型也要对齐。**第一次全库校验报了 169 条"置信度与等级不一致"，正好是已验证 Claim 的条数。原因是导出时把 Python 的浮点数 0.9 写成了十进制类型，写出来的是 0.9 的二进制近似值，和形状里的 0.9 比不相等；0.5 和 0.75 能被二进制精确表示，所以只有已验证出错。按十进制文本写入以后就对了。这类错误不在数据里，在导出那一步，没有自测和全库校验是看不出来的。

## 五、设计的变通

**个人版怎么做。**公理只用最少的几条：一种关系可传递、一种对称、三类节点互斥。推理离线跑，结果只用来看、用来查，不写回 wiki，图谱里存的仍是人写下的边。SHACL 引擎手动跑，提交钩子只保证两个标准文件和规则同步。规则表、生成脚本、校验都只有我一个人改。

**企业版要变的。**

- **规则表归领域负责人，本体要做版本管理。**新增或修改一种关系的逻辑性质，是本体变更：写明从哪个版本起生效，存量的边和推理结果按新版本重算，用到这套本体的 Agent 和报表同步更新。现在数据库副本里已经随同步存了本体文件的原文和版本号，按版本回扫还没做。
- **SHACL 进写入路径。**多人写时，校验不能等手动跑，要放在写入服务里，每次写入都按形状检查，不合规就拒绝。
- **推理放在哪。**原来设想放进三元组库：写入时物化（GraphDB 的做法）查得快，但数据量会膨胀，删一条边要回收由它推出的结果；查询时推理（Stardog 的做法）不膨胀，查询会慢一些。企业版第一阶段实际走了关系表：图和本体在 Azure SQL，可传递、对称存成关系类型表里的列，沿关系走由存储过程做，目前只走一步、不按这些性质展开（一跳时按关系挑不提升，见 10）。要让"是一种"多跳、"对比"双向，可以在存储过程里按这两列展开；要不要另上三元组库，等多跳的需求和评测结果出来再定。
- **领域本体接在知识本体旁边。**知识本体管"关于知识说了什么、有多可信"，领域本体管"业务里有什么"。按 [01](Enterprise-Knowledge-Center系列01：设计初衷与原则.md) 的设想，Claim 的「关于」可以指向领域本体里的对象，两边用同一套标准文件描述，才接得起来。

## 还没做的

- **非层级关系的存量边还没审完**：使用、对比、实现、理论基础、约束、产出、解决这七种关系的边，有 609 条既没有人工批准、也没有可用或已验证的 Claim 支撑（其中 484 条一条 Claim 都没有，125 条只有待验证的 Claim）。它们不传递，不会被推理放大，但仍会出现在查询结果里。
- **SHACL 只覆盖了一部分规则**：同义词合并、一条边只写一行、证据格式的细则这些检查还只在 `claims.py` 里，没有写成形状。
- **多跳推理没有在库里实测**：企业版用关系表，按可传递、对称展开多跳还没做；三元组库的两种推理方式也没有实测。
- **组成的两种用法没有拆开**：子树查询靠属性路径，由写查询的人判断。真要让推理机自动展开组件链，得先把组件和子主题拆成两种关系，给 96 条组成边逐条标用法。

## 相关阅读

- [Enterprise Knowledge Center 系列 02：节点与关系的定义](Enterprise-Knowledge-Center系列02：节点与关系的定义.md)——十一种关系的判断标准，"是一种"和"归属"的来由
- [Enterprise Knowledge Center 系列 05：使用与维护](Enterprise-Knowledge-Center系列05：使用与维护.md)——按本体检索 Claim，沿关系走一步的实测
- [Enterprise Knowledge Center 系列 06：本体和图是什么关系](Enterprise-Knowledge-Center系列06：本体和图是什么关系.md)——图、本体、校验各管什么，和 GraphRAG 的区别
- [PKC 系列 04：用本体的眼光看 Mindforge](../pkc/PKC系列04：用本体的眼光看Mindforge.md)——TBox 与 ABox，四级台阶
- [Enterprise Knowledge Center 系列 09：知识怎么进库](Enterprise-Knowledge-Center系列09：知识怎么进库.md)——关系类型的逻辑性质落成 relation_types 表
- [Ontology 系列 02：本体能翻译成多少 SQL](../Ontology/Ontology系列02：本体能翻译成多少SQL.md)
- [GraphRAG 系列 01：GraphRAG 的图和本体的图](../graph/GraphRAG系列01：GraphRAG的图和本体的图.md)——GraphRAG 的关系没有类型
- [RDF 1.1 Turtle](https://www.w3.org/TR/turtle/)
- [OWL 2 Web Ontology Language Profiles](https://www.w3.org/TR/owl2-profiles/)
- [Shapes Constraint Language (SHACL)](https://www.w3.org/TR/shacl/)
- [SPARQL 1.1 Query Language](https://www.w3.org/TR/sparql11-query/)
- [SPARQL 1.1 Entailment Regimes](https://www.w3.org/TR/sparql11-entailment/)
- [ISO/IEC 39075:2024 GQL](https://www.iso.org/standard/76120.html)
- [Neosemantics：Any plan to add ontological reasoning?](https://github.com/neo4j-labs/neosemantics/issues/163)
- [SKOS Simple Knowledge Organization System Reference](https://www.w3.org/TR/skos-reference/)
- [GraphDB Reasoning](https://graphdb.ontotext.com/documentation/standard/reasoning.html)
- [Stardog Inference Engine](https://docs.stardog.com/inference-engine/index)
