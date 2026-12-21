---
title: "一次 exec 的时间几乎全花在网络往返上——从亚洲调 centralus 约 2 秒、eastasia 约 1.2 秒，每次仍有约 1 秒固定开销"
id: aca-sandboxes-c06
tags:
  - wiki
  - claim
---

### Claim: 一次 exec 的时间几乎全花在网络往返上——从亚洲调 centralus 约 2 秒、eastasia 约 1.2 秒，每次仍有约 1 秒固定开销
- **ID**：aca-sandboxes-c06
- **关于**：[[aca-sandboxes]]
- **来源**：[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.7
- **状态**：active

> 一次 exec = 本地取 token（约 0.5 秒）+ GET 沙箱信息 + POST 执行，两次请求各建一次连接，到 centralus 新建 TLS 约 0.55 秒。对人不算什么，对本地 agent 就是每调一次工具多等 1~2 秒；这也是把 agent 整个装进沙箱快得多的原因（见 [[agent-in-sandbox-remote-control]]）。
