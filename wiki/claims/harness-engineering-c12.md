---
title: "多模型 harness 必须自建三层评测体系——离线 benchmark → PR 门禁 → 生产 A/B"
id: harness-engineering-c12
tags:
  - wiki
  - claim
---

### Claim: 多模型 harness 必须自建三层评测体系——离线 benchmark → PR 门禁 → 生产 A/B
- **ID**：harness-engineering-c12
- **关于**：[[harness-engineering]]、[[agent-harness]]
- **来源**：[[Agent=Model+Harness]]
- **首次出现**：2026-07-14
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-07-14｜支持｜[[Agent=Model+Harness]]
  - 官方文档｜2026-11-07｜支持｜[code.visualstudio.com/blogs/2026/05/15/agent-harne](https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode：VSC-Bench)｜厂商官方博客
- **复核**：2026-11-07 确认——依据：VS Code 官方博客 https://code.visualstudio.com/blogs/2026/05/15/agent-harnesses-github-copilot-vscode：VSC-Bench 为离线评测套件，度量 solution correctness / agent effort / token efficiency / latency；但"数据集私有""PR 门禁""生产 A/B"未在摘录中核到

> VS Code 为支撑 per-model 适配矩阵被迫建成三层评测体系：① **VSC-Bench**（离线，选候选）——容器化可复现 workspace 里真正启动 VS Code 实例跑完整 agent session，度量 resolution rate + agent effort + token 效率 + latency 四件套；数据集刻意私有（公开就重蹈 SWE-bench 污染覆辙，私有性正是质量信号的前提）；② **PR 评测门禁**（merge 时，防回归）；③ **生产 A/B**（在线，定胜负）——GPT-5.5 prompt 实验用"10 分钟存活率 / commit 存活率"这类只有真实用户行为能提供的指标，`PRPT_LRG` 以 p95 首次编辑延迟 -9.30%、工具调用 -8.54% 换质量微降 0.44%（p=0.0493），显式量化 trade-off 后拍板。附带发现：xhigh reasoning effort 比 high 更费 token 但解题率反而略低——存在"有效努力甜点"。

## 修改记录

- 2026-12-23 11:45｜迁移（第 4 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、官方文档/支持｜等级 （无）→可用；置信度 0.9→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 35428f38
