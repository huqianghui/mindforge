# CLAUDE.md

This file provides guidance to Claude Code when working with this **Obsidian vault**——一个个人笔记库，通过 LLM 辅助构建和维护个人知识库（Personal Knowledge Compiler）。

## ⛔ 最高指令：严肃任务不得为赶进度省略任何步骤（2026-11-23 用户要求）

本条优先级高于本文件其他所有规则、Memory 和任何"提高效率"的默认做法。

用户原话："现在绝对不能赶进度，去掉一些必要步骤。knowledge gap 本就是一件低频率，严肃，专业的事情。"

适用于低频、严肃、专业的分析与维护任务：`/knowledge-gap`、`/revalidate`、`/evolve-wiki`、`/detect-conflict`、`/loop-weekly`、全库 `/extract-knowledge`，以及用户明确说"全面""深度""认真"的调研。

1. **流程里写到的每一步都要做完**：每一路信号、每一个维度、每一项统计。不得因为"差不多够了""时间长""结果看起来合理"而跳过。
2. **失败不能静默**：某一步采集失败（API 报错、限流、无结果），要换方式重试；仍失败就在报告里写明失败原因和替代方式。
3. **结论要有一手依据**：要据以补 Claim、建页、改结论的论文和网页，必须打开全文核对结论、数字的原始出处和适用条件。只读了摘要的，标"仅摘要"，不得据此下结论。区分实验论文与立场、综述文章，转引的数字注明原始出处。
4. **交付前逐条自检**：对照流程清单，每一项标为"已做"或"失败已说明"，全部通过才交付。
5. **宁可慢，不交付有缺口的结果**。做不完就如实说做到哪一步、还差什么，而不是交一份看起来完整的报告。

2026-11-23 的违反记录：那期 knowledge gap 跳过了 GitHub trending 汇总、HF 技术趋势、arXiv 全文核对、暗引用统计。结果把一篇立场文章转引的数字当成它的原始发现，把"上下文压缩是否有损"说过头，用户指出后才补。

## What This Is

This is an **Obsidian vault** containing daily work journals, long-form notes on AI/DevOps topics, and a **Personal Knowledge Wiki** (`wiki/`). The vault is not a software project — there is no build system, test suite, or package manager. Claude Code's role here is **knowledge maintainer**（知识编排与维护），not code developer.

## Vault Structure

```
daily-work-item/          # Daily journals: YYYY-MM-DD-周X.md
asset/                    # All images, diagrams (.excalidraw, .png)
Notes/AI/                 # AI-related articles (subdirs: Context-Engineering, Claude-Code, agent, vibe-coding, Design-Tools, RAG)
Notes/DevOps/             # DevOps-related articles
Notes/tool/               # Tool learning notes
Azure/                    # Azure cloud articles
paper/                    # Paper reading notes (YYYY-MM-DD-Title.md)
book/                     # Book notes and philosophy
product/                  # Product analysis
personal-journal/         # ⛔ Private — NEVER read or analyze
wiki/                     # Personal Knowledge Wiki — see wiki/index.md for full structure
README.md                 # Repo landing page: site screenshots + usage guide (no article list)
ARTICLES.md               # Article navigation index (single source of truth for content listing)
```

## Key Rules

**Formatting details** (daily note structure, task syntax, link conventions) → see `.claude/agents/obsidian-agent.md`

Core rules that apply everywhere:
- **Links**: 分场景——**进 git 的文章**（`Notes/` `Azure/` `paper/` `book/` `product/`、README、ARTICLES.md）内部链接**必须**用相对路径 markdown 链接（空格编码 `%20`，如 `[标题](../../wiki/concepts/xxx.md)`），**禁止** `[[wikilink]]`（GitHub 不渲染）；`[[wikilinks]]` 仅用于不进 git 的内容（日记、personal-journal、inbox）和 `wiki/`（知识图谱脚本依赖 `[[]]` 语法解析关系，勿转换）。External links 用 `[content-title](url)`，链接文本必须用内容标题而非平台名。
- **Images**: `![alt](relative-path)` with correct `../` depth to root `asset/`. **Never** use `![[filename.png]]` wikilink syntax (GitHub cannot render it).
- **两个渲染器的交集才是可用语法**：进 git 的文章要在 **Obsidian 和 GitHub 上都正确渲染**，所以可用语法是两者的**交集**；真正无法兼容时**优先 GitHub**（对外可见的那一面）。已踩过的具体项——
  - **引用块里禁止放表格**（以及列表之外的任何块级结构）：`> | a | b |` 在 GitHub 渲染成表格，在 Obsidian 渲染成**裸竖线文本**，整段变成不可读的流水账。`>` 只用于**单行短注**；表格、代码块、图片一律放回正常层级，正常层级两边都渲染。写补充材料时先列表格再决定要不要加注，而不是把表格塞进注里。
  - **callout 只用 GitHub alert 的五种类型**（`NOTE` `TIP` `IMPORTANT` `WARNING` `CAUTION`）：其它类型（如 `[!INFO]`）在 Obsidian 是 callout，在 GitHub 退化成普通引用块。
  - **`![alt|宽度]` 的宽度只对 Obsidian 生效**：GitHub 把 `|700` 当 alt 文本，图照样显示但不限宽。沿用它（Obsidian 侧必须限宽），需要 GitHub 也限宽时才改 `<img src width>`。
  - **判定方式**：不要凭印象断言某语法"应该支持"。改完在 Obsidian 里实际看一眼，或 `grep -c '^> *|'` 这类机械检查扫一遍全目录；渲染假设和实际不符时，相信看到的那个。
- **Language**: Chinese for body text, English for technical terms. Use `（）` and `—`.
- **文章标题要简洁、能概括主题**（2026-10-14 用户要求）：标题只点明"讲什么"，不罗列结论和章节要点。系列文章用 `系列名 NN：主题`，主题部分一般**不超过约 20 个汉字**，最多再带一个短副题；**禁止**用顿号或破折号把三四个要点串进标题（反例："企业安全客户端下数字人无画无声——UDP 端口被钉死在首个对端、直连与 relay 同断、Chrome 侧验证与 WebSocket 下发兜底"；正例："Global Secure Access 下数字人的网络问题解析"）。具体结论放进 frontmatter `description` 和正文开头的叙述里（见 Operating Principles #11）。**文件名由标题派生、不含空格**：中英文之间的空格去掉，英文单词之间的空格换成连字符（如标题 `Voice Live 系列 17：Global Secure Access 下数字人的网络问题解析` → 文件名 `Voice-Live系列17：Global-Secure-Access下数字人的网络问题解析.md`）；`paper/` 的**标题必须保留**"论文阅读/精读/解读/初读："前缀（精简时不得删掉论文这层信息），文件名则保留 `YYYY-MM-DD-` 日期前缀、去掉"论文阅读："类前缀。改标题时同步更新所有引用（ARTICLES.md 导航文字、系列导读、交叉链接、wiki 与日记的 wikilink），并重跑 `wiki/scripts/export-graph.py`。
- **系列文章在网站导航里序号放最前面**（2026-12-22 用户要求："所有系列文章，能否把序号放到最前面……看到的字都是一样，不知道序号"）：导航栏宽度有限，`系列名 系列 NN：主题` 原样显示时只看得到相同的系列名。要**本地和网站都生效**，靠两件事：
  - **序号写进文件名和标题，一律用阿拉伯数字**：系列文章 `系列名 系列 NN：主题`（两位数 01、02……，第一篇也写；补充篇 `系列 NN 补充：`；也认 `使用笔记 NN：`）；论文分篇在末尾用 `（1）（2）（3）`，总览篇 `（0）`（paper-reading skill 同步）。Obsidian 本地按文件名排序，不认中文数字和"上中下"（会排成一、七、三，上、下、中），只有阿拉伯数字两边都能排对。2026-12-22 已把 Computer Use 与 Browser Use 系列（一~十）、Orca 使用笔记、StreamingVLM 与 Thinking in Streaming Video 分篇改成数字。
  - **网站导航把序号提到最前面**（`wiki/visualizer/src/docs/series.ts`）：目录树显示"两位序号标签 + 主题"、按数值排序，"补充"篇显示"NN 补"排在正篇后；同目录多个系列时显示"NN 系列名 · 主题"；"最近阅读""我的收藏"第一行"NN · 主题"、第二行系列名；悬停显示完整标题。中文数字与"总览/上/中/下"旧写法仍兼容，但新文章不再用。"系列"二字、序号、中文冒号缺一，导航就退回显示完整标题；新增写法时同步改 `series.ts` 的正则。
- **Frontmatter 是 YAML**：`title` / `description` 等值里**禁止**出现英文冒号加空格（`: `）、行首 `#` 或 ` #`，否则 GitHub（Ruby Psych）整页报 "mapping values are not allowed"。代码类表述改写为无冒号形式（如 `iceTransportPolicy 设为 relay`）或改用中文冒号。写完可用 `python3 /tmp/fm_check.py` 类脚本（PyYAML 解析全部进 git 的 md frontmatter）自检。
- **personal-journal/**: 私人日志目录。正常读写编辑**允许**（Claude Code 是日记工具），但**禁止**从中提取知识到 wiki，**禁止**提交到 git（L1 Hook + `.gitignore` 双重保护）。
- **进 git 的文章默认脱敏**：文章是"技术探讨"，不是项目日志。**禁止**写入真实业务原文（面试题目、客户对话、persona 名）、软件版本号（v0.x.y）、PR/issue 号、代码路径与内部函数/文件名、"bug / 生产事故 / 真实面试" 叙事、指向内部报告的分享链接；一律改成通用示例与相对表述（"第一代/当前"、"会话构建器"、"一个案例"）。**用户提供的素材含这些信息也不得照抄**——确需保留时**必须先与用户确认**再落盘。
- **进 git 的文章只写信息和内容，不写个人内部操作与流程**（2026-10-12 用户要求）：**禁止**出现素材怎么来的、怎么流转的这类工作流描述——如"经 `inbox/codex` 交接"、"Codex 侧对……的分析"、"由某某会话落盘"、"与 ChatGPT 的讨论"、"与 Codex（某模型）的实操记录"、"基于与 AI 的深度讨论整理"、ChatGPT share 原始对话链接、指向本地素材目录（`inbox/`、`output/` 等不进 git 的路径）的说明或链接。**禁止**任何在 GitHub repo 上打不开的链接（本地附件、gitignore 路径、绝对路径）。素材出处只写对读者有用的外部来源（公开视频/文档/仓库）；文章主题本身就是工作流（如 Loop Engineering、PKC 系列）时不受此限。
- **私人内容永远不进 git**：`daily-work-item/`（含其 `asset/`）与 `personal-journal/` 整目录**永远禁止**提交到 git/GitHub。**禁止** `git add -f` 绕过 `.gitignore`——它就是隐私边界。即使用户说"commit & push"，也只提交非私人路径，**不得**把私人目录列为提交选项。L1 三重 gate：`.git/hooks/pre-commit`（拦截暂存）+ `.git/hooks/pre-push`（扫描待推送 commit）+ `.claude/hooks/guard-private-journal.sh`（拦截 `git add -f`/`--no-verify` 及涉私人目录的 git 变更命令）。

## Agent Routing

| Agent | File | Role |
|-------|------|------|
| `obsidian-agent` | `.claude/agents/obsidian-agent.md` | Vault 操作主力：日记管理、任务追踪、笔记创建、wiki 页面 I/O |
| `knowledge-extractor` | `.claude/agents/knowledge-extractor.md` | 知识提取：从日记/文章中识别概念/方法/决策、提取 Claims |
| `knowledge-maintainer` | `.claude/agents/knowledge-maintainer.md` | 知识维护：按证据重算等级与状态、生成摘要、刷新关联、列出待复核 |
| `conflict-detector` | `.claude/agents/conflict-detector.md` | 冲突检测：扫描 Claims 发现矛盾（只读） |
| `editor-agent` | `.claude/agents/editor-agent.md` | 文章编辑：质量润色、结构优化、格式统一 |
| `cultivation-master` | `.claude/agents/cultivation-master.md` | 修行陪伴导师：性命双修指导、打卡分析、经典导读、个人日记管理 |

**路由规则**：
- 日记/任务/笔记操作 → `obsidian-agent`（via `/obsidian` 或 `/daily`）
- 知识提取/周报 → `knowledge-extractor`（via `/extract-knowledge` 或 `/weekly-review`）
- Wiki 维护 → `knowledge-maintainer`（via `/evolve-wiki`）
- 冲突检测 → `conflict-detector`（via `/detect-conflict`）
- 文章润色 → `editor-agent`
- 修行/锻炼/个人日记/情绪管理 → `cultivation-master`（via `/guru`）
- 写论文阅读文章（含用 inbox 讨论素材或分享链接成文）→ `paper-reading` skill（via `/paper-reading`）：以用户的疑问为主线，先列疑问与赞许点映射给用户确认再动笔；写几篇按内容量、复杂度和疑问的组织关系决定，不固定为"总览 + 上中下"；标题用论文原题（2026-12-20 用户确认）

## Codex Handoff（inbox/codex 取料协议）

`inbox/codex/` 是 Codex 讨论内容的落盘交接区（Codex 侧按 AGENTS.md 约定写入，`status: raw`）。当用户说"从 inbox 取素材写文章"、"用 inbox 里的讨论成文"或类似指令时：

1. 取 `inbox/codex/` 中 `status: raw` 的文件（用户未指定时取最新，列出候选让用户确认）
2. 按 vault 规则成文（格式、脱敏、目录归属、ARTICLES.md 导航、交叉引用、**回绑当日日记任务**——见 Operating Principles #4 双向绑定）——素材是完整问答原文，摘要取舍在这一步做
3. 成文后把源文件 frontmatter 的 `status` 改为 `processed` 并在其中补一行 `output: <成文路径>` 作溯源
4. 该目录不进 git（原始素材可能含未脱敏个人信息），成品文章正常提交

完整约定见 `inbox/codex/README.md`。

## 觉察与深度思考记录（mindful-awareness / deep-thinking skill）

两个 skill 来自 [mindful-thinking-skills](https://github.com/huqianghui/mindful-thinking-skills)，方法见 `book/如何训练自己的思考.md`。在本 vault 中记录位置固定如下（skill 会先读这里）：

- **觉察记录**（mindful-awareness）：写进**当日日记**末尾的 `## 觉察记录` 小节，没有就在 `## 其他事项：` 之前新建；每次一行，格式按 skill 约定。每周回看读最近 7 天日记的这一小节。
- **深度思考记录**（deep-thinking）：每个问题一篇，写到 `personal-journal/思考/YYYY-MM-DD-主题.md`（目录不存在就建）；完成后在当日日记"每周深度思考"任务下加 `✅ [[文件名]]` 回绑。到期回看、月度回看都读这个目录。
- **训练记录与本周指导**：训练记录写 `personal-journal/思考/训练/YYYY-MM.md`；本周指导写 `personal-journal/思考/指导/YYYY-MM-DD.md`，由 `.claude/commands/thinking-guide.md` 每周六 13:03 经 `run-loop.sh` 生成，15:00 运动提醒（`~/.local/bin/fitness-remind.sh` 调 `thinking-remind.sh --weekly`）顺带推送摘要；周日本周还没有思考记录时再推一次。
- 两类记录都是私人内容：不提交、不提取到 wiki。

## Tools

**Obsidian Plugins**: calendar, copilot, dataview, excalibrain, day-planner, icon-folder, kanban, minimal-settings, pandoc, tasks-plugin, table-editor. PDF export via pandoc plugin (system pandoc installed via brew).

**Tavily MCP** is the default web search tool. Use `tavily_search`, `tavily_extract`, `tavily_crawl`, `tavily_map`, `tavily_research` instead of `WebSearch`. `WebFetch` can still be used for specific known URLs.

- **URL 路由**：认证网站（chatgpt.com、docs.google.com、mp.weixin.qq.com 等）**必须直接用 Playwright**，禁止先试 WebFetch/tavily。详见 `.claude/rules/url-routing.md`

**qmd** is a local hybrid search engine (BM25 + vector + LLM reranking). Collection `mindforge` indexes all `.md` files.
- Search: `qmd query "search term"` or `qmd search "keyword" -c mindforge`
- Re-index: `qmd update && qmd embed`（`update` 重新扫描文件，新增/改名的文件才会进索引；只跑 `embed` 不会收录新文件）

## Knowledge Layer (LLM Wiki)

The vault includes a **Personal Knowledge Wiki** (`wiki/`) following the Karpathy LLM Wiki model: knowledge is "compiled once and kept current, not re-derived on every query."

**Full documentation**: `wiki/index.md` — contains wiki structure, knowledge schema (Concept/Method/Decision pages + Claims), workflows, relation types, and indexes.

**Key references**:
- `wiki/index.md` — Wiki 导航、Schema 说明、概念/方法/决策索引、知识工作流表
- `wiki/_relations.md` — 8 种关系类型定义（implements/grounds/extends/constrains/contrasts/part-of/uses/produces）
- `wiki/_template_concept.md` / `_template_method.md` / `_template_decision.md` — 页面模板

### Architecture Principles

1. **Vault is Source of Truth** — `wiki/` Markdown files are the persistent knowledge store. Claude Code is the maintainer, not the brain.
2. **Single-Writer** — All file I/O to `wiki/` goes through sequential command pipelines. Never have multiple agents write to the same file simultaneously.
3. **Claim-based Schema** — Knowledge is structured as assertions with structured evidence items, a grade computed from that evidence by `wiki/scripts/claims.py` (待验证 / 可用 / 已验证; confidence is derived from the grade), a time class, and lifecycle status (active/conflicting/outdated/stale). Rules: `wiki/_scoring.md`; all writes go through `claims.py edit / page-edit` and leave an audit trail.
4. **Incremental Evolution** — Wiki pages evolve through repeated extraction and review cycles. Don't try to build a complete knowledge base in one pass.
5. **Atomic Concept Extraction** — 提取知识时，不仅提取复合/应用层概念，还必须识别**重要的原子概念**并独立建页。判断标准（需同时满足）：① 在文章中被**定义或深入解释**（而非仅提及）；② 是某个领域（技术、哲学、认知、表达都算）的**基础性概念**（如"控制论"、"负反馈"、"RAG"、"本体论"），而非通用术语（如 API、JSON）；③ 被 2+ 篇文章引用或作为其他概念页的理论基础。宁缺勿滥——不确定时不建页。
6. **书、论文、文章按同一标准提取**（2026-11-24 用户要求）——三类都是认识世界的一部分，最终都是为了提升人的能力和认知水平；技术是手段和路径，不是目的，也不是全部。用户原话："书，论文，文章都按照统一标准来处理……技术是手段是路径，不是目的不是全部。"执行上：① 同一套提取、建页、复核标准适用于 `Notes/` `Azure/` `product/` 的文章与 `book/` `paper/`，**不得**以"非技术领域""与技术图谱关联弱"为由不提取或登记覆盖豁免；② 技术论点着墨多，是因为它发展快、是专业领域、文章本身也聚焦技术，这是**篇幅上的差别，不是对待上的差别**；哲学、认知、表达这类内容同样完整提取，领域在 wiki 里还没有页时建领域根页、index 新增分类；③ 每次 `/extract-knowledge` 都按同一把尺子检查抽取厚度，长文只抽了一两条的要补，不分来源目录。2026-11-23 曾把魏斯曼读书笔记判为非技术而不进 wiki，11-24 被纠正；随后把规则写成"书和论文要特殊照顾"，再次被纠正为"统一标准"。

### Knowledge Ingest Workflow

When adding new knowledge to the vault:

1. **Collect** — save raw source into the appropriate directory
2. **Create note** — write Markdown with proper frontmatter (`title`, `created`, `tags`)
3. **Cross-reference** — add cross-links to related articles（进 git 的文章用相对路径 markdown 链接；非 git 内容才用 `[[wikilinks]]`）; check `ARTICLES.md` for related topics
4. **Update ARTICLES.md** — add article link under the correct section（README 不再列文章）
5. **Refresh search** — run `qmd update && qmd embed` to update the search index

## Operating Principles

1. **Read before writing** — always read the target file first
2. **Minimal edits** — use Edit tool for surgical changes, never rewrite whole files unnecessarily
3. **Format consistency** — follow the conventions above exactly; don't introduce new formats
4. **Complete linkage（双向绑定）** — when updating task status, also update related notes and references；**反向同样成立**：成文/产出物完成时，必须回绑到当日日记的对应任务（"今天主任务"或"追踪任务"下加 ✅ 行 + `[[wikilink]]`）。"文章 → ARTICLES.md/系列导航"和"文章 → 当日任务"两个方向都要做，缺一即视为成文流程未完成
5. **.pen files** — use only Pencil MCP tools (never Read/Grep) to access `.pen` file contents
6. **Diagrams** — 按内容类型选工具，**不强制某一种形式**（2026-11-24 用户要求）：流程/pipeline/时间线/阶段进度类不要只写文字流程或 ASCII 箭头链，可以画成动态 SVG，也可以用手绘图、动图、截图等更合适的形式。动态 SVG 的做法是 SVG 原生 `animateMotion` 粒子 + CSS `@keyframes` 流动光带/呼吸脉冲，状态分层配色可用（已完成=青绿 `#2dd4bf` 流动、当前=琥珀 `#fbbf24` 脉冲、规划=灰暗 `#334155` 虚线），但配色与底色不必固定，按文章主题换（见 #9），Obsidian/GitHub 均可渲染，参考样例 `asset/jalapeno-chip-pipeline-2026-08-26.svg` 与 `asset/jalapeno-timeline-2026-08-26.svg`；架构图/关系图 default to Excalidraw skill。所有图放入根 `asset/`，命名 `主题-YYYY-MM-DD.ext`，embed using `![alt](../asset/filename.ext)`。**嵌入 SVG/图片必须限宽**：alt 文本加 `|宽度` 后缀（如 `![调用链对比|700](../asset/xxx.svg)`），默认 700 左右——不限宽会在 Obsidian 中占满整个页面宽度。**SVG 文字必须可读、不得重叠（2026-10-03 踩坑）**：① 写完**必须**用 `rsvg-convert -w 1400 x.svg -o /tmp/x.png` 渲染成 PNG 并用 Read 工具实际看图核对，禁止只凭坐标推算就交付；② 时间轴/流程节点上只放短标签（如 `#4 ✗`），错误码、说明等长文本放到轴下方**阶梯式引线行**（右侧事件放高行、左侧放低行，引线才不会穿过其他行的文字），不要把长文本居中压在相邻节点上；③ 字号下限：正文 13px、节点标签 15px、标题 18px，画布宽度不少于 1000，文字多就加宽画布或拆行，不要缩字号；④ 文章嵌入宽度随之放到 `|900` 左右。参考改正后样例 `asset/voicelive-avatar-rate-limit-timeline-2026-10-03.svg`
7. **个性化记忆优先于默认行为** — 当 Memory 中的用户反馈与你的默认行为模式冲突时，**Memory 中的反馈优先**。具体执行：在做任何有多种方式的操作前（URL 访问、文件创建、格式选择等），先回忆 Memory 中是否有该场景的用户反馈，有则遵守，无则使用默认策略。
8. **添加任务只做添加** — 用户让"添加任务"时，**只**把该条任务写入日记对应区域，**禁止**附带任何多余动作：不调查/搜索任务内容、不补充链接或背景资料、不写文章或笔记、不主动扩展子项。加完即止。
9. **文章要图文并茂、形式多样，不要"表格 + ASCII 堆砌"**（2026-10-27 用户再次强调，已多次提过）——成文前、交付前都按下列标准自检：
   - **图是点睛之笔，要恰到好处**（2026-11-24 用户原话："图片，svg 等都是点金之笔，要恰到好处。能一图顶千言的效果，而不是为了硬性规定"）：每放一张图、一段动图或视频，先问它是否说清了文字很难说清的东西；做不到"一图顶千言"的就不放，宁少勿滥。
   - **成文前先给配图初判，和用户讨论后再做**（2026-11-24 用户要求："下次写文章的时候，大概需要几张图，使用什么机制来构建的话，你给出初步的判断，给我来讨论。然后逐步形成一些规则。但是我不希望这些规则，都定死了，而是需要根据内容，包括发展来变化"）：动笔前列出大致几张图、每张要说明什么、为什么值得放、用什么方式做（SVG / 数据图 / 动图 / 截图 / 生成图 / 手绘 / 实拍样片等），等用户确认再做。本条之下的媒介与风格说明是**当前的经验，不是定死的规则**，随内容和工具发展调整；讨论中反复验证有效的做法再补充进来。
   - **可直接调用的生成资源**（2026-11-24 用户确认）：图片用 `~/.agents/skills/azure-imagegen`（gpt-image-2.5-flare 默认 / gpt-image-2.5-sunburst 重质量），视频用 `~/.codex/skills/azure-foundry-video`（Foundry 上五个视频模型，2 RPM）。可以在 Claude Code 里直接调用脚本，但**每次生成前先给出方案**（生成几张 / 几条、各是什么、用哪个模型和参数、大致费用），与用户讨论确认后再动手；生成内容在图注标明模型与"AI 生成"。
   - **媒介按内容选，不按配额**（2026-11-24 用户要求："看着这些 svg 有点倦怠了""两三张机制 SVG，根据内容来""如果每一篇都要求2~3张的话，所有的文章类型，所有的内容都千篇一律""我希望能根据内容，进行灵活调整"）：**不再要求每篇固定 2~3 张 SVG**。先问这段内容最适合用什么展示——机制、结构、数据用 SVG 或数据图；动作、过程、前后变化用动图（animated WebP，GitHub 与 Obsidian 都能自动播放）或短视频；工具实操用真实截图、录屏；氛围、概念类比、场景用生成图（图注标明 AI 生成，不画真实人物、品牌、客户界面）；推演、草图用 Excalidraw 手绘风。有真实样片、截图时优先用它们，SVG 是辅助而不是默认。
   - **SVG 要换风格，不套同一个模板**：配色、深 / 浅底、字体、表达方式（精确图、手绘风、卡片、信息图、等距图）按文章主题和内容定，同一系列内也可以有变化；#6 的青绿 / 琥珀 / 灰状态配色只是流程类图的一种选项，不是所有图的统一皮肤。需要画机制图时，单张信息密度仍以 `asset/azure-tag-guardian-components-2026-10-26.svg` 为参照（分区、组件职责、编号数据流、图例），只有三五个方框加一行字的示意图不算数。
   - **禁止用 ```text ASCII 框线图表达流程、架构、调用链**：改用图来表达（SVG、手绘图、动图等，按内容选，见 #6）。代码块只放真实命令、代码、配置、协议原文。
   - **表格只用于真正的多维对比或查阅清单**，每篇一般不超过 4~5 张；单维信息改用其他形式：加粗引导句的段落、编号步骤、要点列表、GitHub alert（`NOTE/TIP/IMPORTANT/WARNING/CAUTION`）、对比卡片 / 决策树 / 光谱图 SVG。写完数一下 `^|---` 的数量，超了就改。
   - **SVG 交付前必须渲染核对**（`rsvg-convert` 出 PNG 用 Read 看图），文字不重叠、不出框。

10. **commit & push 收尾不加范围说明**（2026-10-28 用户再次要求；Memory 里已有这条仍被违反，故提权）——私人目录不进 git、开始前就存在的未跟踪文件（别的任务的 asset、`output/` 等）不顺带提交，这些是默认行为，**禁止**在回复里逐项说明"哪些没提交、为什么"，也不问"要不要一起提交"。只报 commit hash 与 push 结果；只有出现真正的异常（hook 拦截、冲突、push 失败、本次改动的文件被意外排除）才说明。同样不附"要不要 qmd embed"之类的尾巴。

11. **文章以用户本人的视角、正常叙事来写**（2026-11-01 用户要求）——文章是"我"的经验和知识，第一人称讲自己的场景、做法、踩过的坑和判断，直接说内容：
   - **外部素材（视频、文章、他人观点）只作引子**：开头一两句带出即可，正文**禁止**反复"视频里说……""某文提到……"，也不要拿外部观点逐条对照打分（如"视频观点 vs 我的场景"表）；
   - **不硬套框架和概念词**：不为了好听编造事实上不成立的框架（如把三个独立场景说成"同一份文件、三个出口"），少用"中间层""消费环境""落地""升维""几乎必现"这类抽象词或行话，能用大白话说清的就用大白话；
   - **不写报告腔和自我说明**：少用"结论先行"式编号要点堆在开头，不写"这篇就来记一下""这是踩坑最多的一点""本文的图是这样画的"这类元叙述；每段直接讲事情本身。

12. **动作指导必须多模态辅助**（2026-11-03 用户要求）——修行导师（`/guru`、`cultivation-master`）安排或调整任何具体动作（力量训练、拉伸、瑜伽、太极、静坐姿势、调息等）时，每个动作都要配**动作过程图 + 视频教程链接**，和部位、要领一起写进对应页面（如 `personal-journal/修行/健身训练计划.md`），不能只给文字：
   - **图**：必须是网上找的**真人实拍示范图**，**禁止自绘 SVG 充当动作示范**（2026-11-03 用户纠正）。先查开源图库 free-exercise-db（Unlicense，按 id 取 `exercises/<id>/0.jpg`、`1.jpg`），库里没有再查 Wikimedia Commons 等可复用授权图库（CC BY 类要在页面注明作者与许可）；存 `personal-journal/修行/asset/`，下载后用 Read 看图确认动作对得上
   - **视频**：YouTube（英文动作名 + form tutorial）与 B 站（中文动作名 + 动作教学）搜索链接并列，说明是搜索页、未逐个核对

13. **wiki 知识提取/维护后自动 commit & push**（2026-11-05 用户要求："必须提交""下次这种都能自动 commit & push"）——`/extract-knowledge`、`/evolve-wiki` 及任何改动 `wiki/` 的知识编译完成后，**不问直接**提交并推送（只含 wiki 与本次改动的非私人文件），hook 重新生成的 `wiki-graph.json`/README 统计补 `chore` commit 一起推；收尾按 #10 只报 hash 与结果。不得把 wiki 改动留在工作区过夜。

14. **文章成文/修改后直接 commit & push**（2026-11-15 用户要求："以后都可以先 commit & push"）——进 git 的文章（含配图、ARTICLES.md、交叉链接）写完或改完一轮，**不问直接**提交并推送，按逻辑改动分成几个 commit 依次提交；只含本次改动的非私人文件，收尾按 #10 只报 hash 与结果。

15. **多篇论文的阅读任务要写下阅读顺序和理由**（2026-12-18 用户要求）——日记里出现一组多篇论文的阅读任务、或用户问阅读先后时，**直接把任务里的论文清单改写成按阅读顺序排列的一份清单**，不要在原清单之外另加一个"阅读顺序"子项（两份重复，2026-12-18 被指出）。改写后包括：总体思路（先读哪类、为什么）、主线按序每篇一行、按问题或推测分组的补读、留到最后的篇目及原因、未核对原文的篇目说明。每篇保留原清单里的信息：原文链接 `[论文名](url)`、arXiv 号、所属方向、一句话要点、先读的加粗标记，再加上排在这个位置的理由。只在对话里口头回答、不落进日记，视为没做完。

16. **检索、打分、过滤类参数不写死在代码里，默认值要和用户商量**（2026-12-25 用户要求："以后这些参数都这么处理，不能 hard coding 在代码中，也不和我商量"）——wiki 脚本里的阈值（如候选边 30 / 90 天）写进 `_relations.md` 或 `_scoring.md` 并说明，默认值在回复里列出来历并请用户确认。企业版应用的参数与提示词细则在私有仓库 mindforge-managed-app 的 CLAUDE.md，不写进本仓库。

17. **企业版的设计、脚本、本体不进本仓库**（2026-12-26 用户要求：本仓库是个人版，企业版的设计、文档、脚本、本体只放在私有仓库 mindforge-managed-app）——本体与知识库脚本（`wiki/_relations.md`、`_scoring.md`、`_template_*.md`、`*.ttl`、`wiki/scripts/` 除 `build-articles-search.py`）已 gitignore，本地照常改，post-commit 钩子自动收回私有仓库的 `kb/wiki/`，pre-commit 钩子拦截误暂存；新机器从私有仓库 `scripts/kb.sh overlay` 放回来。文章（含 EKC 系列）是设计思路，可以公开；但**不写**：表名、列名与表结构，存储过程名与索引名，本体的具体写法（前缀、属性命名、OWL / SHACL 写法、规则与脚本的文件名），参数默认值、门槛、权重与公式系数，模型名、部署名、云资源与身份名，同步流水线的实现细节，指向私有仓库的链接；要讲到时用通用说法（"检索存储过程""沿关系展开的查询""段落索引"）。EKC 完整版在私有仓库的 docs/ekc/。私有仓库每天同步时会校验本仓库有没有泄漏这些内容。

18. **需要用户审批的事项一条一条审，每条给判断用的上下文**（2026-12-28 用户要求："把这种审批模式，作为以后的审批形式。就是一条条来审批，给出一些我需要判断的上下文等"）——适用于所有要用户拍板才写回的事项：候选边与边 Claim 归位（`/edge-claims`、`/evolve-wiki`）、冲突裁决（`/detect-conflict`）、复核结论（`/revalidate`）、方案回填（`/solution-backfill`）、待审 Claim 入库等。
   - **一条一个问题**：AskUserQuestion 每次最多放 4 条，每条单独一个问题，按顺序一轮一轮问完；**不提供"全部按预判"的整批选项**，也不把几条归成一堆让用户整体同意。用户自己说"剩下的按预判"时，才对剩余条目批量处理。
   - **每条问题自带判断上下文**（对话框里可能看不到前面的文字，问题本身要能独立看懂）：两端或涉及对象各是什么（一句话定义，裸 slug 带中文名）、原文怎么写（关系行、Claim 标题、证据原句）、我的判断和依据、另一种读法或顾虑；选项写清每个选择会改什么，推荐项放第一个并标 (Recommended)。
   - **预判要真读过**：给预判前读两端节点的定义和相关 Claim，不按类型名或标题猜；被用户纠正过的口径（如"层面不同不连 contrasts"）立即用到后面的条目上，并写进对应命令的判定准则。
   - **边问边写、分段提交**：每几轮裁决后就写回、校验、commit & push，不攒到最后一次性落盘；每批写回后报告前后统计。
   - 无人值守的循环（`/loop-hygiene`、`/loop-revalidate`）照旧只列不写，列的时候就按这个格式准备好每条的上下文，供手动审批时直接用。

- **记忆提权**：Memory 中的行为规则（"必须/禁止"）应提权到 CLAUDE.md 或 Rules；背景知识留在 Memory。详见 `.claude/rules/memory-promotion.md`，使用 `/memory-review` 定期审查。


