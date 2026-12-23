---
title: "控制面和沙箱后端之间只约定一个 provider 接口——必选分配与执行一轮，可选 checkpoint / 暂停 / 恢复 / 重建 / 中止 / 改出站权限，每个操作带持久操作 ID 可重放；后端可换，harness 适配留在控制面"
id: agent-session-control-plane-c10
tags:
  - wiki
  - claim
---

### Claim: 控制面和沙箱后端之间只约定一个 provider 接口——必选分配与执行一轮，可选 checkpoint / 暂停 / 恢复 / 重建 / 中止 / 改出站权限，每个操作带持久操作 ID 可重放；后端可换，harness 适配留在控制面
- **ID**：agent-session-control-plane-c10
- **关于**：[[agent-session-control-plane]]、[[agent-harness]]
- **来源**：[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]
- **首次出现**：2026-11-15
- **最近更新**：2026-11-15
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-15｜支持｜[[AKS-Agent-Runtime系列03：控制面怎么驱动编码Harness]]

> 必选：解析运行时、分配沙箱（镜像或预热池）、检查沙箱、在沙箱里执行一轮。参考实现启动时二选一、配置互斥：直接调 OpenSandbox（lifecycle server + execd），或以一个租户身份经一层安全沙箱 API（多租户归属、逐沙箱出入站策略下发到 Pod 内 Envoy / 策略 DNS / 出站网关、包过滤规则强制流量走边车且策略生效前一律拒绝、工作负载身份），后者内部仍是 OpenSandbox。两种接法各有一整套五种 CLI 的适配器，后端不认识 harness。来自对两套实现的阅读。

## 修改记录

- 2026-12-23 12:14｜迁移（第 7 批）｜时效类别 （无）→产品与服务；新增证据 推断/支持｜等级 （无）→待验证；置信度 0.75→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 1ec913cf
