---
title: Enterprise Knowledge Center 系列 08：企业级落地的架构与边界
description: 把前七篇的设计落到 Azure 上，第一阶段的架构定成三句话——原始内容留在原处（GitHub 或 SharePoint），图和本体进 Azure SQL Database，按意思找的检索进 Azure AI Search；应用包里只有代码，只连 SQL、只调存储过程，需要按意思找时由 SQL 用自己的托管标识去问 AI Search。真正决定架构的不是技术选型，而是租户放行了哪个 connector、管理 key 在运行时拦不拦得住。同步跑在正本旁边的 GitHub Actions 上，用 OIDC 换令牌，本机不留任何状态。
created: 2026-12-24
tags:
  - enterprise-knowledge-center
  - knowledge-governance
  - azure-sql
  - azure-ai-search
  - managed-app
  - architecture
---

# Enterprise Knowledge Center 系列 08：企业级落地的架构与边界

> **Enterprise Knowledge Center 系列文章**
> 1. [Enterprise Knowledge Center 系列 01：设计初衷与原则](Enterprise-Knowledge-Center系列01：设计初衷与原则.md)（为什么要编译知识，六条原则）
> 2. [Enterprise Knowledge Center 系列 02：节点与关系的定义](Enterprise-Knowledge-Center系列02：节点与关系的定义.md)（什么值得成为节点、能连哪些边、边凭什么成立）
> 3. [Enterprise Knowledge Center 系列 03：Claim 的定义](Enterprise-Knowledge-Center系列03：Claim的定义.md)（一条 Claim 由什么组成、证据怎么记、什么句子才算）
> 4. [Enterprise Knowledge Center 系列 04：打分与演进](Enterprise-Knowledge-Center系列04：打分与演进.md)（等级怎么算、什么时候过期、怎么随证据变化）
> 5. [Enterprise Knowledge Center 系列 05：使用与维护](Enterprise-Knowledge-Center系列05：使用与维护.md)（别人怎么用、划不划算、日常怎么维护）
> 6. [Enterprise Knowledge Center 系列 06：本体和图是什么关系](Enterprise-Knowledge-Center系列06：本体和图是什么关系.md)（图、本体、校验各管什么，为什么不只是 GraphRAG）
> 7. [Enterprise Knowledge Center 系列 07：从图谱到本体](Enterprise-Knowledge-Center系列07：从图谱到本体.md)（把规则写成标准文件，让推理机、校验引擎和查询直接用）
> 8. **本文：企业级落地的架构与边界**（正本留在原处、图和本体进 SQL、检索进 AI Search；app 只调存储过程，同步无状态）
> 9. [Enterprise Knowledge Center 系列 09：知识怎么进库](Enterprise-Knowledge-Center系列09：知识怎么进库.md)（22 张表怎么分、三条写入路径、怎么对账、同步怎么做到无状态）
> 10. [Enterprise Knowledge Center 系列 10：问题怎么被回答](Enterprise-Knowledge-Center系列10：问题怎么被回答.md)（九步落成四次存储过程调用、相关度与门槛、三组评测、耗时与调优抓手）
>
> 个人版是怎么一路改过来的，见 [PKC 系列 01：从日记到知识库](../pkc/PKC系列01：从日记到知识库.md) 起的四篇。

前七篇说的是知识中心该长什么样：存论断不存事实，结构和论断分开管，规则必须能执行，改动必须留审计，本体从一开始就有。这些在我的个人库里都是 Markdown 文件和几段 Python 脚本，应用把文章、图谱 JSON 打包进去，检索在浏览器里完成。一个人用够了，拿给别人用就不够：内容和应用绑在一起，谁都能改，谁改了不知道，部署一次一百多兆。

从这一篇起写落地：同一套知识，放到 Azure 上，用 Copilot Studio 的 managed app 当前端，按企业的规格来做。这篇讲架构和边界，也就是谁存什么、谁能写谁能读；下一篇讲数据怎么进去，再下一篇讲问题怎么被回答。三篇共用这篇的架构，后两篇不再重复。

## 一、三条前提

动手前先定了三件事，后面所有取舍都从它们推出来。

**原始内容留在原处。**文章、图片、视频、节点页、Claim 文件，在哪就留在哪：我的是 GitHub 仓库（经 GitHub Pages 发布），客户的是他们的 SharePoint。知识中心只存查询用的副本，所有"看原文"和回答里的引用都跳回原处。副本丢了可以从原处完整重建，所以它可以大胆地删、大胆地重建。

**SQL 只存图和本体，按意思找的都在 AI Search。**节点、关系、关系类型的逻辑性质、本体文件、Claim 及其证据和修改记录、来源文章的元数据进 Azure SQL Database；文章段落、Claim 和节点的检索投影进 Azure AI Search，关键词、向量、语义重排都在那边做。SQL 不存正文、不存向量、不建全文索引。分工只有一句话：本体查询、结构化查询、图查询走 SQL，按意思找走 AI Search。

**应用里没有数据。**app 包里只有代码。图谱由存储过程从表现算，统计、时间轴、学习路径、周报这些派生数据由同步任务算好存进库里，app 整份读。同步也不靠哪台机器，跑在正本旁边的 GitHub Actions 上。

## 二、架构与数据流

![知识中心企业级落地的架构与数据流|900](../../asset/ekc-enterprise-architecture-2026-12-24.svg)

九条数据流按编号说：

1. 正本一有 push，同步任务就读最新提交。
2. 图和本体解析后写进 SQL：同步时用正本的打分脚本复算每条 Claim 的等级，和 Markdown 里写的不一致就中止、不写库，规则只有一份实现。派生数据也在这一步算好写入。
3. 公开文章切成段落、算好向量，直接推进 AI Search 的 `mf-chunks` 索引，不经过 SQL。
4. Claim 和节点的检索投影由 AI Search 的 indexer 每五分钟从 SQL 的两张投影表拉变更，索引永远跟 SQL 一致。
5. app 只有一个数据连接——SQL Server connector，用库内账号登录，而且只能执行存储过程。
6. 存储过程需要按意思找时，用 SQL 服务器自己的托管标识去调 AI Search，只读。
7. AI Search 的向量化器用托管标识调 Azure OpenAI 的嵌入模型，查询时把问题转成向量，调用方不用自己算。
8. app 先让小模型按图谱的节点名和别名改写问题（见 10），检索完拼好上下文再调回答模型。
9. 回答里的引用、目录里的"看原文"，都在新标签页打开原处的地址。

第 5 条和第 6 条合起来就是这个架构最要紧的一句话：**app 只连 SQL，SQL 替 app 去问 AI Search。**为什么绕这一圈，第四节说。

## 三、第一道门是租户放行了哪个 connector

managed app 的内容安全策略只允许同源请求，访问外部数据只能经过平台的 connector，而 connector 能不能用由租户的数据防泄漏策略（DLP）决定。我在环境里查了一遍：SQL Server 放行，PostgreSQL 和 MySQL 阻止，Azure AI Search 放行，自定义 connector 阻止。

我原来的终态方案写的是 PostgreSQL，在这个租户里根本连不上。企业落地的第一道门不是数据库选型，是治理团队放行了什么。这也是为什么第一阶段不建自己的 API：自定义 connector 被阻止，建了也进不来。

## 四、为什么 app 只连 SQL

AI Search 也有放行的 connector，一开始我是打算让 app 直接连它检索的。两件事让我改了主意。

第一，这个 connector 的连接只有一种认证方式：管理 key。第二，app 配置里能声明只放行哪些动作，但这个声明平台只对共享连接强制执行，AI Search 的连接不是共享连接。我在正式运行时的 Preview 环境里测了一遍：列出索引成功，写入一篇文档也成功，返回 201，文档真的进了索引。经这个 app 等于把管理 key 的全部能力交给了每一个用户。

换成 SQL 去问 AI Search 之后，身份是 SQL 服务器的托管标识，在 AI Search 上只有读索引数据的角色。同一个检索请求返回 200，结果和 connector 路径一样；写入返回 403。SQL 这一侧再收一层：调外部接口的权限只授给一个证书用户，用这张证书给唯一一个调 AI Search 的存储过程签名，app 的账号只能执行对它开放的查询过程，表一张都碰不到。

还有一个附带的好处：AI Search connector 只给了三种检索动作（向量、自然语言向量、语义混合），没有普通关键词搜索；SQL 直接调 REST 接口，索引的全部查询能力都能用。

## 五、无状态：同步跑在正本旁边

原来的做法是本机一个定时任务，每晚检查正本有没有新提交，有就同步、构建、发布。这台机器关了就什么都不动，缓存文件也在它上面。企业级应用不该有这种机器。

现在同步是正本仓库的 GitHub Actions 工作流：正本 push 到主分支且改了文章或 wiki 就跑，每晚兜底一次，也能手动触发。登录 Azure 用的是 OIDC 联合凭据：在应用注册上声明"这个仓库的主分支签发的令牌可以换我的令牌"，没有任何密钥要保存、要轮换。段落同步原来记在本机一个 JSON 文件里的状态，改成库里一张表；图和本体的同步本来就以正本的提交号为状态。三条写入路径顺序跑完约三分钟，重跑一次是零变化。

app 这边，包里原来还带着整张图谱 JSON 和几份派生数据，现在图谱由一个存储过程从表现算，派生数据由同步任务算好写进库里，app 包只剩 55 个文件、3 MB。代码只在改动时发布，内容变了不需要重新发布应用。

## 企业版还差什么

- **私网**。现在是公网终结点加防火墙，放行 Azure 服务和本机地址。SQL 防火墙不支持服务标签，Power Platform 的出站地址只能整体放行。私有终结点要等平台的虚拟网络支持覆盖到 managed app 的 connector 调用。
- **按人的权限**。内容对所有读者一样，没做行级安全；企业版按领域或来源系统裁剪时再加。
- **写入服务**。第一阶段数据库是只读副本，维护建议批准后仍由脚本写回 Markdown 再同步进来。第二阶段数据库成为写入端，写入服务要校验形状、算等级、记登录身份。
- **Copilot Studio agent**。用同一个 SQL connector、同一组存储过程当工具，不另开 AI Search 连接。

设计稿、实施记录、表和存储过程的完整定义都在 [mindforge-managed-app 仓库的 docs 目录](https://github.com/huqianghui/mindforge-managed-app/tree/main/docs)，Bicep 与 SQL 脚本在 [infra 目录](https://github.com/huqianghui/mindforge-managed-app/tree/main/infra)。

## 相关阅读

- [Enterprise Knowledge Center 系列 01：设计初衷与原则](Enterprise-Knowledge-Center系列01：设计初衷与原则.md)——六条原则里"规则必须能执行""改动必须留审计"在这里落成表和权限
- [Enterprise Knowledge Center 系列 09：知识怎么进库](Enterprise-Knowledge-Center系列09：知识怎么进库.md)——表怎么分、三条写入路径、对账
- [Enterprise Knowledge Center 系列 10：问题怎么被回答](Enterprise-Knowledge-Center系列10：问题怎么被回答.md)——查询链路、评测、耗时与调优
- [SQL Server connector 文档](https://learn.microsoft.com/en-us/connectors/sql/)
- [Azure SQL indexer 文档](https://learn.microsoft.com/en-us/azure/search/search-how-to-index-sql-database)
- [sp_invoke_external_rest_endpoint](https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-invoke-external-rest-endpoint-transact-sql)
