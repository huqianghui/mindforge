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
    - **置信度**：0.85
    - **状态**：active
    - **限定**：[[rag-architecture-comparison-c03]] — 一句话说明

    > 证据

规则：
- ID = 文件名 = `<最初所属页面>-c<两位以上数字>`；分配后永不修改，不复用；退役改状态，不删文件。
- 「关于」列出这条 Claim 所关于的概念 / 方法 / 决策页，至少一个；第一个是主页面（统计、图谱里归它）。
- 「关于关系」：Claim 在说明某条页面之间的关联（边）时，写明是哪条边；边必须已在 source 页的关联里声明，两端都要在「关于」里。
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
        body = c["raw"]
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
        conf = c["fields"].get("置信度", "")
        conf = re.match(r"\s*([0-9.]+)", conf).group(1) if re.match(r"\s*([0-9.]+)", conf) else conf
        return f"- [[{c['id']}]] {c['statement']}（{conf} · {status_value(c)}）"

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
    retired = retired_ids()
    for rid in sorted(retired & set(by_id)):
        errors.append(f"{rid}：已列入 retired-claim-ids.txt，却仍有文件")
    for c in claims:
        for r in c["relations"]:
            if r["target"] in retired:
                errors.append(f"{c['file'].name}：关系指向已删除的 Claim {r['target']}（改指它并入的那条）")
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


if __name__ == "__main__":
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
