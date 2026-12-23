---
title: "先问两个问题再决定要不要沙箱平台——执行不执行模型生成的代码、Runtime 要不要自主可控"
id: agent-runtime-c03
tags:
  - wiki
  - claim
---

### Claim: 先问两个问题再决定要不要沙箱平台——执行不执行模型生成的代码、Runtime 要不要自主可控
- **ID**：agent-runtime-c03
- **关于**：[[agent-runtime]]
- **来源**：[[Agent基础设施系列01：三层划分与自建路线]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-16
- **最近核实**：2026-11-16
- **等级**：待验证
- **置信度**：0.5
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 第三方文章｜2026-11-16｜支持｜[Open infrastructure for autonomous agents comes to CNCF](https://cloud.google.com/blog/products/containers-kubernetes/open-infrastructure-for-autonomous-agents-comes-to-cncf)
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列01：三层划分与自建路线]]
- **复核**：2026-11-16 修订——依据：[Open infrastructure for autonomous agents comes to CNCF](https://cloud.google.com/blog/products/containers-kubernetes/open-infrastructure-for-autonomous-agents-comes-to-cncf)，项目成熟度一句更新

> 第一问：会不会执行模型生成的代码，或需要跨轮次保留文件和进程的工作区？否 → 它就是普通服务，部署到 ACA / AKS，鉴权与审批放服务端，工具走网关，不需要沙箱平台（很多"agent 平台"需求其实落在这里）。第二问：是否要求 Runtime 自主可控且团队能运维 AKS？否 → 托管路线（Hosted Agent；只跑一段代码用 ACA Dynamic Sessions；长期工作区用 ACA Sandboxes）；是 → 按需逐项叠加 Kata + 沙箱编排、kagent、Dapr、Substrate，"用不到的不装"。项目成熟度差异大：AKS Pod Sandboxing 内置、agent-sandbox v1beta1、Dapr 毕业项目、kagent CNCF Sandbox、Agent Substrate 写作时是 pre-1.0、只做 PoC，2026-11-05 已发布 1.0 并在 GKE 上 GA（仅 CPU 节点、挂起断开连接，见 [[actor-snapshot-scheduling]]）。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 第三方文章/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 b9037141
