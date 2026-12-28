---
title: "agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存储，skills 包、模型权重、SBOM、签名都可以作为 OCI artifact 进 ACR，按 digest 拉取、在集群侧验签（微软文档的路径是 Notation 签名加 Ratify 与 Azure Policy 验签）"
id: agent-platform-c07
tags:
  - wiki
  - claim
---

### Claim: agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存储，skills 包、模型权重、SBOM、签名都可以作为 OCI artifact 进 ACR，按 digest 拉取、在集群侧验签（微软文档的路径是 Notation 签名加 Ratify 与 Azure Policy 验签）
- **ID**：agent-platform-c07
- **关于**：[[agent-platform]]
- **来源**：[[OCI镜像工具生态]]、[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
- **首次出现**：2026-09-15
- **最近更新**：2026-12-28
- **最近核实**：2026-12-28
- **等级**：可用
- **置信度**：0.75
- **状态**：active
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[OCI镜像工具生态]]｜失效：日期误按入库日补，来源文章创建于 2026-09-15
  - 推断｜2026-09-15｜支持｜[[OCI镜像工具生态]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]｜失效：日期误按入库日补，来源文章创建于 2026-09-15
  - 推断｜2026-09-15｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]
  - 官方文档｜2026-12-28｜支持｜[Manage OCI Artifacts and Supply Chain Artifacts with ORAS](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-manage-artifact)｜ACR 支持用 ORAS 推送、拉取 OCI artifact，并把签名等供应链 artifact 挂到镜像上
  - 官方文档｜2026-12-28｜限定｜[Verify Container Image Signatures with Ratify and Azure Policy](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-tutorial-verify-with-ratify-aks)｜微软文档的 AKS 集群侧验签路径是 Notary Project（Notation）加 Ratify 与 Azure Policy，另有 AKS image integrity policy（预览）；不是 Cosign
- **复核**：2026-12-28 修订——依据：[Manage OCI Artifacts and Supply Chain Artifacts with ORAS](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-manage-artifact)、[Verify Container Image Signatures with Ratify and Azure Policy](https://learn.microsoft.com/en-us/azure/container-registry/container-registry-tutorial-verify-with-ratify-aks)

> **原论断**：agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存储，skills 包、模型权重、SBOM、签名都可以作为 OCI artifact 进 ACR，按 digest 拉取、在集群侧验签（微软文档的路径是 Notation 签名、Ratify 加 Azure Policy 验签；Cosign 可签 OCI artifact，集群侧验签需另配 Ratify 等组件）
>
> **修订说明（2026-12-28 修订）**：原标题写"用 Cosign 在集群侧验签"。ACR 与 AKS 的官方文档给出的路径是 Notation 签名、Ratify 加 Azure Policy 在集群侧验签（AKS 另有 image integrity policy 预览）；Cosign 能签 OCI artifact，但集群侧验签要另配 Ratify 等组件。标题改成通用的"在集群侧验签"并写明官方路径。
>
> 以下为原记录：
>
> 五个工具四类问题：Skopeo 搬运（registry 之间复制同步）、crane / regctl 操作与调试（tag、digest、manifest）、ORAS 把任意内容存成 OCI artifact、Cosign 签名与验证。认知上的转变是从"容器运行时视角"（镜像 → registry → Kubernetes，关心怎么跑）到"供应链视角"（镜像、模型、SBOM、签名都是 artifact，关心怎么管）。agent platform 里的落点：系列 07 把 skills 与 AGENTS.md 用 oras 打包推 ACR、controller 解析 digest 写进 revision、沙箱按 digest 拉（按 tag 拉会让同一 revision 的两个会话拿到不同内容）；再往前一步就是对这些 artifact 签名，在准入时验签（AKS 上可用 Ratify 加 Azure Policy 或 image integrity policy 预览），让"发布了哪个版本的 agent"有可验证的来源。验签一步本库尚未实践。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3978ae89
- 2026-12-23 11:55｜Claude Code（复核）｜首次出现 2026-11→2026-09-15｜不变｜「首次出现」按来源文章 created 日期改为 2026-09-15（之前误按 wiki 入库日补）｜校验 58a9e8a6
- 2026-12-23 11:55｜Claude Code（复核）｜新增证据 推断/支持、推断/支持；证据说明改动 推断 2026-11-16（标失效）；证据说明改动 推断 2026-11-16（标失效）｜不变｜证据项日期按来源文章 created 改为 2026-09-15（之前误按 wiki 入库日补）｜校验 3cae9704
- 2026-12-28 16:27｜/revalidate｜论断 agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存…→agent 资产的分发走 OCI 供应链——Registry 本质是内容寻址存…；最近更新 2026-11-16→2026-12-28；复核 （无）→2026-12-28 修订——依据：[Manage OCI Artifacts…；新增证据 官方文档/支持、官方文档/限定；引文改写｜等级 待验证→可用；置信度 0.5→0.75；状态 stale→active｜修订：ACR 官方文档支持用 ORAS 推送、拉取任意 OCI artifact 与供应链 artifact，核到；但"用 Cosign 在集群侧验签"不是微软文档给出的路径——ACR 与 AKS 官方推荐的是 Notary Project（Notation）签名加 Ratify 与 Azure Policy 在 AKS 验签，AKS 另有 image integrity policy（预览）；Cosign 本身可签 OCI artifact，但集群侧验签要经 Ratify 等组件，本轮没核到官方的 Cosign 路径。验签一步本库尚未实践，与 Claim 自述一致。｜校验 ed03f524
