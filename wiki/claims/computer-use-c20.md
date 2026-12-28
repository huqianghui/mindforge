---
title: "桌面操作的\"动作成功\"不等于\"效果达成\"——能读回值的写入才算已验证，合成键盘输入只报未验证；Tree 管语义、截图管视觉，坐标是窗口局部坐标且要按截图缩放换算"
id: computer-use-c20
tags:
  - wiki
  - claim
---

### Claim: 桌面操作的"动作成功"不等于"效果达成"——能读回值的写入才算已验证，合成键盘输入只报未验证；Tree 管语义、截图管视觉，坐标是窗口局部坐标且要按截图缩放换算
- **ID**：computer-use-c20
- **关于**：[[computer-use]]
- **来源**：[[Orca使用笔记02：Computer-Use与Codex-CLI]]
- **首次出现**：2026-08-29
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-08-29｜支持｜[[Orca使用笔记02：Computer-Use与Codex-CLI]]｜步骤：Orca 下合成键盘输入报"未验证"，能读回值的写入才报已验证
  - 官方文档｜2026-12-28｜支持｜[Orca computer-use skill guide v1.4.249](https://github.com/stablyai/orca/blob/v1.4.249/skill-guides/orca-computer-use.md)｜verified=读回值；unverified（synthetic input / accessibility action unasserted / suspected noop）；窗口局部坐标与 scale 换算
  - 官方文档｜2026-12-28｜限定｜[Orca issue 33511](https://github.com/stablyai/orca/issues/33511)｜macOS 上经辅助功能路径的 type-text 可被标 verified，所以"合成键盘只报未验证"是针对合成输入路径
- **复核**：2026-12-28 确认——依据：[Orca computer-use skill guide v1.4.249](https://github.com/stablyai/orca/blob/v1.4.249/skill-guides/orca-computer-use.md)、[Orca issue 33511](https://github.com/stablyai/orca/issues/33511)

> 原则是先观察、单步动作、立即复查，因为界面会随焦点、滚动、导航和异步渲染变化，用旧状态连续盲操作很容易点错。读状态时 Accessibility Tree 给控件语义、值、frame、可执行动作和元素索引，截图用来确认布局、遮挡和 Tree 没暴露的信息；元素数量不能用来推导有效索引，Tree 会跳过节点，索引是稀疏的，只能用文本里真实出现的编号。写入时文本框暴露 value 就优先 set-value，provider 能读回新值时给出"已验证的写入"；合成键盘输入（synthetic input）报"未验证"，经辅助功能读回的写入才可能报"已验证"，动作返回成功不代表文字落进了目标字段，必须看返回状态。不要猜辅助动作的名字，只用元素列出的那几个。坐标兜底时用的是当前窗口的局部坐标，截图缩放不为 1 时要先换算。敏感文字不要出现在 shell 历史里（从标准输入传），而且部分平台的动作内容会经过临时文件，除非用户明确要求，不代输密码和令牌。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.7→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 cc3b7485
- 2026-12-28 09:47｜claims.py score｜只重算派生字段｜状态 active→stale｜按 wiki/_scoring.md 重算派生字段｜校验 cc68045e
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-11-24→2026-12-28；复核 （无）→2026-12-28 确认——依据：[Orca computer-use sk…；新增证据 官方文档/支持、官方文档/限定；引文改写｜状态 stale→active｜确认：官方 skill guide 当前仍写明 verified 即读回值、合成键盘输入报 unverified、坐标为窗口局部坐标并要按 screenshot.scale 换算；官方还细分了验证状态，可作补充。｜校验 e0e3bcfe
