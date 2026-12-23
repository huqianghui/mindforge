---
title: "实践位置——UI 动作判断与模型/effort 路由；Jev 只判断不执行、不看图、不授权，确定性代码守边界"
id: system-one-model-c05
tags:
  - wiki
  - claim
---

### Claim: 实践位置——UI 动作判断与模型/effort 路由；Jev 只判断不执行、不看图、不授权，确定性代码守边界
- **ID**：system-one-model-c05
- **关于**：[[system-one-model]]
- **来源**：[[Computer-Use与Browser-Use系列08：Jev与Codex实践]]、[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]
- **首次出现**：2026-09-27
- **最近更新**：2026-09-28
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：理论与方法
- **证据**：
  - 推断｜2026-09-27｜支持｜[[Computer-Use与Browser-Use系列08：Jev与Codex实践]]
  - 推断｜2026-09-27｜支持｜[[Codex-Desktop系列07：用Jev做模型与推理强度路由]]

> 两个实践共同点：Jev 给 typed 判断与置信度，确定性代码守边界（阈值、兼容性、兜底、锁、验收），执行由 LLM 或执行器完成——两文互相注明"分工同构"。Computer Use 侧：API `POST /v1/systemone`（`jev-1.13.0`）不接受截图、不能替换 Codex 背后的通用模型；装了官方 `typesafe-ai` skill 不等于每步 UI 决策都经过 Jev（skill 只是调用指导），真正接管循环的是开源执行器（`browser-use/jev-ultrafast` 读 DOM 一次请求同时选动作与目标；`awlevin/typesafe-computer-use` OCR + 辅助功能树多个 Choice）；"事后询问"接法（Codex 已决定再问 Jev 一次）纯增加请求只会更慢，"接管循环"（观察→元素编号表交 Jev 选→执行→重观察，需填文字才调 writer）才是提速来源。Codex 路由侧：Jev 一次 typed 判断回答四个独立问题（execution 28 组合 Choice / 任务需求 Choice / 高风险 Noul / 能力缺口 Noul），不回答、不调工具、不授权，不看图片、工具输出与代码库；近期文字发往 TypeSafe 需评估数据边界（对照轻量 LLM 路由器与执行模型同 Azure 租户数据不出户）。两处细节见 [[decision-policy-executor-split]] 与 [[computer-use]] / [[model-routing]] 页 Claims。

## 修改记录

- 2026-12-23 12:58｜迁移（第 8 批）｜时效类别 （无）→理论与方法；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 85bdf395
