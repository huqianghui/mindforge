---
title: "Jev skill 是\"条件默认\"不是\"优先选择\"——DOM 可观察/目标明确/有程序化验收/动作可逆的网页任务默认 jev-browser；纯视觉、跨 App、有 stakes 动作与用户点名各有归口；桌面 Computer Use 尚无有效数据"
id: computer-use-c16
tags:
  - wiki
  - claim
---

### Claim: Jev skill 是"条件默认"不是"优先选择"——DOM 可观察/目标明确/有程序化验收/动作可逆的网页任务默认 jev-browser；纯视觉、跨 App、有 stakes 动作与用户点名各有归口；桌面 Computer Use 尚无有效数据
- **ID**：computer-use-c16
- **关于**：[[computer-use]]、[[system-one-model]]
- **关于关系**：[[computer-use]] `uses` [[system-one-model]]
- **来源**：[[Computer-Use与Browser-Use系列08：Jev与Codex实践]]
- **首次出现**：2026-09-27
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-27｜支持｜[[Computer-Use与Browser-Use系列08：Jev与Codex实践]]
  - 官方文档｜2026-12-28｜限定｜[browser-use/jev-ultrafast README](https://github.com/browser-use/jev-ultrafast)｜该仓库已并入 Browser Use 的 ultrafast 模式，仅保留为最初实验；`Agent(task, mode='ultrafast')`
  - 官方文档｜2026-12-28｜支持｜[TypeSafe 文档：Introduction](https://docs.typesafe.ai/introduction)｜Jev 对结构化 state 回答类型化问题，无文本生成
- **复核**：2026-12-28 修订——依据：[browser-use/jev-ultrafast README](https://github.com/browser-use/jev-ultrafast)、[TypeSafe 文档：Introduction](https://docs.typesafe.ai/introduction)

> 三层分清：API（`POST /v1/systemone`，不接受截图，不能替换 Codex 通用模型）/ skill 指导（官方 `typesafe-ai` skill 装了不等于每步 UI 决策都经过 Jev）/ UI 执行器（`browser-use/jev-ultrafast` 读 DOM 一次选动作与目标——该仓库已并入 Browser Use 的 ultrafast 模式、仅留作最初实验；`awlevin/typesafe-computer-use` OCR + 辅助功能树；skill 名字本身不提供互斥，执行器才需要锁）。"事后询问"（Codex 已决定再让 Jev 判一次）纯增加请求只会更慢，"接管循环"才是提速来源。两个新 skill `jev-browser` / `jev-desktop`：允许自动选择、执行前告知、低置信度交回、`receipt.json`/`result.json` + 独立 `verified_success`（不直接接受模型 DONE）；任务文件只放目标与验收不放凭据；互斥分层——两 Jev 入口全机锁（程序强制）/ 与系统工具 `native-begin`/`native-end` 预约（协作式）/ OS 级不存在不能宣称。路由规则：网页纯视觉/canvas/iframe/跨站点长流程→系统 Browser（Jev 不看截图、跨 origin 停止交回）；macOS 应用→系统 Computer Use（jev-desktop 待 Accessibility 权限修复后重测）；付款/删除/不可撤销提交→任一执行器都走人工确认（错误成本主导与判断模型无关，见 [[cost-per-task]]）；用户点名最高优先级。桌面无成绩原因：系统侧 ScreenCaptureKit -3811 两次、Jev Desktop 缺 Accessibility 权限（22.4 s 是启动失败耗时非成绩），未改权限未重启掩盖。confidence 不是正确率，`min_confidence: 0.4` 未用结果标签校准（[[confidence-calibration]]）。升级为优先选择还差四个实验：桌面复测、难任务集、三臂对照加 Codex 原生批量规划、writer 优化两组同步。

## 修改记录

- 2026-12-23 11:48｜迁移（第 4 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 33aa80d1
- 2026-12-25 14:23｜/edge-claims｜关于 computer-use→computer-use、system-one-model；关于关系 （无）→computer-use `uses` system-one-model｜不变｜边 Claim 归位：Jev skill 作为条件默认进入 computer-use 的选路（2026-12-25 第三轮，用户确认准则）｜校验 5532e763
- 2026-12-28 16:57｜/revalidate｜最近更新 2026-09-28→2026-12-28；时效类别 产品与服务→理论与方法；复核 （无）→2026-12-28 修订——依据：[browser-use/jev-ultr…；新增证据 官方文档/限定、官方文档/支持；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：API 形态（POST /v1/systemone、状态是结构化 JSON 不吃截图）核到；但 browser-use/jev-ultrafast 仓库已声明并入 Browser Use 的 ultrafast 模式，只作"最初的实验"保留，正文把它当现行执行器要改；路由策略与"桌面无成绩"是自己的实验结论，外部无从核。｜校验 a80918ae
