---
title: "池化环境的归还策略决定会不会串号——多租户只能 Delete；池化 pod 不能按请求定制"
id: agent-sandbox-c06
tags:
  - wiki
  - claim
---

### Claim: 池化环境的归还策略决定会不会串号——多租户只能 Delete；池化 pod 不能按请求定制
- **ID**：agent-sandbox-c06
- **关于**：[[agent-sandbox]]
- **来源**：[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-04
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列02：Kubernetes上的Agent沙箱]]

> OpenSandbox `recycleStrategy`：`Delete`（默认，每次从干净状态开始）、`Restart`（原地重启清进程状态）、`Noop`（原样放回，最快但上一个用户的文件和进程漏给下一个）。pod 在请求前已建好，entrypoint / env 在分配后以任务下发，volumes 与 networkPolicy 只能写进 Pool 模板——不同租户要不同出站策略就拆成不同 Pool。池子耗尽返回可重试的 429，调用方按可重试处理。批量场景（agent 评估、RL rollout）下"一次申请 N 个"的 API（BatchSandbox）比逐个 Claim 有优势（项目方自测数据，测法未必对等）。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.7→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 108ee9e8
