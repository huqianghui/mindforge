---
title: "OBO 换出的令牌不比用户令牌活得久；用户令牌过期后旧令牌不能再做 OBO，只能靠 OBO 时拿到的 refresh token 续——refresh token 成了控制面里最敏感的数据"
id: entra-agent-id-c11
tags:
  - wiki
  - claim
---

### Claim: OBO 换出的令牌不比用户令牌活得久；用户令牌过期后旧令牌不能再做 OBO，只能靠 OBO 时拿到的 refresh token 续——refresh token 成了控制面里最敏感的数据
- **ID**：entra-agent-id-c11
- **关于**：[[entra-agent-id]]
- **来源**：[[AKS-Agent-Runtime系列09：Agent以谁的身份行事]]
- **首次出现**：2026-11-13
- **最近更新**：2026-11-29
- **置信度**：0.8
- **状态**：active

> 用户令牌有效期 68 分钟，OBO 换出的令牌过期时间比它早 2 秒。Durable 会话可保留好几天。用户令牌过期 2 分钟后：拿旧用户令牌重新 OBO 失败（`AADSTS500133`，断言不在有效期内）；用 MSAL 缓存里的 refresh token 续期成功，新委托令牌用户仍是本人、代办仍是控制面。所以要让 agent 在用户离开后继续以用户身份做事，控制面必须保存 refresh token（用户令牌本身留着没用）：加密存放、按会话隔离、会话删除时一起删；其有效期与吊销策略由租户决定，最终能续多久未测。另一种默认更安全：令牌过期后暂停需要用户身份的操作，等用户回来重新授权。实测。
