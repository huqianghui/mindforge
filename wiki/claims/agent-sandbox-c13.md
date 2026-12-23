---
title: "沙箱底线要逐条验证并配对照组——不加出站策略的 Pod 能从 IMDS 取到节点 kubelet 身份的 Azure token；AKS 不会自动给 Kata 池打污点"
id: agent-sandbox-c13
tags:
  - wiki
  - claim
---

### Claim: 沙箱底线要逐条验证并配对照组——不加出站策略的 Pod 能从 IMDS 取到节点 kubelet 身份的 Azure token；AKS 不会自动给 Kata 池打污点
- **ID**：agent-sandbox-c13
- **关于**：[[agent-sandbox]]、[[kata-containers]]
- **来源**：[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]
- **首次出现**：2026-11-09
- **最近更新**：2026-11-14
- **最近核实**：2026-11-09
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-09｜支持｜[[AKS-Agent-Runtime系列01：Sandbox之外的三个平面]]｜步骤：不加出站策略的 Pod 作对照组，从 IMDS 取到节点 kubeconfig；加策略后取不到

> 四条底线：独立 guest kernel、无 SA token（`automountServiceAccountToken: false`）、IMDS 与 API Server 不可达、出站默认拒绝只放 DNS。对照组（runc、无策略、默认挂 token）结果正好相反：SA token 三个文件都在、API Server 返回 401、IMDS 可达——请求 token 接口直接拿到有效期 24 小时的 ARM Bearer token，`client_id` 是集群 kubelet 托管身份；新集群它还没角色，生产集群通常至少有 ACR 拉取权限，harness 被注入就是一条直通 Azure 控制面的路，Workload Identity 替代不了出站默认拒绝。AKS 会建 `kata-vm-isolation` RuntimeClass 并带 nodeSelector，Kata Pod 一定落 Kata 池；反过来不成立——新建 Kata 池节点 taints 为空，普通 runc Pod 也会被调度上去，建池时须显式 `--node-taints`。镜像已缓存时 Kata Pod 到 Ready 约 3.3 秒、runc 约 3.1 秒（小探针镜像）。实测。

## 修改记录

- 2026-12-23 11:35｜迁移（第 3 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 e8321e59
