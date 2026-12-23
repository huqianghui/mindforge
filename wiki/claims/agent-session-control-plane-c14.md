---
title: "要让每个副作用追溯到哪一轮，会话层得每轮生成一个 ID，带进模型请求元数据和出站请求头，两个网关都记下来——常驻实现的五类日志没有共同的会话或轮次 ID"
id: agent-session-control-plane-c14
tags:
  - wiki
  - claim
---

### Claim: 要让每个副作用追溯到哪一轮，会话层得每轮生成一个 ID，带进模型请求元数据和出站请求头，两个网关都记下来——常驻实现的五类日志没有共同的会话或轮次 ID
- **ID**：agent-session-control-plane-c14
- **关于**：[[agent-session-control-plane]]
- **来源**：[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]、[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]
- **首次出现**：2026-11-17
- **最近更新**：2026-11-29
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列13：Runtime管控台与LiteLLM的分工]]
  - 推断｜2026-11-17｜支持｜[[AKS-Agent-Runtime系列11：Kubernetes原生机制管不到什么]]

> 五类日志：① 管理操作只能靠 AKS 审计日志（kube-audit），主体是 Portal 的服务账号，Portal 自己不记操作；② Agent 输出（stdout，可能含对话原文）由可选观测 chart 采进 ADX，是 agent 自己写的，只能当线索；③ 模型调用最完整，LiteLLM 记 key、team、用户、模型、token、花费、耗时、trace ID，按当前配置 prompt 与 response 也落 PostgreSQL；④ 出站连接靠 Istio sidecar 访问日志，登记域名可见 SNI、其余只有 IP，看不到路径与方法、分不出读写；⑤ 平台组件日志与 K8s 事件。集群上实际只有 ③ 有数据：观测 chart 没装；平台组件与 Agent 都在 Kata 节点镜像上，Container Insights 采集 Pod 因内核没有 iptables nat 表一直重启；Agent Pod 没 sidecar；审计日志没开——装的时候都不报错。就算都通了，三者分别按命名空间、key、命名空间加时间关联，常驻形态下一个 Agent 就是一个人的长期实例，"时间相近"缩小不到某次任务。会话调度天然有会话 ID 与 turn ID，把它们一路带到两个网关就是这一条的实现位置。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 ff3d1747
