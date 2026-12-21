---
title: "agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存储，skills 包、模型权重、SBOM、签名都可以作为 OCI artifact 进 ACR，按 digest 拉取、用 Cosign 在集群侧验签"
id: agent-platform-c07
tags:
  - wiki
  - claim
---

### Claim: agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存储，skills 包、模型权重、SBOM、签名都可以作为 OCI artifact 进 ACR，按 digest 拉取、用 Cosign 在集群侧验签
- **ID**：agent-platform-c07
- **关于**：[[agent-platform]]
- **来源**：[[OCI镜像工具生态]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-11
- **最近更新**：2026-11-16
- **置信度**：0.65
- **状态**：active
- **证据类型**：实测经验

> 五个工具四类问题：Skopeo 搬运（registry 之间复制同步）、crane / regctl 操作与调试（tag、digest、manifest）、ORAS 把任意内容存成 OCI artifact、Cosign 签名与验证。认知上的转变是从"容器运行时视角"（镜像 → registry → Kubernetes，关心怎么跑）到"供应链视角"（镜像、模型、SBOM、签名都是 artifact，关心怎么管）。agent platform 里的落点：系列 07 把 skills 与 AGENTS.md 用 oras 打包推 ACR、controller 解析 digest 写进 revision、沙箱按 digest 拉（按 tag 拉会让同一 revision 的两个会话拿到不同内容）；再往前一步就是对这些 artifact 签名，在准入时验签，让"发布了哪个版本的 agent"有可验证的来源。验签一步本库尚未实践。
