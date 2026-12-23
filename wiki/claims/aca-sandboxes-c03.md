---
title: "出站在沙箱外的代理上管，但默认不限制——Deny + Full 后实测被拒请求回 403、直连 IP 断开；规则首条命中，可在代理上注入凭据或挂 webhook 动态决策"
id: aca-sandboxes-c03
tags:
  - wiki
  - claim
---

### Claim: 出站在沙箱外的代理上管，但默认不限制——Deny + Full 后实测被拒请求回 403、直连 IP 断开；规则首条命中，可在代理上注入凭据或挂 webhook 动态决策
- **ID**：aca-sandboxes-c03
- **关于**：[[aca-sandboxes]]
- **来源**：[[Agent基础设施系列10：ACA-Sandboxes]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **最近核实**：2026-11-27
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 本人实测｜2026-11-27｜支持｜[[Agent基础设施系列10：ACA-Sandboxes]]｜步骤：Deny + Full 出站策略下被拒请求返回 403，直连 IP 也被拦
  - 推断｜2026-11-27｜支持｜[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
  - 官方文档｜2026-11-27｜支持｜[Egress policies and network controls for ACA Sandboxes](https://learn.microsoft.com/en-us/azure/container-apps/sandboxes-egress-policies)

> 新沙箱访问 github 和 example.com 都是 200；改成默认拒绝、只放行 pypi 两个域名后，pypi 200、github 403（Full 模式下代理解开 TLS 以 HTTP 拒绝）、直连 IP 断开，`aca sandbox egress decisions` 能查到每次命中的规则。Transform 可从组 secret 或托管身份取值改写请求头，hookRef 的失败默认 Deny。

## 修改记录

- 2026-12-23 11:31｜迁移（第 2 批）｜时效类别 （无）→实测经验；新增证据 本人实测/支持、推断/支持、官方文档/支持｜等级 （无）→已验证；置信度 0.8→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 c5fb24eb
