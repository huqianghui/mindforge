---
title: "开着 GSA 时 SSH 到 Azure VM 连上即被 reset；给云上构建机下发命令改走管理面的 run-command，构建机不开任何入站端口"
id: global-secure-access-c06
tags:
  - wiki
  - claim
---

### Claim: 开着 GSA 时 SSH 到 Azure VM 连上即被 reset；给云上构建机下发命令改走管理面的 run-command，构建机不开任何入站端口
- **ID**：global-secure-access-c06
- **关于**：[[global-secure-access]]
- **来源**：[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]
- **首次出现**：2026-11-21
- **最近更新**：2026-11-23
- **最近核实**：2026-11-21
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 官方文档｜2026-11-21｜支持｜[Run scripts in an Azure Linux VM by using action Run Commands](https://learn.microsoft.com/en-us/azure/virtual-machines/linux/run-command)
  - 本人实测｜2026-11-21｜支持｜[[AKS-Agent-Runtime系列14：让PoC能交给别人部署]]｜步骤：开着 GSA 时 SSH 到 Azure VM，连上即被 reset；改用 Run Command 执行

> 本机开着 GSA 时 SSH 一连上就被 reset；关掉 GSA 后公司网络出口又拦了 22 端口，把 sshd 改到 443 也连不上。所以这一次观察里 GSA 与公司出口策略两个因素叠在一起，没有单独验证是 GSA 的哪一个 profile 或哪条规则造成的 reset，置信度只给 0.5。绕开的办法不依赖本机网络路径：命令全部用 `az vm run-command` 下发，走 Azure 管理面 API、用本机 `az login` 的 Entra 身份认证，构建机 NSG 不开任何入站规则；源码包用 `az acr build` 封进 ACR 里只含这个文件的镜像，构建机 `docker pull` 后取出。run-command 单次调用有超时，长构建要放后台跑、结束时写退出码文件，本机轮询。外部来源：[Run scripts in an Azure Linux VM by using action Run Commands](https://learn.microsoft.com/en-us/azure/virtual-machines/linux/run-command)。

## 修改记录

- 2026-12-23 13:04｜迁移（第 8 批）｜证据类型 实测经验→（删）；时效类别 （无）→实测经验；新增证据 官方文档/支持、本人实测/支持｜等级 （无）→已验证；置信度 0.5→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 50a06661
