#!/usr/bin/env python3
"""把一个节点并入另一个节点（同义词合并，规则见 wiki/_relations.md「约束与校验」）。

    python3 wiki/scripts/merge-nodes.py <保留的 slug> <并掉的 slug> --actor "人工（…）" --reason "…" [--skip-edge 类型:目标] [--apply]

不带 --apply 只把草稿写到 /tmp/merge-<slug>/ 并打印改动摘要，核对后再加 --apply 写入。写入全部经
claims.write_page / claims.write_claim，结构改动照常留修改记录。做的事：

1. 保留节点：补上并掉节点的标题与别名；迁入它有、保留节点没有的章节（适用条件、步骤、决策点等）；
   迁入它的关联行（指向保留节点自己的、完全重复的跳过）、来源、实践记录；去掉保留节点指向它的关联；
   在「冲突与演进」（没有就「实践记录」，再没有就新建「冲突与演进」）记一行合并说明。摘要不自动合并，核对草稿时手工补。
2. 其他节点：指向并掉节点的关联与链接改指保留节点，改完重复的关联行去掉。
3. Claim：「关于」「关于关系」和正文里的链接改指保留节点，关于关系变成自环的去掉。
4. wiki 里其他文件（index、学习路径、题库、报告）：链接改指；同一文件里已有保留节点的列表项，就删掉并掉节点那一行。
5. 进 git 的文章：相对路径链接 wiki/<目录>/<并掉>.md 改指保留节点。
6. 删掉并掉节点的文件，登记 retired-pages.txt。
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import claims as C  # noqa: E402

ROOT, WIKI = C.ROOT, C.WIKI
ARTICLE_DIRS = ["Notes", "Azure", "paper", "book", "product"]
NO_MOVE = {"摘要", "Claims", "关联概念", "关联方法", "来源", "来源日记", "冲突与演进", "实践记录"}
PLACEHOLDER = re.compile(r"^(<!--.*-->|（暂无.*）)\s*$")


def sections(body: str) -> list[tuple[str, str]]:
    """把正文切成 [(标题, 文本)]；第一段（frontmatter 与一级标题）的标题记为空串。"""
    out, name, buf = [], "", []
    for line in body.split("\n"):
        if line.startswith("## "):
            out.append((name, "\n".join(buf)))
            name, buf = line[3:].strip(), [line]
        else:
            buf.append(line)
    out.append((name, "\n".join(buf)))
    return out


def join(secs: list[tuple[str, str]]) -> str:
    return "\n".join(t.rstrip("\n") + "\n" for _, t in secs).rstrip("\n") + "\n"


def bullets(text: str) -> list[str]:
    return [l for l in text.split("\n")[1:] if l.strip() and not PLACEHOLDER.match(l.strip())]


def retarget_links(text: str, drop: str, keep: str) -> str:
    return re.sub(r"\[\[" + re.escape(drop) + r"(?=[\]|#])", "[[" + keep, text)


def dedupe_lines(text: str) -> str:
    """同一节里完全相同的关联行、frontmatter 里重复的列表项只留第一条。"""
    out, seen, sec = [], set(), None
    for line in text.split("\n"):
        if line.startswith("## ") or line == "---":
            sec, seen = line, set()
        m = C.RE_PAGE_EDGE.match(line)
        key = (sec, m.group(1).strip(), m.group(2)) if m else (sec, line) if re.match(r'^\s+- "\[\[', line) else None
        if key is not None:
            if key in seen:
                continue
            seen.add(key)
        out.append(line)
    return "\n".join(out)


def add_aliases(body: str, names: list[str]) -> str:
    fm_end = body.find("\n---", 4)
    fm = body[:fm_end]
    have = {re.sub(r"\W+", "", x.lower()) for x in re.findall(r'^\s+- "(.*)"$', fm, re.M)}
    title = re.search(r'(?m)^title:\s*"?(.*?)"?\s*$', fm)
    have.add(re.sub(r"\W+", "", (title.group(1) if title else "").lower()))
    new = [n for n in dict.fromkeys(names) if re.sub(r"\W+", "", n.lower()) not in have]
    if not new:
        return body
    lines = "".join(f'  - "{n}"\n' for n in new)
    if re.search(r"(?m)^aliases:\s*$", fm):
        m = re.search(r"(?m)^aliases:\s*\n((?:\s+- .*\n)*)", body)
        return body[:m.end()] + lines + body[m.end():]
    return body[:fm_end] + "\naliases:\n" + lines.rstrip("\n") + body[fm_end:]


def merged_keep(keep: str, drop: str, skip: set[tuple[str, str]] = frozenset()) -> str:
    kpath, dpath = C.page_path(keep), C.page_path(drop)
    kbody, _ = C.split_audit(kpath.read_text(encoding="utf-8"))
    dbody, _ = C.split_audit(dpath.read_text(encoding="utf-8"))
    dfm = dbody[: dbody.find("\n---", 4)]
    dtitle = re.search(r'(?m)^title:\s*"?(.*?)"?\s*$', dfm).group(1)
    dalias = re.findall(r'^\s+- "(.*)"$', dfm.split("aliases:", 1)[1], re.M) if "aliases:" in dfm else []
    dalias = [a for a in dalias if "[[" not in a]
    # 别名块之后的列表项不属于别名：只取紧跟 aliases: 的那一串
    if "aliases:" in dfm:
        block = re.search(r"(?m)^aliases:\s*\n((?:\s+- .*\n)*)", dfm + "\n")
        dalias = re.findall(r'^\s+- "?(.*?)"?$', block.group(1), re.M) if block else []
    kbody = add_aliases(kbody, [dtitle] + dalias)
    # 保留节点自己 frontmatter 里指向并掉节点的列表项去掉，正文里的链接改指自己
    kbody = re.sub(r'(?m)^\s+- "\[\[' + re.escape(drop) + r'\]\]"\n', "", kbody)
    ks, ds = sections(kbody), dict(sections(dbody))
    knames = [n for n, _ in ks]
    kind = {"concepts": "概念", "methods": "方法", "decisions": "决策"}[dpath.parent.name]

    # 关联行：保留节点里指向并掉节点的去掉；并掉节点的关联迁入同名一节（没有就迁入关联概念）
    def own_edges(text):
        return [l for l in text.split("\n") if C.RE_PAGE_EDGE.match(l)]
    have = {(C.RE_PAGE_EDGE.match(l).group(1).strip(), C.RE_PAGE_EDGE.match(l).group(2))
            for n, t in ks if n in ("关联概念", "关联方法") for l in own_edges(t)}
    new_ks = []
    for n, t in ks:
        if n in ("关联概念", "关联方法"):
            t = "\n".join(l for l in t.split("\n")
                          if not (C.RE_PAGE_EDGE.match(l) and C.RE_PAGE_EDGE.match(l).group(1).strip() == drop))
        new_ks.append((n, t))
    ks = new_ks
    for sec in ("关联概念", "关联方法"):
        add = []
        for l in own_edges(ds.get(sec, "")):
            m = C.RE_PAGE_EDGE.match(l)
            tgt, typ = m.group(1).strip(), m.group(2)
            if tgt == keep or (tgt, typ) in have or (typ, tgt) in skip:
                continue
            have.add((tgt, typ))
            add.append(l)
        if add:
            target = sec if sec in knames else "关联概念"
            if target not in [n for n, _ in ks]:
                ks.append((target, f"## {target}\n"))
            ks = [(n, (t.rstrip("\n") + "\n" + "\n".join(add) + "\n") if n == target else t) for n, t in ks]

    # 迁入保留节点没有的章节，放在 Claims 之前
    moved = [(n, t) for n, t in sections(dbody)[1:] if n not in NO_MOVE and n not in knames]
    if moved:
        i = [n for n, _ in ks].index("Claims") if "Claims" in [n for n, _ in ks] else len(ks)
        ks = ks[:i] + moved + ks[i:]

    # 来源与实践记录：迁入要点
    src_name = next((n for n in ("来源", "来源日记") if n in [x for x, _ in ks]), None)
    src_add = bullets(ds.get("来源", "")) + bullets(ds.get("来源日记", ""))
    if src_add:
        if src_name is None:
            src_name = "来源"
            ks.append(("来源", "## 来源\n"))
        cur = dict(ks)[src_name]
        cur_links = {m.group(1) for m in C.RE_WIKILINK.finditer(cur)}
        add = [l for l in src_add
               if not ((m := C.RE_WIKILINK.search(l)) and m.group(1) in cur_links) and l.strip() not in cur]
        ks = [(n, (t.rstrip("\n") + "\n" + "\n".join(add) + "\n") if n == src_name and add else t) for n, t in ks]
    prac = bullets(ds.get("实践记录", ""))
    note = f"- {date.today().isoformat()}：同义词合并——原{kind}节点 {dtitle}（{drop}）讲的是同一件事，并入本节点：别名、章节、Claim 与关联一并迁入"
    if prac:
        if "实践记录" not in [n for n, _ in ks]:
            i = [n for n, _ in ks].index("关联概念") if "关联概念" in [n for n, _ in ks] else len(ks)
            ks = ks[:i] + [("实践记录", "## 实践记录\n")] + ks[i:]
        cur = dict(ks)["实践记录"]
        prac = [l for l in prac if l.strip() not in cur]
        if prac:
            ks = [(n, (t.rstrip("\n") + "\n\n" + "\n".join(prac) + "\n") if n == "实践记录" else t) for n, t in ks]
    names = [n for n, _ in ks]
    log = "冲突与演进" if "冲突与演进" in names else "实践记录" if "实践记录" in names else None
    if log is None:
        i = names.index("关联概念") if "关联概念" in names else len(ks)
        ks = ks[:i] + [("冲突与演进", "## 冲突与演进\n")] + ks[i:]
        log = "冲突与演进"
    history = [f"{l}（原 {drop}）" for l in bullets(ds.get("冲突与演进", "")) if l.startswith("- ")]
    add = [l for l in history + [note] if l not in dict(ks)[log]]
    if add:
        ks = [(n, (t.rstrip("\n") + "\n" + "\n".join(add) + "\n") if n == log else t) for n, t in ks]
    body = retarget_links(join(ks), drop, keep)
    return dedupe_lines(body)


def claim_draft(text: str, drop: str, keep: str, skip: set[tuple[str, str]] = frozenset()) -> str:
    body, audit = C.split_audit(text)
    out = []
    in_evidence = False
    for line in body.split("\n"):
        m = C.RE_FIELD.match(line)
        if m:
            in_evidence = m.group(1) == "证据"
        elif in_evidence and line.startswith("  - ") and re.search(r"\[\[" + re.escape(drop) + r"[\]|#]", line):
            # 证据项只能追加或标失效：旧的一条在说明里标失效，再追加一条出处改指保留节点的
            parts = line.split("｜")
            if len(parts) >= 4 and not parts[4:5] == [""] and len(parts) > 4 and parts[4].startswith("失效："):
                out.append(line)
                continue
            while len(parts) < 5:
                parts.append("")
            old = parts[:4] + [f"失效：出处节点 {drop} 已并入 {keep}，见下一条" + (f"（原说明：{parts[4]}）" if parts[4] else "")]
            out.append("｜".join(old))
            out.append(retarget_links(line, drop, keep))
            continue
        if m and m.group(1) == "关于":
            items = [x.strip() for x in m.group(2).split("、") if x.strip()]
            items = [f"[[{keep}]]" if x == f"[[{drop}]]" else x for x in items]
            line = "- **关于**：" + "、".join(dict.fromkeys(items))
        elif m and m.group(1) == "关于关系":
            parts = [p.strip() for p in m.group(2).split("；") if p.strip()]
            fixed = []
            for p in parts:
                e = C.RE_EDGE_ITEM.search(p)
                if e:
                    a, t, b = [keep if x == drop else x for x in (e.group(1), e.group(2), e.group(3))]
                    if a == b:
                        continue
                    if e.group(1) == drop and a == keep and (t, b) in skip:  # 跳过不迁的边，Claim 也不再指向它
                        continue
                    p = f"[[{a}]] `{t}` [[{b}]]"
                fixed.append(p)
            line = "- **关于关系**：" + "；".join(dict.fromkeys(fixed)) if fixed else None
        if line is not None:
            out.append(retarget_links(line, drop, keep))
    return "\n".join(out) + (f"\n\n{C.AUDIT_HEADING}\n\n" + "\n".join(audit) if audit else "")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("keep")
    ap.add_argument("drop")
    ap.add_argument("--actor", required=True)
    ap.add_argument("--reason", required=True)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--skip-edge", action="append", default=[], metavar="类型:目标",
                    help="并掉节点的这条关联不迁入（例如判定为错边），可多次给出")
    a = ap.parse_args()
    keep, drop = a.keep, a.drop
    kpath, dpath = C.page_path(keep), C.page_path(drop)
    if kpath is None or dpath is None:
        print("保留或并掉的节点不存在")
        return 1
    tmp = Path(f"/tmp/merge-{drop}")
    tmp.mkdir(exist_ok=True)
    plan: list[tuple[str, str, str]] = []  # (种类, 名字, 草稿)

    skip = {tuple(x.split(":", 1)) for x in a.skip_edge}
    plan.append(("node", keep, merged_keep(keep, drop, skip)))
    link = re.compile(r"\[\[" + re.escape(drop) + r"[\]|#]")
    for slug, p in sorted(C.page_files().items()):
        if slug in (keep, drop):
            continue
        body, audit = C.split_audit(p.read_text(encoding="utf-8"))
        if link.search(body):
            new = dedupe_lines(retarget_links(body, drop, keep))
            plan.append(("node", slug, new + (f"\n\n{C.AUDIT_HEADING}\n\n" + "\n".join(audit) if audit else "")))
    for c in C.load_claims():
        text = c["file"].read_text(encoding="utf-8")
        if link.search(C.split_audit(text)[0]):
            plan.append(("claim", c["id"], claim_draft(text, drop, keep, skip)))
    node_dirs = {"concepts", "methods", "decisions", "claims"}
    for p in sorted(WIKI.rglob("*.md")):
        rel = p.relative_to(WIKI).parts
        if rel[0] in node_dirs or rel[0] in ("visualizer", ".obsidian") or p.name.startswith("_template"):
            continue
        text = p.read_text(encoding="utf-8")
        if not link.search(text):
            continue
        lines = text.split("\n")
        has_keep = any(re.match(r"^\s*- \[\[" + re.escape(keep) + r"[\]|]", l) for l in lines)
        lines = [l for l in lines if not (has_keep and re.match(r"^\s*- \[\[" + re.escape(drop) + r"[\]|]", l))]
        plan.append(("file", str(p.relative_to(ROOT)), retarget_links("\n".join(lines), drop, keep)))
    krel = kpath.relative_to(WIKI).as_posix()
    drel = dpath.relative_to(WIKI).as_posix()
    for d in ARTICLE_DIRS + ["ARTICLES.md", "README.md"]:
        base = ROOT / d
        for p in ([base] if base.is_file() else base.rglob("*.md")) if base.exists() else []:
            text = p.read_text(encoding="utf-8")
            if f"wiki/{drel}" in text:
                plan.append(("file", str(p.relative_to(ROOT)), text.replace(f"wiki/{drel}", f"wiki/{krel}")))

    for kind, name, draft in plan:
        out = tmp / (name.replace("/", "__") + ".md")
        out.write_text(draft, encoding="utf-8")
        print(f"{kind:5} {name}  → 草稿 {out}")
    if not a.apply:
        print(f"\n草稿在 {tmp}/，核对后加 --apply 写入；之后会删除 {dpath.relative_to(ROOT)} 并登记 retired-pages.txt")
        return 0

    for kind, name, draft in plan:
        if kind == "node":
            ok, msg = C.write_page(name, draft, a.actor, a.reason)
        elif kind == "claim":
            ok, msg = C.write_claim(name, draft, a.actor, a.reason)
        else:
            (ROOT / name).write_text(draft, encoding="utf-8")
            ok, msg = True, f"{name}：链接改指 {keep}"
        print(("✓ " if ok else "✗ ") + msg)
        if not ok:
            return 1
    subprocess.run(["git", "-C", str(ROOT), "rm", "-qf", str(dpath.relative_to(ROOT))], check=True)
    with C.RETIRED_PAGES_FILE.open("a", encoding="utf-8") as f:
        f.write(f"{drop}\t{keep}\t{date.today().isoformat()}\t{a.reason.replace(chr(9), ' ')}\n")
    C.write_index()
    print(f"已删除 {dpath.relative_to(ROOT)}，登记 retired-pages.txt；运行 claims.py check 核对")
    return 0


if __name__ == "__main__":
    sys.exit(main())
