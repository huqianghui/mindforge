#!/usr/bin/env python3
"""同义词候选：找出可能在讲同一个术语的两个节点（规则见 wiki/_relations.md「约束与校验」）。

每个节点的名字 = slug + 标题（括号里的别称拆开）+ frontmatter aliases，归一化后比较：
  - 同名：同一个名字落在两个节点上——要么合并，要么把名字从其中一个节点拿掉；
  - 近名：两个名字高度相似（相似度 ≥ 0.85，且都不短于 4 个字符）。
已裁决「不是同义词」的对子记在 wiki/scripts/synonym-decisions.txt，之后不再列出。

用法：python3 wiki/scripts/synonyms.py [--json]
"""
from __future__ import annotations

import json
import re
import sys
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / "wiki"
DECISIONS = WIKI / "scripts" / "synonym-decisions.txt"
MIN_LEN, NEAR = 4, 0.85


def norm(s: str) -> str:
    s = s.lower().replace("_", "-")
    return re.sub(r"[\s\-·/:：,，.。'\"“”()（）]+", "", s)


def frontmatter(text: str) -> str:
    if not text.startswith("---\n"):
        return ""
    end = text.find("\n---", 4)
    return text[4:end] if end != -1 else ""


def yaml_list(fm: str, key: str) -> list[str]:
    m = re.search(rf"(?m)^{key}:\s*(\[.*\])?\s*$", fm)
    if not m:
        return []
    if m.group(1):
        return [x.strip().strip("\"'") for x in m.group(1)[1:-1].split(",") if x.strip()]
    out = []
    for line in fm[m.end():].split("\n")[1:]:
        mm = re.match(r"\s+-\s+(.+)", line)
        if not mm:
            break
        out.append(mm.group(1).strip().strip("\"'"))
    return out


def names_of(path: Path) -> tuple[str, dict[str, str]]:
    """返回 (标题, {归一化名字: 原名字})"""
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    m = re.search(r'(?m)^title:\s*"?(.*?)"?\s*$', fm)
    title = m.group(1) if m else path.stem
    raw = [path.stem, title] + yaml_list(fm, "aliases")
    # 标题里的括号别称：「话轮转换（Turn-Taking）」拆成两个名字；括号里用 / 分隔的再拆
    for t in [title]:
        for inner in re.findall(r"[（(]([^）)]+)[）)]", t):
            raw += [x.strip() for x in re.split(r"[/／、,，]", inner) if x.strip()]
        raw.append(re.sub(r"[（(][^）)]*[）)]", "", t).strip())
    out = {}
    for r in raw:
        n = norm(r)
        if n:
            out.setdefault(n, r)
    return title, out


def decided() -> set[frozenset]:
    if not DECISIONS.exists():
        return set()
    out = set()
    for line in DECISIONS.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            a, b = [x.strip() for x in line.split("|")[0].split()[:2]]
            out.add(frozenset((a, b)))
    return out


def candidates() -> list[dict]:
    nodes = {}
    for d in ("concepts", "methods", "decisions"):
        for p in sorted((WIKI / d).glob("*.md")):
            if not p.name.startswith("_"):
                nodes[p.stem] = (d[:-1], *names_of(p))
    skip = decided()
    out = []
    for a, b in combinations(sorted(nodes), 2):
        if frozenset((a, b)) in skip:
            continue
        (ta, titlea, na), (tb, titleb, nb) = nodes[a], nodes[b]
        same = sorted(set(na) & set(nb))
        if same:
            out.append({"kind": "同名", "a": a, "b": b, "a_title": titlea, "b_title": titleb,
                        "a_type": ta, "b_type": tb, "why": "、".join(na[s] for s in same)})
            continue
        best = (0.0, "", "")
        for x in na:
            for y in nb:
                if min(len(x), len(y)) < MIN_LEN:
                    continue
                r = SequenceMatcher(None, x, y).ratio()
                if r > best[0]:
                    best = (r, na[x], nb[y])
        if best[0] >= NEAR:
            out.append({"kind": "近名", "a": a, "b": b, "a_title": titlea, "b_title": titleb,
                        "a_type": ta, "b_type": tb, "why": f"{best[1]} ≈ {best[2]}（{best[0]:.2f}）"})
    return out


def main() -> int:
    cs = candidates()
    if "--json" in sys.argv:
        print(json.dumps(cs, ensure_ascii=False, indent=2))
        return 0
    for kind in ("同名", "近名"):
        group = [c for c in cs if c["kind"] == kind]
        print(f"== {kind} {len(group)} 对")
        for c in group:
            print(f"- {c['a']}（{c['a_type']}，{c['a_title']}） ↔ {c['b']}（{c['b_type']}，{c['b_title']}）：{c['why']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
