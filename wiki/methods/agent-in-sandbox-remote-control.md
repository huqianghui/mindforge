---
title: "Agent-in-Sandbox Remote Control"
aliases:
  - "把 coding agent 装进沙箱、本地只遥控"
created: "2026-11-29"
updated: "2026-11-29"
tags:
  - wiki
  - method
  - sandbox
  - aca-sandboxes
  - claude-code
  - github-copilot
method_type: "workflow"
related_concepts:
  - "[[aca-sandboxes]]"
  - "[[agent-sandbox]]"
  - "[[credential-out-of-sandbox]]"
  - "[[harness-terminal-sandbox]]"
related_methods: []
---

# Agent-in-Sandbox Remote Control（把 coding agent 装进沙箱、本地只遥控）

## 摘要

本地 agent 只把命令送进云沙箱执行时，有三个问题：要另外禁止 agent 在本机执行，key 留在本机，每调一次工具多一次 1~2 秒网络往返。反过来把 coding agent 本身装进沙箱：代码、依赖、agent 的整个循环都在墙里，本机只发任务、收结果。

遥控器有两种实现：一个几十行的脚本（`sbx`：起沙箱、送代码、发任务、取回改动、挂起），适合丢一个任务进去跑完；或者 VS Code 的 Agents window 经 Dev Tunnel 接到沙箱里常驻的 agent host，适合实时对话、中途审批、断开后接续。

## 适用条件

- **前置依赖**：自己掌控的云沙箱（如 ACA Sandboxes）及其 CLI；装好 agent 的镜像（ACA 公共镜像有 `claude`、`copilot`、`azure-dev`）；模型端点可被出站代理识别
- **适用场景**：要跑不可信或未细看的代码、又不想碰本机；希望 agent 在沙箱里跳过所有审批；需要多台沙箱 fan-out
- **不适用场景**：任务需要本机独有的资源；脚本模式下的长任务（exec 同步挂着，超时上限未测）；交互模式下要求 key 绝不进沙箱

## 步骤

### Step 1: 固化基线环境

- **输入**：公共镜像
- **操作**：临时放行安装所需域名，装好缺的工具（`claude` 镜像缺 pip）、写好环境变量文件，再收紧出站，打成快照
- **输出**：基线快照（约 200MB）
- **判断标准**：从快照起的沙箱 4 秒内可用，工具与环境变量都在

### Step 2: 处理凭据

- **输入**：模型端点的 token
- **操作**：脚本模式——token 经 `--from-stdin` 存进 sandbox group 的 secret，出站规则对模型端点 Transform 改写 Authorization，沙箱里只配假 token；交互模式——隧道用 GitHub 设备码登录
- **输出**：沙箱能调模型，且（脚本模式下）沙箱里拿不到真 token
- **判断标准**：egress decisions 显示模型请求命中注入规则；沙箱里的 token 变量是假值

### Step 3: 起沙箱并送代码

- **输入**：基线快照、本地仓库
- **操作**：从快照创建沙箱并挂出站策略；打包仓库（去掉 macOS 扩展属性）上传解包，解包不保留本机 uid 并加 git safe.directory
- **输出**：沙箱里的 `/work`
- **判断标准**：沙箱里 `git status` 正常

### Step 4: 发任务

- **输入**：任务文本
- **操作**：脚本模式——任务先写成文件，再 exec `claude -p … --dangerously-skip-permissions`（root 下要 `IS_SANDBOX=1`）；交互模式——Agents window 选中沙箱、选目录、关掉终端沙箱后发任务，先让它报告 hostname 核对位置
- **输出**：agent 在沙箱里完成循环
- **判断标准**：结果 JSON（脚本）或会话记录（交互）里任务完成

### Step 5: 取回结果并收尾

- **输入**：沙箱里的改动
- **操作**：只取已跟踪文件的 `git diff` 回本地 apply，新文件单独列出；挂起或删除沙箱（交互模式要先确认不再连）
- **输出**：本地改动、沙箱停止计费
- **判断标准**：本地 diff 正确，沙箱状态为 Stopped

## 决策点

| 条件 | 选择 | 理由 |
|------|------|------|
| 丢一个任务进去跑完即可 | 脚本遥控 | 用完挂起、按需从快照起，key 可以不进沙箱 |
| 要边看边聊、审批、接续会话 | Agents window 遥控 | agent host 常驻，会话留在沙箱里 |
| 要求 key 绝不进沙箱 | 脚本遥控 + 出站代理注入 | 交互模式下沙箱磁盘上有隧道登录 token |
| 长任务 | 后台启动 + 轮询结果文件，或 ACA triggers | 同步 exec 要一直挂着 |

## Claims

### Claim: agent 住进沙箱后，同一个修 bug 任务端到端约 35 秒，本地 agent 驱动沙箱要 2~4 分钟——差距主要来自每一步的 aca 往返，不是模型
- **ID**：agent-in-sandbox-remote-control-c01
- **来源**：[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]、[[Agent基础设施系列12：本地coding-agent调用ACA沙箱]]
- **首次出现**：2026-11-27
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> up 4.2 秒、push 2.8 秒、run 17.2 秒（4 轮、0.026 美元）、pull 4.2 秒、down 6.5 秒；本地 Copilot CLI 131 秒、Claude Code 229 秒（模型调用只占 51 秒）、VS Code Copilot 4 分 35 秒（含 15 次审批）。四次模型不完全一样，只能看量级。

### Claim: 两种遥控器的凭据位置不同——脚本模式可以做到沙箱里只有假 token；Agents window 模式下沙箱磁盘上存着隧道登录的 GitHub token
- **ID**：agent-in-sandbox-remote-control-c02
- **来源**：[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]、[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 交互模式下 `copilot-runtime` 进程环境里没有 token 类变量，客户端日志里有一次针对 GitHub API 的认证记录；模型调用的授权具体怎么传进沙箱没有核实到底。能确定的只是 `~/.vscode-cli/` 下存着 token，沙箱里的代码有可能读到。

### Claim: 交互模式下沙箱不能挂起——要关自动挂起，长期按运行状态计费；脚本模式用完即挂起
- **ID**：agent-in-sandbox-remote-control-c03
- **来源**：[[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]]、[[Agent基础设施系列13：把coding-agent装进ACA沙箱]]
- **首次出现**：2026-11-28
- **最近更新**：2026-11-29
- **置信度**：0.6
- **状态**：active

> 隧道是出站连接，连着用时沙箱也可能被判空闲挂起，所以要 `--auto-suspend disable`；一台沙箱一个常驻 agent host，大批量并发任务不划算。

## 实践记录

### Practice: 2026-11-27 — sbx 脚本遥控 Claude Code（ACA eastasia）

- **应用场景**：示例仓库的 median bug，沙箱里装依赖、修 bug、跑测试
- **实际结果**：成功
- **偏差与调整**：create 输出里先出现快照 ID，取第一个 UUID 取错；macOS tar 的 `._*` 文件让补丁整体应用失败；解包 uid 不同 git 报 dubious ownership；pull 要排除 `__pycache__`——四处都改进了脚本
- **经验教训**：脚本里只信 `Created sandbox:` 那一行；打包、解包、取回三处都要防平台差异
- **置信度影响**：提升"agent 装进沙箱快得多"的置信度

### Practice: 2026-11-28 — VS Code Agents window 经 Dev Tunnel 遥控（ACA eastasia）

- **应用场景**：同一个仓库，Agents window 选中沙箱执行
- **实际结果**：成功（第二轮）
- **偏差与调整**：第一轮复测因终端沙箱缺 `/dev/net/tun` 失败，关掉 Sandboxing for terminal 后 3 passed；GitHub Environments 这条路主机侧注册成功但客户端发现不了，改走 Dev Tunnels
- **经验教训**：agent 住进云沙箱就关掉终端沙箱；先核对 hostname 再发正式任务
- **置信度影响**：确认交互模式可用；凭据位置的 Claim 维持中等置信度

## 关联概念

- [[aca-sandboxes]] — `uses` 被遥控的那台 microVM
- [[agent-sandbox]] — `implements` agent 本身也当不可信、整个关进墙里
- [[credential-out-of-sandbox]] — `uses` 脚本模式下 token 由出站代理注入

## 关联方法

## 来源

- [[Agent基础设施系列13：把coding-agent装进ACA沙箱]] — 六步流程、key 不进沙箱、快照固化、sbx 脚本与坑
- [[Agent基础设施系列14：把ACA沙箱接进VS-Code-Agents-window]] — 交互式遥控、agent host、终端沙箱
- [[Agent基础设施系列12：本地coding-agent调用ACA沙箱]] — 对照组：本地 agent 驱动沙箱
