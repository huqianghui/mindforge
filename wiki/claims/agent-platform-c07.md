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
- **首次出现**：2026-09-15
- **最近更新**：2026-11-16
- **最近核实**：无
- **等级**：待验证
- **置信度**：0.5
- **状态**：stale
- **时效类别**：产品与服务
- **证据**：
  - 推断｜2026-11-16｜支持｜[[OCI镜像工具生态]]｜失效：日期误按入库日补，来源文章创建于 2026-09-15
  - 推断｜2026-09-15｜支持｜[[OCI镜像工具生态]]
  - 推断｜2026-11-16｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]｜失效：日期误按入库日补，来源文章创建于 2026-09-15
  - 推断｜2026-09-15｜支持｜[[AKS-Agent-Runtime系列07：Agent的类型、注册与发现]]

> 五个工具四类问题：Skopeo 搬运（registry 之间复制同步）、crane / regctl 操作与调试（tag、digest、manifest）、ORAS 把任意内容存成 OCI artifact、Cosign 签名与验证。认知上的转变是从"容器运行时视角"（镜像 → registry → Kubernetes，关心怎么跑）到"供应链视角"（镜像、模型、SBOM、签名都是 artifact，关心怎么管）。agent platform 里的落点：系列 07 把 skills 与 AGENTS.md 用 oras 打包推 ACR、controller 解析 digest 写进 revision、沙箱按 digest 拉（按 tag 拉会让同一 revision 的两个会话拿到不同内容）；再往前一步就是对这些 artifact 签名，在准入时验签，让"发布了哪个版本的 agent"有可验证的来源。验签一步本库尚未实践。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 实测经验→（删）；时效类别 （无）→产品与服务；新增证据 推断/支持、推断/支持｜等级 （无）→待验证；置信度 0.65→0.5；状态 active→stale｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 3978ae89
- 2026-12-23 11:55｜Claude Code（复核）｜首次出现 2026-11→2026-09-15｜不变｜「首次出现」按来源文章 created 日期改为 2026-09-15（之前误按 wiki 入库日补）｜校验 58a9e8a6
- 2026-12-23 11:55｜Claude Code（复核）｜新增证据 推断/支持、推断/支持；证据说明改动 推断 2026-11-16（标失效）；证据说明改动 推断 2026-11-16（标失效）｜不变｜证据项日期按来源文章 created 改为 2026-09-15（之前误按 wiki 入库日补）｜校验 3cae9704
