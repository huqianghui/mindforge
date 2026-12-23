---
title: "actor 与执行单元分离——空闲时快照释放 worker、请求来了恢复到任意空闲 worker；要准备的 worker 数取决于同时在忙的 actor 数"
id: actor-snapshot-scheduling-c01
tags:
  - wiki
  - claim
---

### Claim: actor 与执行单元分离——空闲时快照释放 worker、请求来了恢复到任意空闲 worker；要准备的 worker 数取决于同时在忙的 actor 数
- **ID**：actor-snapshot-scheduling-c01
- **关于**：[[actor-snapshot-scheduling]]、[[agent-sandbox]]
- **关于关系**：[[actor-snapshot-scheduling]] `part-of` [[agent-sandbox]]
- **来源**：[[Agent基础设施系列03：kagent与Agent-Substrate]]、[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **首次出现**：2026-11-02
- **最近更新**：2026-11-29
- **最近核实**：2026-11-16
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 官方文档｜2026-11-16｜支持｜[About Agent Substrate on GKE](https://docs.cloud.google.com/kubernetes-engine/ai-ml/about-agent-substrate)
  - 第三方文章｜2026-11-16｜支持｜[Open infrastructure for autonomous agents comes to CNCF](https://cloud.google.com/blog/products/containers-kubernetes/open-infrastructure-for-autonomous-agents-comes-to-cncf)
  - 推断｜2026-11-02｜支持｜[[Agent基础设施系列03：kagent与Agent-Substrate]]
  - 推断｜2026-11-02｜支持｜[[AKS-Agent-Runtime系列05：会话生命周期与回收]]
- **复核**：2026-11-16 修订——依据：[About Agent Substrate on GKE](https://docs.cloud.google.com/kubernetes-engine/ai-ml/about-agent-substrate)、[Open infrastructure for autonomous agents comes to CNCF](https://cloud.google.com/blog/products/containers-kubernetes/open-infrastructure-for-autonomous-agents-comes-to-cncf)

> Agent Substrate 把 actor（多、大多挂起）与 worker（预启动的沙箱 pod，少）拆开：低频基础设施配置（WorkerPool）留在 Kubernetes，高频实例状态放自己的 PostgreSQL，挂起恢复不经 API server；一个 worker 一次仍只承载一个 actor。坑：挂起需上层显式调用；身份不能从环境变量读（golden snapshot 里冻结，所有 actor 读到同一值）；需 `wakeupProbe`。2026-11-05 发布 1.0、GKE 上 GA，但 GKE 文档列了三条限制：要 GKE Standard 1.37 以上的 x86 节点（不支持 Autopilot）、不支持 GPU / TPU 直通、挂起时不保留打开的网络连接（数据库会话、MCP 连接都要恢复后重连）；GitHub README 仍写 pre-1.0。OpenSandbox Durable 会话是第二个实现：会话 ID 稳定，空闲超阈值 commit 后删 Pod，来消息用快照镜像新建 Pod。整套收益建立在 agent 实际"忙"的时间占比上，动手前先从 trace 量这个数。原为 [[agent-sandbox]] 末条 Claim（0.55），第二个实现出现后升至 0.7。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 产品与服务→（删）；时效类别 （无）→产品与服务；新增证据 官方文档/支持、第三方文章/支持、推断/支持、推断/支持｜等级 （无）→可用；置信度 0.7→0.75｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3c580fb9
