---
title: Enterprise Knowledge Center 系列 09：知识怎么进库
description: 构建期的三件事。22 张表分七组——本体、结构、论断、来源元数据、审计与退役、给 AI Search 的投影、app 与同步状态——结构和论断分开，审计只追加，退役 ID 永不复用，企业版要加的字段现在就留好位置。三条写入路径机制各不相同——图和本体在一个事务里按依赖顺序 upsert，写之前用正本的打分脚本复算等级、不一致就中止；文章段落切段算向量直接推 AI Search；派生数据算好整份存——但状态都在库里，同步机器上一无所有。对账靠行数、抽查、再跑一次零变化、改一条只动一条；首次全量 1317 条 Claim 复算等级全部一致，5931 段 244 万 token 四分钟入索引。
created: 2026-12-24
tags:
  - enterprise-knowledge-center
  - knowledge-governance
  - azure-sql
  - azure-ai-search
  - schema-design
  - data-sync
---

# Enterprise Knowledge Center 系列 09：知识怎么进库

> **Enterprise Knowledge Center 系列文章**
> 1. [Enterprise Knowledge Center 系列 01：设计初衷与原则](Enterprise-Knowledge-Center系列01：设计初衷与原则.md)（为什么要编译知识，六条原则）
> 2. [Enterprise Knowledge Center 系列 02：节点与关系的定义](Enterprise-Knowledge-Center系列02：节点与关系的定义.md)（什么值得成为节点、能连哪些边、边凭什么成立）
> 3. [Enterprise Knowledge Center 系列 03：Claim 的定义](Enterprise-Knowledge-Center系列03：Claim的定义.md)（一条 Claim 由什么组成、证据怎么记、什么句子才算）
> 4. [Enterprise Knowledge Center 系列 04：打分与演进](Enterprise-Knowledge-Center系列04：打分与演进.md)（等级怎么算、什么时候过期、怎么随证据变化）
> 5. [Enterprise Knowledge Center 系列 05：使用与维护](Enterprise-Knowledge-Center系列05：使用与维护.md)（别人怎么用、划不划算、日常怎么维护）
> 6. [Enterprise Knowledge Center 系列 06：本体和图是什么关系](Enterprise-Knowledge-Center系列06：本体和图是什么关系.md)（图、本体、校验各管什么，为什么不只是 GraphRAG）
> 7. [Enterprise Knowledge Center 系列 07：从图谱到本体](Enterprise-Knowledge-Center系列07：从图谱到本体.md)（把规则写成标准文件，让推理机、校验引擎和查询直接用）
> 8. [Enterprise Knowledge Center 系列 08：企业级落地的架构与边界](Enterprise-Knowledge-Center系列08：企业级落地的架构与边界.md)（正本留在原处、图和本体进 SQL、检索进 AI Search；app 只调存储过程，同步无状态）
> 9. **本文：知识怎么进库**（22 张表怎么分、三条写入路径、怎么对账、同步怎么做到无状态）
> 10. [Enterprise Knowledge Center 系列 10：问题怎么被回答](Enterprise-Knowledge-Center系列10：问题怎么被回答.md)（九步落成四次存储过程调用、相关度与门槛、三组评测、耗时与调优抓手）
>
> 个人版是怎么一路改过来的，见 [PKC 系列 01：从日记到知识库](../pkc/PKC系列01：从日记到知识库.md) 起的四篇。

[上一篇](Enterprise-Knowledge-Center系列08：企业级落地的架构与边界.md)定了架构：正本留在原处，图和本体进 Azure SQL，按意思找的进 AI Search。这篇讲构建期——表怎么分、数据怎么写进去、写进去之后怎么知道没错。后面要按本体继续调的，主要就是这里的表和写入规则。

## 一、七条设计原则

1. **SQL 只存图和本体。**节点、边、关系类型与本体文件、Claim 及其证据、关于、关系、复核、修改记录、来源元数据。不存文章正文、段落、向量，不建全文索引。
2. **数据库是正本的副本。**所有知识表只由同步写入，app 只能写自己的 `app` schema。app 改了知识表，下次同步就会被覆盖，所以干脆不让它写。
3. **结构和论断分开。**结构表 `nodes`、`edges`、`relation_types` 与论断表 `claims` 及子表分开，各有自己的修改记录。这是 EKC 01 的第二条原则，落到表上就是两组表、两张审计表。
4. **规则只实现一份。**等级、置信度、状态由正本的打分脚本算；同步时复算比对，不一致就中止。数据库只存结果，不在 SQL 里再写一遍规则。
5. **ID 永不复用，修改记录只追加。**退役清单只增不删；修改记录表不加外键，Claim 合并删除后记录仍在。
6. **企业版的位置先留好。**Claim 的"关于"带目标类型，证据项带来源系统，Claim 带抽取人，第一阶段就有这些列，到数据库成为写入端时不用改表。
7. **app 不拼 SQL。**app 只调存储过程；参数带类型和长度上限，节点和 Claim 的 ID 用正则校验后才拼进过滤条件。

## 二、22 张表分七组

![知识中心数据库的七组表|900](../../asset/ekc-schema-groups-2026-12-24.svg)

**本体**两张。`relation_types` 把十一种关系的逻辑性质存成数据：可传递还是对称、典型方向、判断标准。图查询按它决定"对比"算双向、"是一种"多跳时才展开，这是 [07](Enterprise-Knowledge-Center系列07：从图谱到本体.md) 里定下的规则。它和 `ontology.ttl` 出自正本同一张关系表，规则只有一个来源。`ontology_files` 存两个本体文件的原文和版本号，企业版改关系类型就是本体变更，要按版本回扫存量的边。

**结构**三张。`nodes` 的三类节点互斥用 CHECK 约束执行，每个节点带原处地址，任何引用都能跳回去。`edges` 用代理键，起点、类型、终点三元组唯一，改类型等于删旧边建新边；`basis`（有依据、依据弱、无依据）由支撑它的 Claim 的等级算出，`review_state`（候选、已批准、未审批）来自节点的审批记录，两列都是 02 里"边凭什么成立"的落地。`node_aliases` 给问答认节点用，企业版里别名是合并同义节点的依据。

**论断**七张。`claims` 一条一行，ID 沿用正本的稳定 ID；等级、状态是脚本算的派生字段，另记脚本给出的依据和算它时的规则版本。三种往外连的线分三张表，03 里强调过不能混：证据项进 `claim_evidence`，带四档类型、四种立场、降档后的有效档，"失效"只标记不删除；Claim 之间的支持、反驳、限定、取代进 `claim_relations`；关于哪个节点进 `claim_about`，关于哪条边进 `claim_about_edge`。`claim_sources` 记来源文章，`claim_reviews` 记最近一次复核的结论。

**来源元数据**一张。`sources` 只有标题、路径、描述、系列、标签和原处地址，没有正文。问答引用、文章目录、"看原文"都用这里的地址。

**审计与退役**三张。`claim_changes` 和 `node_changes` 把正本的修改记录逐行入库，按原文行的哈希去重，只追加，不加外键。`retired_ids` 收退役的 Claim 和节点 ID，同步时发现有 Claim 用了退役 ID 就中止。

**投影**两张。`search_claims`、`search_nodes` 是给 AI Search indexer 读的扁平化副本，由同步从主表物化。为什么要单独两张表而不是视图，下一节说。

**app 与同步状态**六张。app 能写的只有反馈、维护建议、查询记录；派生数据 `derived` 也放这里，因为它不是知识、是展示用的汇总。同步状态两张：`sync_runs` 记每次同步到哪个提交、各表增删改多少，`chunk_state` 记每篇文章段落的签名和段数。

和 EKC 系列各篇"企业版要变的"逐条对照，第一阶段落在哪张表、第二阶段还要改什么，我放在仓库的设计文档里，这里只举四条：

| 系列里的要求 | 第一阶段怎么落 | 第二阶段 |
|---|---|---|
| 证据四档类型、四种立场、只追加（03） | `claim_evidence` 的 `tier`、`stance`、`invalid`；同步只追加 | 写入服务拒绝删除证据项 |
| 边凭什么成立（02） | `edges.basis` 与 `review_state` 由同步按 Claim 等级与审批记录算出 | 候选边进审核队列，按领域分发 |
| 抽取人和复核人分开（01、04） | `claims.extracted_by`、复核人照正本填 | 写入服务检查复核人不等于抽取人 |
| 「关于」可指向领域本体对象（01、03） | `claim_about.target_kind` 只有 node | 加 domain_object，指向领域本体 |

## 三、投影表为什么是表不是视图

AI Search 的 Azure SQL indexer 支持增量，靠的是 SQL 的集成变更跟踪：只处理变了的行，删除也能识别。它有三个前提：只对表有效，视图只能用高水位列；索引的键要等于表的主键；主键必须是非聚集的。所以给 indexer 读的扁平数据只能由同步脚本物化成表，开变更跟踪（库级保留七天），主键非聚集。物化时按哈希比对，没变的行不动，变更跟踪里就只有真正变了的。

还有一个实际跑才知道的前提：indexer 用托管标识连 SQL 时，要先在 SQL **服务器**上给 AI Search 的标识一个 Reader 角色，它要读到服务器地址；库内再建对应用户，只读两张投影表。

## 四、三条写入路径

![三条写入路径|900](../../asset/ekc-three-write-paths-2026-12-24.svg)

**A，图和本体进 SQL。**Python 一侧复用正本自己的解析代码：节点与边读图谱导出文件，Claim 与证据项用正本的解析函数，关系类型用生成本体文件的同一段代码，修改记录用同一个切分函数。不另写解析器，正本的写法变了这里自然跟着变。解析完先复算：1317 条 Claim 用正本的打分脚本重算等级和状态，和 Markdown 里写的任何一条不一致就中止，不写 SQL 也不推索引。然后把完整快照交给一个存储过程，在一个事务里写：先校验快照自身（边的两端、关系类型、Claim 的主节点都得在快照里），再删除正本里没有了的行（子先父后），再按依赖顺序写入——本体、节点、边、来源、Claim——按 `content_hash` 只写变了的行；修改记录只追加；最后重建两张投影表，记一行 `sync_runs`。带演练参数时整笔回滚，只看会改什么。

两处有意的取舍：只同步本体里定义过类型的边，节点页里由"相关"字段生成的 50 条无类型连线只为图谱显示，不进 `edges`；别名按库的排序规则不区分大小写，只差大小写的两个别名算一个，认节点本来就先转小写，不受影响。

**B，文章段落进 AI Search。**只读目录白名单里 git 跟踪的公开文章，私人目录物理上读不到。切段按一到三级标题切，段落带标题路径作前缀；代码块整块保留不拆，单块超 2500 字符截断；一节超过 1600 字符按空行再切到约 1200，没有空行的大表格和长列表按行再切，相邻块重叠 150 字符；图片行丢弃，不足 40 字符的小节丢弃。文档键只许字母、数字和少数符号，路径里的中文和斜杠不能直接当键，所以 `chunk_id` 是路径哈希的前 16 位加序号，`article_path` 单独做过滤字段。每篇文章记一个签名（正文、引用它的节点、切段参数一起算），签名没变的篇跳过；变了的整篇重算向量、重推，多出的旧段删除；原处删掉的文章，它的全部段落删除。嵌入文本是"文章标题 > 标题路径"加换行加正文，让向量带上下文。

**C，派生数据进 SQL。**文章目录、统计（字数、标签、系列、链接健康）、时间轴（每篇的首次提交和提交次数、按周的图谱快照、各期知识差距报告）、学习路径和题库、周报，五份 JSON 由同步任务从正本和它的 git 历史算好，每份带算它时的正本提交号，整份替换进 `app.derived`。页面整份读、会话内缓存一次。图谱不在这里：它由一个存储过程从表现算，形状和原来的图谱导出文件一致，这样图谱页看到的就是 SQL 里的数据，不是另一份拷贝。

三条路径为什么不合成一条：图和本体要校验、要事务、要审计，走 SQL 存储过程；段落只是检索副本，正本在原处，直接推 AI Search 省一跳；派生数据是展示用的汇总，算好整份存，页面不用在浏览器里重算。

## 五、对账

写进去之后怎么知道对不对，我用了五种办法，每一步做完都跑一遍：

- **行数对正本**。首次全量：关系类型 11、节点 207、边 870、来源 334、Claim 1317、证据项 2247、关于 1780、关于关系 341、Claim 关系 29、修改记录 1508 加 228、退役 ID 51；两张投影表 1317 和 207。索引那边，`mf-claims` 和 `mf-nodes` 首次运行 1317 和 207 条、零失败，`mf-chunks` 5931 段等于切段数。
- **抽查**。随机 20 条 Claim，论断、等级、状态、时效、首次出现、主节点、证据数、关于、关于关系数逐字段比对，零差异。
- **再跑一次是零变化**。三条路径都是。
- **改一条只动一条**。临时改一条 Claim 的引文，同步只更新这一条和它的投影行，改回后同样只动这一条。删掉一篇文章的最后一节再同步，只重推那一篇的 11 段、删 1 段，3 秒。
- **图查询对前端**。同样三个入口沿关系走一步，走过的边 29 等于 29，入口节点上的 Claim 31 等于 31。

数字上有两处与正本图不同，上面已经说过原因：边 870 对 920，别名 611 对 613。还有 49 处 Claim 来源指向日记等不公开内容，按白名单不入库。

## 六、同步机器上一无所有

同步跑在正本仓库的 GitHub Actions 上：正本 push 到主分支且改了文章或 wiki 就跑，每晚兜底一次，可手动触发并选全量重推；同一时间只跑一个。登录 Azure 用 OIDC 联合凭据，没有密钥。三条路径顺序执行，约三分钟。

状态都在库里。段落同步的签名表原来是本机的一个 JSON 文件，改成 `chunk_state` 表后，把本机状态灌进去、空跑一次零变化，就接上了；换一台运行器照样接得上。图和本体以正本提交号为状态，派生数据带提交号。

几个在运行器上才碰到的事：Ubuntu 软件源里的 go-sqlcmd 停在 1.5 版，解析几 MB 的单行 `EXEC` 直接报语法错误，装 GitHub Release 上的新版才过；sqlcmd 会把很长的 `FOR JSON` 输出按两千字符折行，对账脚本要先拼回去再解析；快照里出现 `$(` 会被 sqlcmd 当变量，要关掉变量替换。

## 七、索引怎么配

查询时用到的几项在建索引时就定下了：中文分析器把关键词切成词；向量 3072 维、HNSW；向量化器指向 Azure OpenAI 的嵌入部署，AI Search 用托管标识调用，查询时把问题转成向量，调用方不用自己算；语义配置里段落索引的标题是 `title`、正文是 `content`、关键词是 `tags`，Claim 索引的标题是论断、正文是引文，节点索引的标题是节点名、正文是摘要，语义重排按这些字段给前 50 条重新打分；过滤字段有文章路径、节点 ID、Claim ID、等级、状态、时效类别、分类，按来源、节点、等级缩小范围时用。

## 后续按本体要调的

- `relation_types` 现在只用到可传递、对称两种性质；域和值域、典型方向已经在表里，图查询还没用上。
- `claim_about.target_kind` 加 `domain_object`，让 Claim 能"关于"领域本体里的对象，不只是节点。
- SHACL 形状校验现在在正本提交时跑，同步写库前可以再跑一遍，和复算等级一样作为中止条件。
- 切段跳过"参考资料""相关阅读"这类只有链接的小节；给每篇文章设篇内命中上限。这两条是检索实测出来的，在[下一篇](Enterprise-Knowledge-Center系列10：问题怎么被回答.md)说。
- 客户场景里段落这一路可以换成 AI Search 的 SharePoint 索引器，由平台直接从原处建索引。

表与存储过程的可执行定义和设计理由见 [mindforge-managed-app 仓库](https://github.com/huqianghui/mindforge-managed-app/tree/main/infra/sql)。

## 相关阅读

- [Enterprise Knowledge Center 系列 02：节点与关系的定义](Enterprise-Knowledge-Center系列02：节点与关系的定义.md)——边的依据与审批状态从哪来
- [Enterprise Knowledge Center 系列 03：Claim 的定义](Enterprise-Knowledge-Center系列03：Claim的定义.md)——三种往外连的线为什么分三张表
- [Enterprise Knowledge Center 系列 07：从图谱到本体](Enterprise-Knowledge-Center系列07：从图谱到本体.md)——关系类型的逻辑性质，`relation_types` 表的来源
- [Enterprise Knowledge Center 系列 08：企业级落地的架构与边界](Enterprise-Knowledge-Center系列08：企业级落地的架构与边界.md)——谁存什么、谁写谁读
- [Azure SQL indexer 文档](https://learn.microsoft.com/en-us/azure/search/search-how-to-index-sql-database)——集成变更跟踪的三个前提
- [Vectors in Azure AI Search](https://learn.microsoft.com/en-us/azure/search/vector-search-overview)
