---
title: "verl 0.8.0 删除 `verl.workers.fsdp_workers`，agentlightning 0.3.1 须锁 verl ≤0.7.0——`uv sync --frozen` 保证\"按锁装\"不保证\"能跑通\""
id: verl-c06
tags:
  - wiki
  - claim
---

### Claim: verl 0.8.0 删除 `verl.workers.fsdp_workers`，agentlightning 0.3.1 须锁 verl ≤0.7.0——`uv sync --frozen` 保证"按锁装"不保证"能跑通"
- **ID**：verl-c06
- **关于**：[[verl]]
- **来源**：[[Agent-Lightning系列08：RL实战]]
- **首次出现**：2026-07-03
- **最近更新**：2026-11-07
- **最近核实**：2026-11-07
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-07-03｜支持｜[[Agent-Lightning系列08：RL实战]]｜步骤：升级到 verl 0.8.0 后导入 verl.workers.fsdp_workers 报错
  - 官方文档｜2026-11-07｜支持｜[verl.readthedocs.io/en/latest/workers/engine_worke](https://verl.readthedocs.io/en/latest/workers/engine_workers.html)｜verl 官方文档站
  - 官方文档｜2026-11-07｜支持｜[github.com/verl-project/verl/releases/tag/v0.8.0](https://github.com/verl-project/verl/releases/tag/v0.8.0)｜官方仓库
  - 第三方文章｜2026-11-07｜支持｜[github.com…](https://github.com…)
- **复核**：2026-11-07 确认——依据：依据：verl 官方文档 Engine Workers 'verl.workers.fsdp_workers ... have been removed' https://verl.readthedocs.io/en/latest/workers/engine_workers.html ；v0.8.0 release 弃用旧 worker https://github.com/verl-project/verl/releases/tag/v0.8.0 ；AL v1.0 已重构 https://github.com…

> 实跑 calc_x 训练时 agentlightning 0.3.1 报 `ModuleNotFoundError: No module named 'verl.workers.fsdp_workers'`：verl 0.8.0 已把该文件删除/重构，而 agentlightning 0.3.1 仍按老路径 import。逐版核验——verl 0.5.0/0.6.0/0.7.0 都有此文件，0.8.0 起 404。修复是把 verl 钉到 0.7.0，同时保住稳定栈（torch 2.8.0 / vllm 0.11.0 / flash-attn 2.8.3.post1）。关键教训：`uv sync --frozen` 只保证"每个包按 lockfile 精确安装"，**不保证这套组合在运行时相互兼容**——CI 装得上（无 GPU、从不真正跑 VERL 训练循环）不等于训练能跑通，跨库 import 契约的破裂只有真实 GPU 跑一遍才暴露。这是"install 成功 ≠ runnable"在 RL infra 上的具体案例，也说明 agent-lightning 对 VERL 的架构锁定（见上文）是有版本窗口的紧耦合。

## 修改记录

- 2026-12-23 12:01｜迁移（第 6 批）｜证据类型 产品与服务→（删）；时效类别 （无）→实测经验；新增证据 本人实测/支持、官方文档/支持、官方文档/支持、第三方文章/支持｜等级 （无）→已验证｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d26b3f38
