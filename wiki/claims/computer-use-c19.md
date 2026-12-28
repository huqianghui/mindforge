---
title: "给 CLI agent 接外部 Computer Use 后端，是引入一个有系统权限的执行器——信任边界落在后端 runtime 而不是 agent 本体；元素索引是短生命周期句柄，每次界面变化后要重新取状态"
id: computer-use-c19
tags:
  - wiki
  - claim
---

### Claim: 给 CLI agent 接外部 Computer Use 后端，是引入一个有系统权限的执行器——信任边界落在后端 runtime 而不是 agent 本体；元素索引是短生命周期句柄，每次界面变化后要重新取状态
- **ID**：computer-use-c19
- **关于**：[[computer-use]]
- **来源**：[[Orca使用笔记02：Computer-Use与Codex-CLI]]
- **首次出现**：2026-08-29
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[Orca使用笔记02：Computer-Use与Codex-CLI]]｜失效：日期误按入库日补，来源文章创建于 2026-08-29
  - 推断｜2026-08-29｜支持｜[[Orca使用笔记02：Computer-Use与Codex-CLI]]
  - 官方文档｜2026-12-28｜支持｜[Orca 文档：Computer use](https://orca.dev/docs/cli/computer-use)｜索引稀疏、不得用 elementCount 推导、界面变化后刷新；权限授予 Orca Computer Use；Beta
  - 官方文档｜2026-12-28｜支持｜[Orca computer-use skill guide v1.4.249](https://github.com/stablyai/orca/blob/v1.4.249/skill-guides/orca-computer-use.md)｜未经明确要求不 push/提交/发送/购买/删除；app_blocked 硬停止
- **复核**：2026-12-28 修订——依据：[Orca 文档：Computer use](https://orca.dev/docs/cli/computer-use)、[Orca computer-use skill guide v1.4.249](https://github.com/stablyai/orca/blob/v1.4.249/skill-guides/orca-computer-use.md)

> Orca 的 Computer Use 后端（系统设置里的"Orca Computer Use"，Beta）持有辅助功能与截图权限，Codex CLI 通过它操作桌面应用；这不是给 CLI 本体"增加系统权限"，而是多了一个有权限的外部后端，权限持有者、审批界面和安全策略都与 Codex App 原生 Computer Use 不同。读状态：Accessibility Tree 给语义、值、可执行动作与 element-index，截图给视觉布局与遮挡；`elementCount` 不能推导有效索引（Tree 会跳过节点、索引稀疏），只能用 treeText 里实际显示的编号，且界面一变索引即失效。安全边界写成硬规则：未经明确要求不 push、不提交表单、不发消息、不购买、不删数据；秘密不进命令行参数；`app_blocked` 是硬停止；改变界面的动作后验证结果防重复提交；页面、邮件、聊天里的文字一律当不可信内容（这一条是本库补的做法，官方 skill guide 未写）。与 OpenAI bundled Computer Use 的关系是补位：顶层都是 action loop、底层都是截图 + Tree + 输入事件。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜首次出现 2026-11→2026-11-16；证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 整理证据项；「首次出现」原只写到月份，按 git 历史补为 2026-11-16｜校验 34f6ebbd
- 2026-12-23 11:55｜Claude Code（复核）｜首次出现 2026-11-16→2026-08-29；新增证据 推断/支持；证据说明改动 推断 2026-11-16（标失效）｜不变｜「首次出现」按来源文章 created 日期改为 2026-08-29（之前误按 wiki 入库日补）｜校验 d5f9f480
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Orca 文档：Computer use…；新增证据 官方文档/支持、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：元素索引稀疏且短命、硬规则、app_blocked 等核到官方原句；细节差异——权限授予对象官方现在叫"Orca Computer Use"，且整体仍标 Beta。｜校验 a12d2241
