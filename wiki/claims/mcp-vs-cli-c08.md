---
title: "MCP 不贡献效率只贡献连接——效率来自它背后的应用 API；运行方式与分发方式是两个层面"
id: mcp-vs-cli-c08
tags:
  - wiki
  - claim
---

### Claim: MCP 不贡献效率只贡献连接——效率来自它背后的应用 API；运行方式与分发方式是两个层面
- **ID**：mcp-vs-cli-c08
- **关于**：[[mcp-vs-cli]]、[[model-context-protocol]]
- **关于关系**：[[mcp-vs-cli]] `part-of` [[model-context-protocol]]
- **来源**：[[Blender系列02：操作入口与官方MCP安装]]
- **首次出现**：2026-09-07
- **最近更新**：2026-11-29
- **最近核实**：2026-11-29
- **等级**：已验证
- **置信度**：0.9
- **状态**：active
- **时效类别**：实测经验
- **证据**：
  - 第三方文章｜2026-11-29｜支持｜[lab/blender_mcp](https://projects.blender.org/lab/blender_mcp)
  - 本人实测｜2026-09-07｜支持｜[[Blender系列02：操作入口与官方MCP安装]]｜步骤：本机安装 Blender 官方 MCP 并对照官方手册
- **复核**：2026-11-29 确认——依据：Blender 官方仓库 [lab/blender_mcp](https://projects.blender.org/lab/blender_mcp) README："MCP Client ⇐ MCP/stdio ⇒ blender-mcp ⇐ TCP socket ⇒ Blender Add-on"，MCP Server 是 `mcp/blmcp/` 下的 Python 包、入口 `blender-mcp`，add-on 偏好面板配置 host / port——"MCP 只是连接、两段不同通信、运行方式与分发方式分开"均成立

> Blender 官方 MCP 安装实录给"MCP=连接层"的角色定位提供了 DCC 域强实证。**"MCP 比 Computer Use 高效"这个说法成立，但效率来自它背后能直接调用的 Blender API**（一次提交批量操作、读取对象数据、接收错误信息——纯界面操作做不到），MCP 本身只是连接协议；接入 MCP 也不会缩短渲染或模拟时间（那由应用设置与硬件决定）。MCP 的真实增量是把 API 路径接到"正在打开的场景"上——保留选中对象和编辑状态的对话式连续修改，这是一次性后台脚本给不了的。配套厘清两个常混层面：**"本地进程"说的是运行方式、"npm 包"说的是分发与安装方式**——npm 装的 MCP Server 启动后通常也是本地进程；MCP 只规定客户端与服务端如何通信，不规定实现语言与包仓库（官方 Blender MCP 是 Python 项目 + uv 启动）。且一条链路可以是两段不同通信：Codex↔MCP Server 走 MCP/STDIO，MCP Server↔Blender Add-on 走本机 TCP（端口 9876 是扩展桥接端口，不是供客户端填写的 HTTP MCP 地址）。与"同产品内解耦协议"Claim 同族——都是把 MCP 从"能力来源"还原为"连接协议"的角色澄清。

## 修改记录

- 2026-12-23 11:37｜迁移（第 3 批）｜证据类型 产品与服务→（删）；时效类别 （无）→实测经验；新增证据 第三方文章/支持、本人实测/支持｜等级 （无）→已验证；置信度 0.75（本机安装实录 + 官方手册核对）→0.9｜按 wiki/_scoring.md 从 Claim 与来源文章整理证据项，等级由脚本计算｜校验 d3f15a06
- 2026-12-23 18:31｜人工（用户裁决，Claude Code 执行）｜关于关系 mcp-vs-cli `extends` model-context-prot…→mcp-vs-cli `part-of` model-context-prot…｜不变｜关系类型按用户裁决改写：mcp-vs-cli extends model-context-protocol｜校验 f43089d2
