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
- **置信度**：0.8
- **状态**：active

> 新沙箱访问 github 和 example.com 都是 200；改成默认拒绝、只放行 pypi 两个域名后，pypi 200、github 403（Full 模式下代理解开 TLS 以 HTTP 拒绝）、直连 IP 断开，`aca sandbox egress decisions` 能查到每次命中的规则。Transform 可从组 secret 或托管身份取值改写请求头，hookRef 的失败默认 Deny。
