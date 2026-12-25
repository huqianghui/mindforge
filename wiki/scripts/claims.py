#!/usr/bin/env python3
"""Claim 存储：每条 Claim 一个文件，放在 wiki/claims/<ID>.md。

文件格式：

    ---
    title: "论断原文"
    id: graphrag-c02
    tags:
      - wiki
      - claim
    ---

    ### Claim: 论断原文
    - **ID**：graphrag-c02
    - **关于**：[[graphrag]]、[[enterprise-ontology]]
    - **关于关系**：[[graphrag]] `contrasts` [[enterprise-ontology]]
    - **来源**：[[...]]
    - **首次出现**：YYYY-MM-DD
    - **最近更新**：YYYY-MM-DD
    - **最近核实**：YYYY-MM-DD          ← 脚本算
    - **等级**：可用                    ← 脚本算（待验证 / 可用 / 已验证）
    - **置信度**：0.75                  ← 由等级派生
    - **状态**：active                  ← 脚本算（outdated 除外）
    - **时效类别**：产品与服务
    - **证据**：
      - 官方文档｜YYYY-MM-DD｜支持｜[标题](URL)｜说明
    - **限定**：[[rag-architecture-comparison-c03]] — 一句话说明

    > 证据

规则：
- ID = 文件名 = `<最初所属页面>-c<两位以上数字>`；分配后永不修改，不复用；退役改状态，不删文件。
- 「关于」列出这条 Claim 所关于的概念 / 方法 / 决策节点，至少一个；第一个是主节点（统计、图谱里归它）。
- 「关于关系」：Claim 在说明节点之间的某条关联（边）时，写明是哪条边；边必须已在 source 节点的关联里声明，两端都要在「关于」里。
- 证据项、等级、时效与状态的规则见 wiki/_scoring.md；所有修改经 edit / page-edit 写入并留修改记录（见本文件 write 一节）。
- Claim 之间的关系只在源 Claim 一侧声明，四种：支持、反驳、限定、取代（A 取代 B ⇒ B 应为 outdated）。
- 概念 / 方法 / 决策页里的 `## Claims` 小节是由本脚本生成的索引，勿手改。

用法：
    python3 wiki/scripts/claims.py            # 校验（默认），有错误时退出码 1
    python3 wiki/scripts/claims.py index      # 重新生成各页 Claims 索引，然后校验
    python3 wiki/scripts/claims.py assign     # 给 wiki/claims/ 里缺 ID 的新 Claim 分配 ID 并改名，重建索引，校验
    python3 wiki/scripts/claims.py next <页面名>   # 打印该前缀下一个可用 ID
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent
ROOT = WIKI.parent
CLAIM_DIR = WIKI / "claims"
RETIRED_FILE = WIKI / "scripts" / "retired-claim-ids.txt"
RETIRED_PAGES_FILE = WIKI / "scripts" / "retired-pages.txt"
PAGE_DIRS = ["concepts", "methods", "decisions"]

RELATION_TYPES = {"支持": "supports", "反驳": "contradicts", "限定": "qualifies", "取代": "supersedes"}

RE_HEADING = re.compile(r"^### Claim[:：]\s*(.*)$")
RE_FIELD = re.compile(r"^- \*\*(.+?)\*\*：\s*(.*)$")
RE_WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]")
RE_ID_FORMAT = re.compile(r"^([a-z0-9][a-z0-9-]*)-c(\d{2,})$")
RE_EDGE_ITEM = re.compile(r"\[\[([^\]|#]+)\]\]\s*`([a-z-]+)`\s*\[\[([^\]|#]+)\]\]")
RE_PAGE_EDGE = re.compile(r"^- \[\[([^\]|#]+)[^\]]*\]\] — `([a-z-]+)`")
RE_REL_VALUE = re.compile(r"^\[\[([^\]|#]+)\]\]\s*(?:—\s*(.*))?$")

INDEX_START = "<!-- CLAIMS:START 由 wiki/scripts/claims.py index 生成，勿手改；Claim 正文在 wiki/claims/ -->"
INDEX_END = "<!-- CLAIMS:END -->"


# ---------------------------------------------------------------- pages

def page_files() -> dict[str, Path]:
    out: dict[str, Path] = {}
    for d in PAGE_DIRS:
        for f in sorted((WIKI / d).glob("*.md")):
            out[f.stem] = f
    return out


def page_edges() -> set[tuple[str, str, str]]:
    """页面「关联概念 / 关联方法」里声明的类型化边 (source, type, target)。"""
    out = set()
    for slug, p in page_files().items():
        sec = None
        for line in p.read_text(encoding="utf-8").split("\n"):
            if line.startswith("## "):
                sec = line[3:].strip()
            elif sec in ("关联概念", "关联方法"):
                m = RE_PAGE_EDGE.match(line)
                if m:
                    out.add((slug, m.group(2), m.group(1).strip()))
    return out


CANDIDATE_MARK = "（候选）"


def edges_in_text(slug: str, text: str) -> dict[tuple[str, str, str], bool]:
    """页面文本里声明的边 → 是否候选。只看「关联概念 / 关联方法」两节。"""
    out: dict[tuple[str, str, str], bool] = {}
    sec = None
    for line in text.split("\n"):
        if line.startswith("## "):
            sec = line[3:].strip()
        elif sec in ("关联概念", "关联方法"):
            m = RE_PAGE_EDGE.match(line)
            if m:
                out[(slug, m.group(2), m.group(1).strip())] = line.rstrip().endswith(CANDIDATE_MARK)
    return out


def page_edges_detail() -> dict[tuple[str, str, str], bool]:
    out: dict[tuple[str, str, str], bool] = {}
    for slug, p in page_files().items():
        out.update(edges_in_text(slug, p.read_text(encoding="utf-8")))
    return out


# 决策不是理论依据、约束或实现的源头：这三种关系指向决策（"X 支撑 / 约束了这个决策"），写在概念、方法一侧
DECISION_NOT_SOURCE = ("grounds", "constrains", "implements")


def direction_errors(edges) -> list[str]:
    """必然写反的方向：决策做 grounds / constrains / implements 的源头；决策出现在 part-of 两端（应改用 belongs-to）；belongs-to 起点不是决策；
    A implements B 的同时 B part-of A（实现不是抽象的整体，part-of 是写反了的重复）。"""
    kinds = {slug: page_type(p) for slug, p in page_files().items()}
    errs = []
    es = set(edges)
    for (s, t, d) in sorted(es):
        if kinds.get(s) == "decision" and t in DECISION_NOT_SOURCE:
            errs.append(f"方向写反：决策 {s} `{t}` {d}——{t} 应由 {d} 指向决策，写在 {d} 一侧")
        if t == "part-of" and "decision" in (kinds.get(s), kinds.get(d)):
            dec, other = (s, d) if kinds.get(s) == "decision" else (d, s)
            errs.append(f"类型用错：{s} `part-of` {d}——决策不做组成的两端，决策归属于概念写成 {dec} `belongs-to` {other}")
        if t == "belongs-to" and (kinds.get(s) != "decision" or kinds.get(d) == "decision"):
            errs.append(f"类型用错：{s} `belongs-to` {d}——归属只用于决策指向它所属的概念或方法")
        if t == "implements" and (d, "part-of", s) in es:
            errs.append(f"重复且写反：{s} `implements` {d}，同时 {d} `part-of` {s}——删掉 {d} 里的 part-of 行")
    return errs


HIERARCHY_TYPES = ("is-a", "part-of", "extends")


def hierarchy_cycles(edges) -> list[list[str]]:
    """层级关系里的环，每个环返回 [类型, a, b, …, a]；同一个环只报一次。"""
    out: list[list[str]] = []
    for typ in HIERARCHY_TYPES:
        g: dict[str, list[str]] = {}
        for s, t, d in edges:
            if t == typ:
                g.setdefault(s, []).append(d)
        state: dict[str, int] = {}  # 1 = 在当前路径上，2 = 已走完
        seen: set[frozenset] = set()

        def walk(u: str, path: list[str]) -> None:
            state[u] = 1
            for v in sorted(g.get(u, [])):
                if state.get(v) == 1:
                    cyc = path[path.index(v):] + [v]
                    key = frozenset(cyc)
                    if key not in seen:
                        seen.add(key)
                        out.append([typ] + cyc)
                elif v not in state:
                    walk(v, path + [v])
            state[u] = 2

        for u in sorted(g):
            if u not in state:
                walk(u, [u])
    return out


def page_type(path: Path) -> str:
    return {"concepts": "concept", "methods": "method", "decisions": "decision"}[path.parent.name]


# ---------------------------------------------------------------- claims

def parse_claim_text(text: str, path: Path | None = None) -> dict:
    """Parse a claim file. Returns a dict; unknown structure is kept in `raw`."""
    body = text
    if body.startswith("---\n"):
        end = body.find("\n---", 4)
        body = body[end + 4:].lstrip("\n") if end != -1 else body
    lines = body.split("\n")
    c: dict = {
        "file": path,
        "id": "",
        "statement": "",
        "fields": {},          # 字段名 -> 原始值（不含关系字段）
        "field_order": [],
        "about": [],
        "relations": [],       # [{type, target, description}]
        "about_edges": [],     # [(source, type, target)]
        "evidence": "",
        "raw": text,
        "id_line": None,
        "heading_line": None,
    }
    ev: list[str] = []
    for i, line in enumerate(lines):
        m = RE_HEADING.match(line)
        if m and c["heading_line"] is None:
            c["statement"] = m.group(1).strip()
            c["heading_line"] = i
            continue
        m = RE_FIELD.match(line)
        if m and not ev:
            key, val = m.group(1), m.group(2).strip()
            if key in RELATION_TYPES:
                rm = RE_REL_VALUE.match(val)
                c["relations"].append({
                    "type": key,
                    "target": rm.group(1).strip() if rm else "",
                    "description": (rm.group(2) or "").strip() if rm else val,
                    "raw": val,
                })
                continue
            if key == "ID":
                c["id"] = val
                c["id_line"] = i
            if key == "关于":
                c["about"] = [t.strip() for t in RE_WIKILINK.findall(val)]
            if key == "关于关系":
                c["about_edges"] = [(a.strip(), t, b.strip()) for a, t, b in RE_EDGE_ITEM.findall(val)]
                c["about_edges_raw"] = val
            c["fields"].setdefault(key, val)
            c["field_order"].append(key)
            continue
        if line.startswith(">"):
            ev.append(line.lstrip("> ").rstrip())
        elif ev and line.strip() == "":
            ev.append("")
    c["evidence"] = " ".join(x for x in ev if x).strip()
    return c


def load_claims() -> list[dict]:
    out = []
    for f in sorted(CLAIM_DIR.glob("*.md")):
        c = parse_claim_text(f.read_text(encoding="utf-8"), f)
        out.append(c)
    return out


def confidence_value(c: dict) -> float:
    m = re.match(r"\s*([0-9.]+)", c["fields"].get("置信度", ""))
    try:
        return float(m.group(1)) if m else 0.0
    except ValueError:
        return 0.0


def status_value(c: dict) -> str:
    v = c["fields"].get("状态", "").strip()
    return v.split()[0] if v else ""


def primary(c: dict) -> str:
    return c["about"][0] if c["about"] else ""


def claims_text_by_page(claims: list[dict] | None = None) -> dict[str, str]:
    """主页面 slug -> 以它为主页面的 Claim 正文拼接（去掉 frontmatter），供按旧格式解析页面文本的脚本使用。"""
    claims = claims if claims is not None else load_claims()
    out: dict[str, list[str]] = defaultdict(list)
    for c in claims:
        body = split_audit(c["raw"])[0]  # 修改记录不属于 Claim 正文，旧格式解析方不应读到
        if body.startswith("---\n"):
            end = body.find("\n---", 4)
            body = body[end + 4:].lstrip("\n")
        out[primary(c)].append(body.rstrip("\n"))
    return {k: "\n\n## Claims（正文，来自 wiki/claims/）\n\n" + "\n\n".join(v) + "\n" for k, v in out.items()}


def render_claim_file(c: dict, body_lines: list[str]) -> str:
    title = c["statement"]
    fm = ["---", f"title: {json.dumps(title, ensure_ascii=False)}", f"id: {c['id']}",
          "tags:", "  - wiki", "  - claim", "---", ""]
    return "\n".join(fm + body_lines).rstrip("\n") + "\n"


# ---------------------------------------------------------------- index

def build_index(claims: list[dict]) -> dict[str, list[str]]:
    by_page: dict[str, list[dict]] = defaultdict(list)
    also: dict[str, list[dict]] = defaultdict(list)
    for c in claims:
        for k, slug in enumerate(c["about"]):
            (by_page if k == 0 else also)[slug].append(c)
    pages = page_files()
    out: dict[str, list[str]] = {}
    edge_claims: dict[str, dict] = defaultdict(lambda: defaultdict(list))
    for c in claims:
        for e in c.get("about_edges", []):
            edge_claims[e[0]][e].append(c["id"])
            edge_claims[e[2]][e].append(c["id"])

    def key(c):
        m = RE_ID_FORMAT.match(c["id"])
        return (m.group(1), int(m.group(2))) if m else (c["id"], 0)

    def line(c):
        grade = c["fields"].get("等级", "").strip() or "待验证"
        return f"- [[{c['id']}]] {c['statement']}（{grade} · {status_value(c)}）"

    for slug in pages:
        own = sorted(by_page.get(slug, []), key=key)
        other = sorted(also.get(slug, []), key=key)
        block = [INDEX_START]
        if own:
            block += [line(c) for c in own]
        else:
            block.append("（本页暂无以它为主页面的 Claim）")
        if other:
            block += ["", "**也关于本页的 Claim**（主页面在别处）", ""]
            block += [line(c) for c in other]
        edges = edge_claims.get(slug, {})
        if edges:
            block += ["", "**说明本页关联的 Claim**", ""]
            for (src, typ, tgt), ids in sorted(edges.items()):
                arrow = f"本页 `{typ}` [[{tgt}]]" if src == slug else f"[[{src}]] `{typ}` 本页"
                block.append(f"- {arrow}：" + "、".join(f"[[{i}]]" for i in sorted(ids)))
        block.append(INDEX_END)
        out[slug] = block
    return out


def apply_index(path: Path, block: list[str]) -> str:
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    if INDEX_START in text:
        s = next(i for i, l in enumerate(lines) if l.strip() == INDEX_START)
        e = next(i for i, l in enumerate(lines) if l.strip() == INDEX_END and i > s)
        lines[s:e + 1] = block
    else:
        # 没有索引：插在 ## Claims 标题下；没有 ## Claims 就加在第一个关联/来源小节之前
        h = next((i for i, l in enumerate(lines) if l.strip() in ("## Claims", "## Claim")), None)
        if h is None:
            anchor = next((i for i, l in enumerate(lines)
                           if re.match(r"^## (冲突与演进|关联概念|关联方法|关联|来源)", l)), len(lines))
            lines[anchor:anchor] = ["## Claims", "", *block, ""]
        else:
            lines[h + 1:h + 1] = ["", *block]
    return "\n".join(lines)


def write_index(claims: list[dict] | None = None) -> int:
    claims = claims if claims is not None else load_claims()
    changed = 0
    for slug, block in build_index(claims).items():
        p = page_files()[slug]
        new = apply_index(p, block)
        if new != p.read_text(encoding="utf-8"):
            p.write_text(new, encoding="utf-8")
            changed += 1
    return changed


# ---------------------------------------------------------------- ids

def retired_ids() -> set[str]:
    """合并去重时删除的 Claim ID：永不复用，也不再报"HEAD 里有、现在没有"的警告。"""
    if not RETIRED_FILE.exists():
        return set()
    return {l.split("\t")[0].strip() for l in RETIRED_FILE.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")}


def retired_pages() -> dict[str, str]:
    """合并或退役的节点：slug → 并入的节点（规则见 wiki/_relations.md「约束与校验」）。"""
    if not RETIRED_PAGES_FILE.exists():
        return {}
    out = {}
    for l in RETIRED_PAGES_FILE.read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("#"):
            parts = l.split("\t")
            out[parts[0].strip()] = parts[1].strip() if len(parts) > 1 else ""
    return out


def pages_in_head() -> set[str]:
    out = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "--name-only", "HEAD",
                          "wiki/concepts/", "wiki/methods/", "wiki/decisions/"],
                         capture_output=True, text=True, check=False).stdout
    return {Path(l).stem for l in out.splitlines() if l.endswith(".md") and not Path(l).name.startswith("_")}


def ids_in_head() -> set[str]:
    found: set[str] = set()
    try:
        out = subprocess.run(
            ["git", "-C", str(ROOT), "grep", "-h", "-E", r"^- \*\*ID\*\*：", "HEAD", "--", "wiki"],
            capture_output=True, text=True, check=False).stdout
    except FileNotFoundError:
        return found
    for line in out.splitlines():
        m = RE_FIELD.match(line.split(":", 2)[-1] if line.startswith("HEAD:") else line)
        if m and m.group(1) == "ID":
            found.add(m.group(2).strip())
    return found


def next_id(prefix: str, used: set[str]) -> str:
    mx = 0
    for v in used:
        m = RE_ID_FORMAT.match(v)
        if m and m.group(1) == prefix:
            mx = max(mx, int(m.group(2)))
    return f"{prefix}-c{mx + 1:02d}"


def assign() -> int:
    claims = load_claims()
    used = {c["id"] for c in claims if c["id"]} | ids_in_head() | retired_ids()
    n = 0
    for c in claims:
        if c["id"]:
            continue
        if not c["about"]:
            print(f"跳过 {c['file'].name}：没有「关于」字段，无法确定 ID 前缀")
            continue
        new = next_id(primary(c), used)
        used.add(new)
        lines = c["raw"].split("\n")
        # 插入 ID 行到标题下
        h = next(i for i, l in enumerate(lines) if RE_HEADING.match(l))
        lines.insert(h + 1, f"- **ID**：{new}")
        c2 = parse_claim_text("\n".join(lines))
        c2["id"] = new
        body_start = next(i for i, l in enumerate(lines) if RE_HEADING.match(l))
        text = render_claim_file(c2, lines[body_start:])
        if "证据" in c2["fields"]:  # 新 Claim 按证据算等级、置信度、状态（wiki/_scoring.md），抽取方不写这三项
            import claim_scoring as cs
            text, _r = cs.apply_derived(text)
        (CLAIM_DIR / f"{new}.md").write_text(text, encoding="utf-8")
        c["file"].unlink()
        print(f"分配 {new} ← {c['file'].name}")
        n += 1
    print(f"已分配 {n} 个 Claim ID")
    return n


# ---------------------------------------------------------------- check

def check() -> int:
    claims = load_claims()
    pages = page_files()
    by_id = {c["id"]: c for c in claims if c["id"]}
    errors: list[str] = []
    warns: list[str] = []
    edges = page_edges()
    for c in claims:
        name = c["file"].name
        if c["heading_line"] is None:
            errors.append(f"{name}：没有 `### Claim:` 标题")
        if not c["id"]:
            errors.append(f"{name}：缺 ID（新 Claim 请运行 assign）")
            continue
        if c["file"].stem != c["id"]:
            errors.append(f"{name}：文件名与 ID {c['id']} 不一致")
        if not RE_ID_FORMAT.match(c["id"]):
            errors.append(f"{name}：ID 格式不对（应为 <页面名>-c<两位以上数字>）")
        if c["id_line"] is not None and c["heading_line"] is not None and c["id_line"] != c["heading_line"] + 1:
            errors.append(f"{name}：ID 行不在标题下第一行")
        if c["field_order"].count("ID") > 1:
            errors.append(f"{name}：多个 ID")
        if not c["about"]:
            errors.append(f"{name}：缺「关于」或其中没有 [[页面]]")
        for slug in c["about"]:
            if slug not in pages:
                errors.append(f"{name}：「关于」指向不存在的页面 [[{slug}]]")
        if len(set(c["about"])) != len(c["about"]):
            errors.append(f"{name}：「关于」里有重复页面")
        if "关于关系" in c["fields"] and not c["about_edges"]:
            errors.append(f"{name}：「关于关系」格式不对（应为 [[A]] `类型` [[B]]，多条用；分隔）")
        for e in c["about_edges"]:
            if e not in edges:
                errors.append(f"{name}：「关于关系」指向不存在的边 {e[0]} `{e[1]}` {e[2]}（边要在 source 页的关联里声明）")
            if e[0] not in c["about"] or e[2] not in c["about"]:
                errors.append(f"{name}：「关于关系」的两端 {e[0]}、{e[2]} 必须都在「关于」里")
        for field in ("来源", "首次出现", "最近更新", "置信度", "状态"):
            if field not in c["fields"]:
                errors.append(f"{name}：缺字段「{field}」")
        # 含义修订要改标题：旧式写法只在引文里加"现行结论"、标题停在旧说法，检索和问答读到的就是旧结论
        if "**现行结论" in c["raw"]:
            errors.append(f"{name}：引文里有「现行结论」标记——把标题改成现行结论，旧标题写成「**原论断**：」，说明写成「**修订说明（日期 修订）**：」")
        seen = set()
        for r in c["relations"]:
            if not r["target"]:
                errors.append(f"{name}：关系「{r['type']}」格式不对（应为 [[claim-id]] — 说明）：{r['raw']}")
                continue
            if r["target"] == c["id"]:
                errors.append(f"{name}：关系「{r['type']}」指向自己")
            elif r["target"] not in by_id:
                errors.append(f"{name}：关系「{r['type']}」指向不存在的 Claim [[{r['target']}]]")
            elif r["type"] == "取代" and status_value(by_id[r["target"]]) != "outdated":
                warns.append(f"{name} 取代 {r['target']}，但后者状态不是 outdated")
            k = (r["type"], r["target"])
            if k in seen:
                errors.append(f"{name}：重复的关系 {r['type']} → {r['target']}")
            seen.add(k)
    # 页面里不应再有 Claim 正文；索引必须是最新的
    expected = build_index(claims)
    for slug, p in pages.items():
        text = p.read_text(encoding="utf-8")
        if re.search(r"(?m)^### Claim[:：]", text):
            errors.append(f"{p.relative_to(ROOT)}：页面里还有 Claim 正文，应移到 wiki/claims/")
        if apply_index(p, expected[slug]) != text:
            errors.append(f"{p.relative_to(ROOT)}：Claims 索引不是最新，运行 claims.py index")
    # 镜像边：除 contrasts 外，同类型关系只在 source 侧声明一次（wiki/_relations.md 方向约定）
    for (src, typ, tgt) in sorted(edges):
        if typ != "contrasts" and (tgt, typ, src) in edges and src < tgt:
            errors.append(f"镜像边：{src} 与 {tgt} 互写 `{typ}`，只保留语义上的 source 一侧（见 wiki/_relations.md）")
    # 同一节点对同一目标只写一行同类型关系（「关联概念」「关联方法」两节合起来算）
    for slug, p in page_files().items():
        seen: dict[tuple[str, str], int] = {}
        sec = None
        for line in split_audit(p.read_text(encoding="utf-8"))[0].split("\n"):
            if line.startswith("## "):
                sec = line[3:].strip()
            elif sec in ("关联概念", "关联方法") and (m := RE_PAGE_EDGE.match(line)):
                k = (m.group(2), m.group(1).strip())
                seen[k] = seen.get(k, 0) + 1
        for (t, d), n in seen.items():
            if n > 1:
                errors.append(f"{slug}：对 {d} 写了 {n} 行 `{t}`，合成一行（描述可以合并）")
    # 关系类型与本体文件（wiki/_relations.md「关系类型一览」的逻辑性质列 → wiki/ontology.ttl）：
    # 表里每种关系都要写明逻辑性质；节点里不得用表外的类型；ontology.ttl 必须与表一致；导出图谱的类型清单要覆盖全表
    import ontology as _onto
    for msg in _onto.errors({t for (_s, t, _d) in edges}):
        errors.append(msg)
    _rows, _ = _onto.read_table()
    _eg = (WIKI / "scripts" / "export-graph.py").read_text(encoding="utf-8")
    for r in _rows:
        if f'"{r["type"]}"' not in _eg:
            errors.append(f"wiki/scripts/export-graph.py 的关系类型清单里没有 `{r['type']}`，图谱会丢掉这类边")
    # 方向规则（wiki/_relations.md「约束与校验」）：两端的类整体不限，只禁几种必然写反的组合
    for msg in direction_errors(edges):
        errors.append(msg)
    # 层级不成环：is-a、part-of、extends 是层级关系，沿同一类型走不能回到起点（wiki/_relations.md「约束与校验」）
    for cyc in hierarchy_cycles(edges):
        typ = cyc[0]
        errors.append(f"层级成环（`{typ}`）：" + " → ".join(cyc[1:]) + "——环上至少有一条边方向写反或类型用错")
    # 证据项与派生字段（wiki/_scoring.md）：等级、置信度必须等于按证据算出的值；状态随时间变化，不一致只警告
    import claim_scoring as cs
    for c in claims:
        name = c["file"].name
        if "证据" not in c["fields"]:
            errors.append(f"{name}：没有「证据」字段（规则见 wiki/_scoring.md）")
            continue
        body, _ = split_audit(c["raw"])
        r = cs.score_text(body)
        for e in r["errors"]:
            errors.append(f"{name}：{e}")
        if c["fields"].get("等级") != r["grade"]:
            errors.append(f"{name}：等级写的是「{c['fields'].get('等级')}」，按证据应为「{r['grade']}」——运行 claims.py score --write")
        if confidence_value(c) != r["confidence"]:
            errors.append(f"{name}：置信度 {c['fields'].get('置信度')} 与等级派生值 {r['confidence']} 不一致")
        st = status_value(c)
        if st != r["status"]:
            warns.append(f"{name}：状态「{st}」按当前日期应为「{r['status']}」——运行 claims.py score --write 刷新")
    # 新边与删边的审批（wiki/_relations.md「审批、依据与审计」）：和 HEAD 比
    errors.extend(edge_approval_errors(claims))
    retired = retired_ids()
    for rid in sorted(retired & set(by_id)):
        errors.append(f"{rid}：已列入 retired-claim-ids.txt，却仍有文件")
    for c in claims:
        for r in c["relations"]:
            if r["target"] in retired:
                errors.append(f"{c['file'].name}：关系指向已删除的 Claim {r['target']}（改指它并入的那条）")
    # 节点不能悄悄消失：HEAD 里有、现在没有的节点要登记在 retired-pages.txt（连同并入的节点），
    # 并入的那个节点要有人工记录；登记过的 slug 不能再有文件，也不能再被链接成关联
    gone_pages = retired_pages()
    current_pages = set(page_files())
    for slug in sorted(pages_in_head() - current_pages - set(gone_pages)):
        errors.append(f"节点 {slug} 被删除，但没有登记在 retired-pages.txt（格式：slug<TAB>并入的节点<TAB>日期<TAB>理由）")
    for slug, into in sorted(gone_pages.items()):
        if slug in current_pages:
            errors.append(f"节点 {slug}：已登记退役，却仍有文件")
        if into and into not in current_pages:
            errors.append(f"节点 {slug}：并入的节点 {into} 不存在")
    for (src, typ, tgt) in sorted(edges):
        if tgt in gone_pages:
            errors.append(f"{src} 的关联指向已退役的节点 {tgt}（改指 {gone_pages[tgt] or '别的节点'}）")
    # 同义词：同一个名字（slug、标题、别名归一化后）落在两个节点上，先警告，由负责人裁决合并或改名
    import synonyms
    for c in synonyms.candidates():
        if c["kind"] == "同名":
            warns.append(f"同名：{c['a']} 与 {c['b']} 都叫「{c['why']}」——合并、挪走别名，或在 synonym-decisions.txt 记为不是同义词（python3 wiki/scripts/synonyms.py）")
    removed = sorted(ids_in_head() - set(by_id) - retired)
    if removed:
        warns.append(f"{len(removed)} 个 ID 在 HEAD 中存在、现在找不到了（Claim 退役应改状态为 outdated，不删除）："
                     + "、".join(removed[:20]) + ("……" if len(removed) > 20 else ""))
    rel_n = sum(len(c["relations"]) for c in claims)
    multi = sum(1 for c in claims if len(c["about"]) > 1)
    on_edge = sum(1 for c in claims if c["about_edges"])
    print(f"Claim 共 {len(claims)} 条；关于多个页面的 {multi} 条；说明某条关联的 {on_edge} 条；Claim 之间的关系 {rel_n} 条")
    for w in warns:
        print(f"警告：{w}")
    if errors:
        print(f"错误 {len(errors)} 处：")
        for e in errors[:200]:
            print(f"  - {e}")
        return 1
    print("校验通过")
    return 0


# ---------------------------------------------------------------- write（唯一写入口，规则见 wiki/_scoring.md）
#
# 页面、Agent、循环、迁移都经这里改 Claim：读旧版 → 应用改动 → 重算派生字段 → 校验 → 追加「修改记录」。
# 修改记录每行六段：时间｜操作者｜改动｜等级变化｜理由｜校验 <正文哈希>；只追加，草稿里带的修改记录一律丢弃，保留文件原有的。
# 校验码是写入那一刻正文（不含修改记录）的哈希，对账时用它判断之后有没有人绕过接口直接改过文件。

AUDIT_HEADING = "## 修改记录"


def split_audit(text: str) -> tuple[str, list[str]]:
    """把 Claim 文本拆成 (正文, 修改记录行)。"""
    i = text.find("\n" + AUDIT_HEADING)
    if i == -1:
        return text.rstrip("\n"), []
    body, audit = text[:i], text[i + 1 + len(AUDIT_HEADING):]
    return body.rstrip("\n"), [l for l in audit.split("\n") if l.startswith("- ")]


def body_hash(body: str) -> str:
    import hashlib
    return hashlib.sha1(body.strip().encode("utf-8")).hexdigest()[:8]


def last_hash(audit: list[str]) -> str | None:
    m = re.search(r"｜校验 ([0-9a-f]{8})\s*$", audit[-1]) if audit else None
    return m.group(1) if m else None


def _short(v: str, n: int = 40) -> str:
    # 修改记录不用 wikilink：截断后会留下半截 [[...，在 Obsidian 里成为未解析链接
    v = re.sub(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]", r"\1", v).replace("[[", "").replace("]]", "")
    v = v.replace("｜", "/").strip()
    return v if len(v) <= n else v[: n - 1] + "…"


def describe_change(old: str, new: str) -> str:
    """改了什么：字段新旧值、证据增减、论断与引文是否改写。派生字段单独在等级变化里写。"""
    import claim_scoring as cs
    a, b = parse_claim_text(old), parse_claim_text(new)
    parts = []
    if a["statement"] != b["statement"]:
        parts.append(f"论断 {_short(a['statement'])}→{_short(b['statement'])}")
    skip = set(cs.DERIVED) | {"证据", "ID"}
    for k in dict.fromkeys(list(a["fields"]) + list(b["fields"])):
        if k in skip:
            continue
        va, vb = a["fields"].get(k), b["fields"].get(k)
        if va != vb:
            parts.append(f"{k} {_short(va) if va is not None else '（无）'}→{_short(vb) if vb is not None else '（删）'}")
    ra = {(r["type"], r["target"]) for r in a["relations"]}
    rb = {(r["type"], r["target"]) for r in b["relations"]}
    for t, g in sorted(rb - ra):
        parts.append(f"新增关系 {t} {g}")  # g 是 Claim ID，纯文本
    for t, g in sorted(ra - rb):
        parts.append(f"去掉关系 {t} {g}")
    ea, _ = cs.parse_evidence(old)
    eb, _ = cs.parse_evidence(new)
    key = lambda it: (it["kind"], it["date"], it["stance"], it["source"])
    ka = {key(it): it for it in ea}
    kb = {key(it): it for it in eb}
    added = [it for k, it in kb.items() if k not in ka]
    if added:
        parts.append("新增证据 " + "、".join(f"{it['kind']}/{it['stance']}" for it in added))
    for k, it in kb.items():
        if k in ka and ka[k]["note"] != it["note"]:
            parts.append(f"证据说明改动 {it['kind']} {it['date']}" + ("（标失效）" if it["note"].startswith("失效") else ""))
    removed = [k for k in ka if k not in kb]
    if removed:
        parts.append(f"删除证据 {len(removed)} 项")
    if a["evidence"] != b["evidence"]:
        parts.append("引文改写")
    return "；".join(parts)


def write_claim(cid: str, draft: str, actor: str, reason: str, now: str | None = None,
                base: str | None = None) -> tuple[bool, str]:
    """把草稿写成 Claim 的新版本。返回 (是否写入, 说明)。证据项只许追加或标失效，删除会被拒绝。"""
    import claim_scoring as cs
    from datetime import datetime
    path = CLAIM_DIR / f"{cid}.md"
    if not path.exists():
        return False, f"{cid} 不存在（新 Claim 走 assign）"
    if not actor.strip() or not reason.strip():
        return False, "操作者和理由都必须填写"
    # base：比较基准（对账时用 git 上一版）；默认是文件当前内容
    old_full = base if base is not None else path.read_text(encoding="utf-8")
    old_body, audit = split_audit(old_full)
    new_body, _ = split_audit(draft)
    if parse_claim_text(new_body)["id"] != cid:
        return False, "草稿里的 ID 与目标不一致，ID 不可修改"
    migrated = "证据" in parse_claim_text(new_body)["fields"]
    if migrated:  # 还没迁移的 Claim 只记审计，不打分
        new_body, r = cs.apply_derived(new_body)
        if r["errors"]:
            return False, "校验未通过：" + "；".join(r["errors"])
    ea, _ = cs.parse_evidence(old_body)
    eb, _ = cs.parse_evidence(new_body)
    kb = {(it["kind"], it["date"], it["stance"], it["source"]) for it in eb}
    if any((it["kind"], it["date"], it["stance"], it["source"]) not in kb for it in ea):
        return False, "证据项只能追加或在说明里标「失效：原因」，不能删除"
    change = describe_change(old_body, new_body)
    fa, fb = parse_claim_text(old_body)["fields"], parse_claim_text(new_body)["fields"]
    grade_change = "；".join(
        f"{k} {fa.get(k, '（无）')}→{fb.get(k)}" for k in ("等级", "置信度", "状态") if fa.get(k) != fb.get(k)
    ) or "不变"
    if not change and grade_change == "不变":
        return False, "没有改动"
    stamp = now or datetime.now().strftime("%Y-%m-%d %H:%M")
    audit.append(f"- {stamp}｜{_short(actor, 30)}｜{change or '只重算派生字段'}｜{grade_change}｜{reason.replace('｜', '/').strip()}｜校验 {body_hash(new_body)}")
    path.write_text(new_body + f"\n\n{AUDIT_HEADING}\n\n" + "\n".join(audit) + "\n", encoding="utf-8")
    return True, f"{cid}：{change or '重算'}｜{grade_change}"


def reconcile(write: bool) -> int:
    """找出绕过写入接口、直接编辑过的 Claim，按差异补一行审计并重算派生字段。
    判断依据：有修改记录的，看正文哈希是否等于最后一行记录的校验码；还没有修改记录的，看是否与 git HEAD 不同。
    挂在 pre-commit 上运行，保证人在 Obsidian 里直接改文件也留下记录。"""
    n = 0
    for p in sorted(CLAIM_DIR.glob("*.md")):
        if p.name.startswith("_"):
            continue
        cur = p.read_text(encoding="utf-8")
        body, audit = split_audit(cur)
        h = last_hash(audit)
        rel = p.relative_to(ROOT).as_posix()
        head = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, cwd=ROOT)
        if h is not None:
            if h == body_hash(body):
                continue
        elif head.returncode != 0 or head.stdout == cur:
            continue  # 新文件走 assign；或者没改过
        n += 1
        if not write:
            print(f"{p.stem}：直接编辑，缺修改记录")
            continue
        # 比较基准：git 上一版的正文 + 当前已有的修改记录（不丢掉上次提交之后经接口记下的条目）
        head_body = split_audit(head.stdout)[0] if head.returncode == 0 else body
        base = head_body + (f"\n\n{AUDIT_HEADING}\n\n" + "\n".join(audit) if audit else "")
        ok, msg = write_claim(p.stem, body, "人工（直接编辑）", "未填写理由（直接编辑文件，由对账补记；改动相对上次提交）", base=base)
        print(("补记 " if ok else "失败 ") + msg)
    # 页面：只看结构（边、候选标记、建页）
    for slug, p in page_files().items():
        cur = p.read_text(encoding="utf-8")
        body, audit = split_audit(cur)
        rel = p.relative_to(ROOT).as_posix()
        head = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, cwd=ROOT)
        h = last_hash(audit)
        if h is not None:
            if h == page_structure_hash(slug, body):
                continue
            base_body = None
        else:
            if head.returncode == 0 and page_structure_hash(slug, split_audit(head.stdout)[0]) == page_structure_hash(slug, body):
                continue
            base_body = split_audit(head.stdout)[0] if head.returncode == 0 else None
        n += 1
        if not write:
            print(f"{slug}：页面结构被直接编辑，缺修改记录")
            continue
        if h is None and base_body is None:  # 新页面
            p.unlink()
            ok, msg = write_page(slug, body, "人工（直接编辑）", "未填写理由（直接新建页面，由对账补记）",
                                 create_dir=p.parent.name)
        else:
            base = (base_body if base_body is not None else body) + (f"\n\n{AUDIT_HEADING}\n\n" + "\n".join(audit) if audit else "")
            if h is not None:  # 有记录但结构变了：拿最后一次记录时的结构无从还原，按 HEAD 比较
                base = (split_audit(head.stdout)[0] if head.returncode == 0 else body) + f"\n\n{AUDIT_HEADING}\n\n" + "\n".join(audit)
            ok, msg = write_page(slug, body, "人工（直接编辑）", "未填写理由（直接编辑页面结构，由对账补记；改动相对上次提交）", base=base)
        print(("补记 " if ok else "失败 ") + msg)
    print(f"直接编辑待补记 {n} 条" + ("（已处理）" if write else ""))
    return 0


# ---------------------------------------------------------------- pages：结构改动的审计（规则见 wiki/_relations.md「审批、依据与审计」）

RE_INDEX_BLOCK = re.compile(re.escape(INDEX_START) + r".*?" + re.escape(INDEX_END), re.S)


def page_structure_hash(slug: str, body: str) -> str:
    """页面结构的哈希：只看边（含候选标记）与是否存在，正文、摘要、Claims 索引的改动不影响它。"""
    edges = edges_in_text(slug, body)
    return body_hash("\n".join(f"{a} {t} {b} {int(c)}" for (a, t, b), c in sorted(edges.items())))


def describe_page_change(slug: str, old: str | None, new: str) -> str:
    ea = edges_in_text(slug, old) if old is not None else {}
    eb = edges_in_text(slug, new)
    fmt = lambda e: f"{e[0]} `{e[1]}` {e[2]}"  # 修改记录不用 wikilink
    parts = ["建页"] if old is None else []
    for e in sorted(set(eb) - set(ea)):
        parts.append(("新增候选 " if eb[e] else "新增关系 ") + fmt(e))
    for e in sorted(set(ea) - set(eb)):
        parts.append(("去掉候选 " if ea[e] else "去掉关系 ") + fmt(e))
    for e in sorted(set(ea) & set(eb)):
        if ea[e] and not eb[e]:
            parts.append("批准关系 " + fmt(e))
        elif not ea[e] and eb[e]:
            parts.append("改回候选 " + fmt(e))
    return "；".join(parts)


def page_path(slug: str) -> Path | None:
    return page_files().get(slug)


def write_page(slug: str, draft: str, actor: str, reason: str, create_dir: str | None = None,
               base: str | None = None, now: str | None = None) -> tuple[bool, str]:
    """写入页面新版本，结构改动追加到页面「修改记录」。create_dir=concepts/methods/decisions 时为建页。"""
    from datetime import datetime
    if not actor.strip() or not reason.strip():
        return False, "操作者和理由都必须填写"
    path = page_path(slug)
    if create_dir:
        if path is not None:
            return False, f"{slug} 已存在"
        path = WIKI / create_dir / f"{slug}.md"
        old_body, audit = None, []
    else:
        if path is None:
            return False, f"{slug} 不存在（建页用 --create <目录>）"
        old_full = base if base is not None else path.read_text(encoding="utf-8")
        old_body, audit = split_audit(old_full)
    new_body, _ = split_audit(draft)
    change = describe_page_change(slug, old_body, new_body)
    # 存量边的人工批准（2026-12-25，/edge-claims）：边本身不改，理由以「批准关系 [[A]] `t` [[B]]」开头，也要记一行，approved_edges() 按这行判断
    if not change and reason.strip().startswith("批准关系") and actor.startswith("人工"):
        change = reason.strip().split("：", 1)[0].split("，", 1)[0]
    if change:
        stamp = now or datetime.now().strftime("%Y-%m-%d %H:%M")
        audit.append(f"- {stamp}｜{_short(actor, 30)}｜{change}｜—｜{reason.replace('｜', '/').strip()}"
                     f"｜校验 {page_structure_hash(slug, new_body)}")
    text = new_body + (f"\n\n{AUDIT_HEADING}\n\n" + "\n".join(audit) if audit else "") + "\n"
    path.write_text(text, encoding="utf-8")
    return True, f"{slug}：{change or '只有正文改动（不记）'}"


def edge_support(claims: list[dict] | None = None) -> dict[tuple[str, str, str], str]:
    """每条已声明的边 → 有依据 / 依据弱 / 无依据（按「关于关系」指向它的 Claim 的等级）。"""
    claims = claims if claims is not None else load_claims()
    best: dict[tuple[str, str, str], int] = {}
    rank = {"已验证": 2, "可用": 2, "待验证": 1}
    for c in claims:
        if status_value(c) == "outdated":
            continue
        g = rank.get(c["fields"].get("等级", ""), 1)  # 没迁移的按待验证
        for a, t, b in c["about_edges"]:
            for e in ((a, t, b), (b, t, a)) if t == "contrasts" else ((a, t, b),):
                best[e] = max(best.get(e, 0), g)
    label = {2: "有依据", 1: "依据弱", 0: "无依据"}
    return {e: label[best.get(e, 0)] for e in page_edges_detail()}


def approved_edges() -> set[tuple[str, str, str]]:
    """节点修改记录里由人批准或人工新增过的边（维护界面的关系审批、export-graph 都按这个判断）。"""
    out: set[tuple[str, str, str]] = set()
    fmt = lambda e: f"[[{e[0]}]] `{e[1]}` [[{e[2]}]]"
    plain = lambda e: f"{e[0]} `{e[1]}` {e[2]}"
    for slug, p in page_files().items():
        text = p.read_text(encoding="utf-8")
        _, audit = split_audit(text)
        human = [l for l in audit if "｜人工" in l[:40]]
        if not human:
            continue
        for e in edges_in_text(slug, text):
            if any(f"{v} {f(e)}" in l for l in human for v in ("批准关系", "新增关系") for f in (fmt, plain)):
                out.add(e)
    return out


def edge_approval_errors(claims: list[dict]) -> list[str]:
    """新出现且未标候选的边，要有 Claim 支撑或人工批准记录；删掉的已批准边，要有人工记录。"""
    errs: list[str] = []
    supported = {e for c in claims for e in c["about_edges"]}
    supported |= {(b, t, a) for (a, t, b) in supported if t == "contrasts"}
    fmt = lambda e: f"[[{e[0]}]] `{e[1]}` [[{e[2]}]]"
    plain = lambda e: f"{e[0]} `{e[1]}` {e[2]}"
    for slug, p in page_files().items():
        rel = p.relative_to(ROOT).as_posix()
        head = subprocess.run(["git", "show", f"HEAD:{rel}"], capture_output=True, text=True, cwd=ROOT)
        cur = p.read_text(encoding="utf-8")
        if head.returncode == 0 and head.stdout == cur:
            continue
        old = edges_in_text(slug, split_audit(head.stdout)[0]) if head.returncode == 0 else {}
        old_audit = split_audit(head.stdout)[1] if head.returncode == 0 else []
        body, audit = split_audit(cur)
        new = edges_in_text(slug, body)
        human = [l for l in audit[len(old_audit):] if "｜人工" in l.split("｜", 2)[0] + "｜" + l.split("｜", 2)[1]]
        approved = lambda e, verbs: any(any(f"{v} {fmt(e)}" in l or f"{v} {plain(e)}" in l for v in verbs) for l in human)
        for e, cand in new.items():
            was = old.get(e)
            if cand or e in supported:
                continue
            if was is None and not approved(e, ("新增关系", "批准关系")):
                errs.append(f"{rel}：新边 {fmt(e)} 没有 Claim 支撑也没有人工批准——标「（候选）」或补一条「关于关系」指向它的 Claim")
            elif was is True and not approved(e, ("批准关系",)):
                errs.append(f"{rel}：候选边 {fmt(e)} 的标记被去掉，但没有人工批准记录")
        for e, cand in old.items():
            if e not in new and not cand and not approved(e, ("去掉关系",)):
                errs.append(f"{rel}：已批准的边 {fmt(e)} 被删除，没有人工记录")
    return errs


VERDICT_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\s*(确认|核对一致|修订|降级|退役|待定|长效|合并)")


def calibrate(as_of_review: bool = True) -> dict:
    """按等级统计复核结果：被改动（修订 + 降级 + 退役）与被削弱（降级 + 退役）的比例。规则见 wiki/_scoring.md「校准」。

    as_of_review=True（回溯）：只用复核日期之前的证据计算等级，避免"复核时才查到的证据"抬高复核前的等级。
    "长效""待定""合并"不算外部核实结论，不进分母。"""
    import claim_scoring as cs
    from collections import defaultdict
    rows = defaultdict(lambda: defaultdict(int))
    for c in load_claims():
        if "证据" not in c["fields"]:
            continue
        m = VERDICT_RE.match(c["fields"].get("复核", ""))
        if not m:
            continue
        rdate, verdict = m.group(1), m.group(2)
        verdict = "确认" if verdict == "核对一致" else verdict
        if verdict in ("长效", "待定", "合并"):
            continue
        items, _ = cs.parse_evidence(c["raw"])
        if as_of_review:
            items = [it for it in items if it["date"] < rdate]
        g, _ = cs.grade(items)
        cls = c["fields"].get("时效类别", "")
        for key in (("全部", g), (cls, g)):
            rows[key]["n"] += 1
            rows[key][verdict] += 1
    out = {}
    for (cls, g), r in rows.items():
        n = r["n"]
        changed = r["修订"] + r["降级"] + r["退役"]
        weakened = r["降级"] + r["退役"]
        out[(cls, g)] = dict(n=n, 确认=r["确认"], 修订=r["修订"], 降级=r["降级"], 退役=r["退役"],
                             改动率=round(changed / n, 3) if n else None, 削弱率=round(weakened / n, 3) if n else None)
    return out


def print_calibration(as_of_review: bool) -> None:
    res = calibrate(as_of_review)
    print("口径：" + ("回溯——只用复核日期之前的证据计算等级" if as_of_review else "当前等级（含复核时追加的证据，仅作对照）"))
    for cls in ("全部", "产品与服务", "实测经验", "理论与方法"):
        print(f"\n[{cls}]  等级 | 外部核实 n | 确认 | 修订 | 降级+退役 | 被改动率 | 被削弱率")
        for g in ("待验证", "可用", "已验证"):
            r = res.get((cls, g))
            if r:
                print(f"  {g} | {r['n']} | {r['确认']} | {r['修订']} | {r['降级'] + r['退役']} | {r['改动率']:.0%} | {r['削弱率']:.0%}")


def history(cid: str) -> list[dict]:
    """某条 Claim 的修改记录，供页面展示。"""
    _, audit = split_audit((CLAIM_DIR / f"{cid}.md").read_text(encoding="utf-8"))
    keys = ("time", "actor", "change", "grade_change", "reason", "hash")
    out = []
    for l in audit:
        parts = [p.strip() for p in l[2:].split("｜")]
        if len(parts) > 6:  # 理由里不会有全角竖线（写入时已替换），多出的段并回改动
            parts = parts[:2] + ["｜".join(parts[2:-3])] + parts[-3:]
        rec = dict(zip(keys, parts))
        rec["hash"] = rec.get("hash", "").removeprefix("校验 ")
        out.append(rec)
    return out


def score_all(write: bool, actor: str = "claims.py score", reason: str = "按 wiki/_scoring.md 重算派生字段") -> int:
    """已迁移（有「证据」字段）的 Claim：报告或写回派生字段与文件不一致的条目。"""
    import claim_scoring as cs
    n_mig = n_diff = 0
    for c in load_claims():
        if "证据" not in c["fields"]:
            continue
        n_mig += 1
        body, _ = split_audit(c["raw"])
        new, r = cs.apply_derived(body)
        if new != body:
            n_diff += 1
            if write:
                ok, msg = write_claim(c["id"], c["raw"], actor, reason)
                print(("写回 " if ok else "失败 ") + msg)
            else:
                print(f"{c['id']}：派生字段与计算结果不一致（{r['grade']} / {r['status']}）")
    print(f"已迁移 {n_mig} 条，其中派生字段需更新 {n_diff} 条" + ("（已写回）" if write else ""))
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "edit":
        # claims.py edit <ID> <草稿文件> --actor 谁 --reason 为什么
        import argparse
        ap = argparse.ArgumentParser(prog="claims.py edit")
        ap.add_argument("cmd"); ap.add_argument("cid"); ap.add_argument("draft")
        ap.add_argument("--actor", required=True); ap.add_argument("--reason", required=True)
        a = ap.parse_args()
        ok, msg = write_claim(a.cid, Path(a.draft).read_text(encoding="utf-8"), a.actor, a.reason)
        print(msg)
        if ok:
            write_index()
        sys.exit(0 if ok else 1)
    if len(sys.argv) > 1 and sys.argv[1] == "page-edit":
        # claims.py page-edit <slug> <草稿文件> --actor 谁 --reason 为什么 [--create concepts|methods|decisions]
        import argparse
        ap = argparse.ArgumentParser(prog="claims.py page-edit")
        ap.add_argument("cmd"); ap.add_argument("slug"); ap.add_argument("draft")
        ap.add_argument("--actor", required=True); ap.add_argument("--reason", required=True)
        ap.add_argument("--create", choices=PAGE_DIRS)
        a = ap.parse_args()
        ok, msg = write_page(a.slug, Path(a.draft).read_text(encoding="utf-8"), a.actor, a.reason, create_dir=a.create)
        print(msg)
        sys.exit(0 if ok else 1)
    if len(sys.argv) > 1 and sys.argv[1] == "edges":
        from collections import Counter
        sup = edge_support(); det = page_edges_detail()
        print("边", len(sup), dict(Counter(sup.values())), "候选", sum(det.values()))
        if "--list" in sys.argv:
            for e, v in sorted(sup.items(), key=lambda x: (x[1] != "无依据", x[0])):
                print(f"{v}\t{e[0]} `{e[1]}` {e[2]}" + ("\t候选" if det[e] else ""))
        if "--candidates" in sys.argv:
            # 候选边的演进（2026-12-25，_relations.md「候选边怎么演进」）：按标记日期从旧到新全部列出，不设条数上限；
            # 满 --due 天（默认 30）的到期复核，满 --retire 天（默认 90）仍无 Claim、无人批的拟退役；已有 Claim 支撑的标"可转正"。
            from datetime import date
            def arg(name, default):
                return int(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default
            due, ret = arg("--due", 30), arg("--retire", 90)
            today = date.today()
            # 首批存量候选边的分周计划（edge-candidates-plan.txt：边<TAB>计划复核日）：有计划日的按计划日到期，不等 30 天
            plan: dict[str, date] = {}
            pf_plan = Path(__file__).parent / "edge-candidates-plan.txt"
            if pf_plan.exists():
                for line in pf_plan.read_text(encoding="utf-8").splitlines():
                    if line.strip() and not line.startswith("#") and "\t" in line:
                        es, ds = line.split("\t")[:2]
                        try:
                            plan[es.strip()] = date.fromisoformat(ds.strip())
                        except ValueError:
                            pass
            rows = []
            for e, is_cand in det.items():
                if not is_cand:
                    continue
                marked = None
                p = page_files().get(e[0])
                if p:
                    _, audit = split_audit(p.read_text(encoding="utf-8"))
                    for line in audit:
                        if f"候选 {e[0]} `{e[1]}` {e[2]}" in line or f"候选 [[{e[0]}]] `{e[1]}` [[{e[2]}]]" in line:
                            marked = line[2:12]
                age = (today - date.fromisoformat(marked)).days if marked else None
                planned = plan.get(f"{e[0]} `{e[1]}` {e[2]}")
                if sup.get(e) != "无依据":
                    state = "可转正"
                elif age is not None and age >= ret:
                    state = "拟退役"
                elif planned is not None:
                    state = "到期复核" if today >= planned else f"计划 {planned.isoformat()}"
                else:
                    state = "到期复核" if age is not None and age >= due else "未到期"
                rows.append((planned.isoformat() if planned else (marked or "0000-00-00"), age, state, e))
            rows.sort()
            cnt = {}
            for _, _, st, _ in rows:
                cnt[st] = cnt.get(st, 0) + 1
            print(f"候选边 {len(rows)} 条 {cnt}（到期 ≥{due} 天，拟退役 ≥{ret} 天）")
            for marked, age, st, e in rows:
                print(f"{marked}\t{age if age is not None else '?'}天\t{st}\t{e[0]} `{e[1]}` {e[2]}")
        if "--unattached" in sys.argv:
            # 候选边 Claim（2026-12-25，/edge-claims）：「关于」≥2 个节点、没写「关于关系」、主节点与另一节点之间图上已有边。
            # 这类 Claim 很可能是在说明那条边，却被当成节点 Claim 归档，边因此空着。只列出，是否挂上由人判断。
            # 已人工判为「不挂」的候选记在 edge-claims-reviewed.txt（Claim ID<TAB>边），不再列出
            reviewed: set[tuple[str, str]] = set()
            rv = Path(__file__).parent / "edge-claims-reviewed.txt"
            if rv.exists():
                for line in rv.read_text(encoding="utf-8").splitlines():
                    if line.strip() and not line.startswith("#") and "\t" in line:
                        cid, edge_s = line.split("\t")[:2]
                        reviewed.add((cid.strip(), edge_s.strip()))
            rows = []
            for c in load_claims():
                if len(c["about"]) < 2 or c["about_edges"] or status_value(c) == "outdated":
                    continue
                a = c["about"][0]
                for b in c["about"][1:]:
                    for e in det:
                        if {e[0], e[2]} == {a, b} and (c["id"], f"{e[0]} `{e[1]}` {e[2]}") not in reviewed:
                            rows.append((c["id"], e, sup.get(e, "无依据"), c["statement"]))
            print(f"候选边 Claim {len(rows)} 条（涉及 {len({r[0] for r in rows})} 条 Claim、{len({r[1] for r in rows})} 条边）")
            for cid, e, v, st in sorted(rows, key=lambda r: (r[2] != "无依据", r[0])):
                print(f"{cid}\t{e[0]} `{e[1]}` {e[2]}\t边{v}\t{st[:90]}")
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "calibrate":
        # claims.py calibrate [--current]：默认回溯口径；--current 用当前等级作对照
        print_calibration(as_of_review="--current" not in sys.argv)
        sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "reconcile":
        sys.exit(reconcile("--write" in sys.argv))
    if len(sys.argv) > 1 and sys.argv[1] == "score":
        sys.exit(score_all("--write" in sys.argv))
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "check":
        sys.exit(check())
    if cmd == "index":
        print(f"更新了 {write_index()} 个页面的 Claims 索引")
        sys.exit(check())
    if cmd == "assign":
        assign()
        print(f"更新了 {write_index()} 个页面的 Claims 索引")
        sys.exit(check())
    if cmd == "next" and len(sys.argv) > 2:
        used = {c["id"] for c in load_claims() if c["id"]} | ids_in_head() | retired_ids()
        print(next_id(sys.argv[2], used))
        sys.exit(0)
    print(__doc__)
    sys.exit(2)
