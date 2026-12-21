---
title: "Private Access 在 macOS 上以 `/etc/resolver` 文件实现 DNS 接管——通道断开而规则未撤时，命中后缀的域名全部解析超时，只刷 DNS 缓存清不掉"
id: global-secure-access-c03
tags:
  - wiki
  - claim
---

### Claim: Private Access 在 macOS 上以 `/etc/resolver` 文件实现 DNS 接管——通道断开而规则未撤时，命中后缀的域名全部解析超时，只刷 DNS 缓存清不掉
- **ID**：global-secure-access-c03
- **关于**：[[global-secure-access]]
- **来源**：[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
- **首次出现**：2026-10-21
- **最近更新**：2026-10-24
- **置信度**：0.7
- **状态**：active

> 客户端为每个 Private DNS 后缀写一个两行文件（`domain <后缀>` + `nameserver 6.6.255.254`），本例 82 个；`6.6.255.254` 是扩展内的虚拟 DNS，通道正常时由扩展截获查询经 connector 解析。现象签名：`dig` 直问公司 DNS 秒回，`curl` 卡在 `Resolving timed out`，`dscacheutil` 挂满 60 秒；不在后缀里的域名正常；`curl --resolve` 指公网 IP 返回 200——服务是好的，坏在系统解析器的 scoped resolver。恢复实测：通道已断时点 Disable 规则仍在、继续超时；重启客户端等通道 Connected 恢复；通道 Connected 时点 Disable 规则全部清除。为什么异常时不撤规则未复现（推断为客户端未走完清理流程）。手动清理只删指向 `6.6.255.254` 的文件且只在通道断开时做。
