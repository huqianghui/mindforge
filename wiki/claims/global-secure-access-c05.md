---
title: "经 Private 通道访问公网 Azure OpenAI 每个新连接多约 1.1~1.3 秒、大头在 TLS——`--resolve` 指 IP 也绕不开，因为 Private Access 还按 IP 段截获"
id: global-secure-access-c05
tags:
  - wiki
  - claim
---

### Claim: 经 Private 通道访问公网 Azure OpenAI 每个新连接多约 1.1~1.3 秒、大头在 TLS——`--resolve` 指 IP 也绕不开，因为 Private Access 还按 IP 段截获
- **ID**：global-secure-access-c05
- **关于**：[[global-secure-access]]
- **来源**：[[Global-Secure-Access：微软SSE的设计与实时媒体问题]]
- **首次出现**：2026-10-21
- **最近更新**：2026-10-24
- **置信度**：0.65
- **状态**：active

> 同一日本东部资源每种方式 10 次、每次新建连接：chat 总计中位数经 GSA 按域名 2950 ms、按 IP 2692 ms、直连 1623 ms；服务端耗时三者都在 1.0~1.1 秒，**模型没有变慢，差距全在网络**。TLS 从约 110 ms 涨到 860~1020 ms，TCP 只多约 40 ms（TCP 握手在近端边缘完成，TLS 与数据沿边缘→connector→Azure 区域长路径走完，折算经通道一个完整往返约 400 ms vs 直连约 44 ms，绕路为推断）；按域名进入时 DNS 有约 1.3 秒的固定抖动（10 次中 3 次，疑似超时重试，推断）。客户端日志显示发往公网 IP 的连接同样进 Private 通道，跳过 DNS 只绕开 DNS 这一层，真正直连基线只能在通道正常时 Disable 再测。SDK 复用连接时建连开销只付一次，但每请求仍多约 300~400 ms 往返，对看首字节的流式输出与实时语音影响明显。样本少，适合判断量级。
