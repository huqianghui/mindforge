---
title: "广义 Computer Use ⊃ Browser Use——操作 UI 层而非 API 层；Chrome integration 是接入方式而非中间层，狭义\"原生桌面 Computer Use\"与 Browser Use 是并列执行路径"
id: computer-use-c01
tags:
  - wiki
  - claim
---

### Claim: 广义 Computer Use ⊃ Browser Use——操作 UI 层而非 API 层；Chrome integration 是接入方式而非中间层，狭义"原生桌面 Computer Use"与 Browser Use 是并列执行路径
- **ID**：computer-use-c01
- **关于**：[[computer-use]]
- **来源**：[[Computer-Use与Browser-Use系列01：概念与产品形态]]、[[Computer-Use与Browser-Use系列09：三条执行路径对比]]
- **首次出现**：2026-08-29
- **最近更新**：2026-10-14
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-08-29｜支持｜[[Computer-Use与Browser-Use系列01：概念与产品形态]]
  - 推断｜2026-08-29｜支持｜[[Computer-Use与Browser-Use系列09：三条执行路径对比]]

> Computer Use 是广义 GUI 操作能力（桌面应用 + 浏览器），Browser Use 是其浏览器子集。Codex 侧四种浏览器形态（内置 `@Browser`、Chrome extension `@Chrome`、Playwright、Orca 内嵌 Browser）的本质差异是 **Profile 边界**——是否复用用户真实浏览器的登录态。认证三链路（桌面应用 provider / 扩展继承 / 独立会话）相互独立，Azure OpenAI provider 实测可用。

> 2026-10-14 精化（系列一 10-13 重写 + 系列九）：包含关系按**广义**理解——Computer Use 作为 GUI 控制的总类目覆盖桌面应用与浏览器。需要精确的两处：① **Chrome integration 不是中间层**，旧版"Computer Use → Chrome integration → Browser Use"三层树不成立，Chrome integration 只是 Browser Use 接入用户 Chrome 的一种方式（也可接内置 / 独立浏览器）；② **狭义用法下并列**——讨论执行路径时，"原生桌面 Computer Use"（OS 辅助功能 + 窗口截图 + 系统输入）与 Browser Use（浏览器接口）是两条平行路径，系列九的三路径对比即在此口径下。另外两处修正：Profile 边界只是"会话边界"一维，与显示形态（headless / headed）独立；"认证三链路相互独立"修正为"用途不同、实现可能耦合"（见系列九认证 Claim）。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.8→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 0e3e21f5
