#!/usr/bin/env python3
"""按 wiki/_relations.md「关系类型一览」生成正式的本体文件 wiki/ontology.ttl（只含结构层的类与关系，不含实例）。

规则只有一个来源：关系类型、中文名、判断标准、逻辑性质都从那张表读；本文件不手改。
逻辑性质三个取值：可传递 → owl:TransitiveProperty；对称 → owl:SymmetricProperty；无 → 只是 owl:ObjectProperty。

用法：
    python3 wiki/scripts/ontology.py          # 重新生成 wiki/ontology.ttl
    python3 wiki/scripts/ontology.py --check  # 只检查，不一致时退出码 1（claims.py check 也会调用 errors()）
"""
import re
import sys
from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent
TABLE = WIKI / "_relations.md"
OUT = WIKI / "ontology.ttl"
PROPS = {"可传递": "owl:TransitiveProperty", "对称": "owl:SymmetricProperty", "无": None}
ROW = re.compile(r"^\| `([a-z-]+)` \|")


def camel(t: str) -> str:
    a, *b = t.split("-")
    return a + "".join(x.capitalize() for x in b)


def read_table() -> tuple[list[dict], list[str]]:
    """返回（关系列表，表格本身的错误）。"""
    rows, errs, header = [], [], None
    in_sec = False
    for line in TABLE.read_text(encoding="utf-8").split("\n"):
        if line.startswith("## "):
            in_sec = line.strip() == "## 关系类型一览"
            continue
        if not in_sec or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = cells
            if "逻辑性质" not in header:
                errs.append("_relations.md「关系类型一览」缺「逻辑性质」列")
                return rows, errs
            continue
        if not ROW.match(line):
            continue
        if len(cells) != len(header):
            errs.append(f"_relations.md：`{cells[0]}` 这一行有 {len(cells)} 列，表头是 {len(header)} 列")
            continue
        r = dict(zip(header, cells))
        t = r["类型"].strip("`")
        prop = r["逻辑性质"]
        if prop not in PROPS:
            errs.append(f"_relations.md：`{t}` 的逻辑性质写的是「{prop or '（空）'}」，只能是 可传递 / 对称 / 无")
        rows.append({"type": t, "zh": r["中文"], "meaning": r["含义"], "test": r["判断标准"], "prop": prop})
    if not rows:
        errs.append("_relations.md「关系类型一览」里没有读到关系")
    return rows, errs


def lit(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(rows: list[dict]) -> str:
    out = [
        "# 由 wiki/scripts/ontology.py 按 wiki/_relations.md 生成，勿手改",
        "@prefix mf: <https://huqianghui.github.io/mindforge/ontology#> .",
        "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
        "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
        "",
        'mf: a owl:Ontology ;',
        '    rdfs:label "Mindforge 知识本体（结构层）"@zh ;',
        '    rdfs:comment "三类节点与它们之间的关系类型；Claim 与证据项的字段见 wiki/_scoring.md"@zh .',
        "",
        'mf:Node a owl:Class ; rdfs:label "节点"@zh .',
    ]
    for c, zh in (("Concept", "概念"), ("Method", "方法"), ("Decision", "决策")):
        out.append(f'mf:{c} a owl:Class ; rdfs:subClassOf mf:Node ; rdfs:label "{zh}"@zh .')
    out += [
        "mf:Concept owl:disjointWith mf:Method , mf:Decision .",
        "mf:Method owl:disjointWith mf:Decision .",
        "",
        'mf:relatedTo a owl:ObjectProperty ; rdfs:label "关联"@zh ; rdfs:domain mf:Node ; rdfs:range mf:Node .',
        "",
    ]
    for r in rows:
        types = ["owl:ObjectProperty"] + ([PROPS[r["prop"]]] if PROPS.get(r["prop"]) else [])
        out += [
            f"mf:{camel(r['type'])} a {' , '.join(types)} ;",
            f"    rdfs:label {lit(r['zh'])}@zh , {lit(r['type'])}@en ;",
            f"    rdfs:comment {lit('含义：' + r['meaning'] + '。判断标准：' + r['test'] + '。逻辑性质：' + r['prop'])}@zh ;",
            "    rdfs:subPropertyOf mf:relatedTo ;",
            "    rdfs:domain mf:Node ; rdfs:range mf:Node .",
            "",
        ]
    return "\n".join(out).rstrip() + "\n"


def errors(used_types: set[str] | None = None) -> list[str]:
    """表格错误、节点里用了表外的关系类型、ontology.ttl 与表不一致。"""
    rows, errs = read_table()
    if errs:
        return errs
    known = {r["type"] for r in rows}
    for t in sorted((used_types or set()) - known):
        errs.append(f"关系类型 `{t}` 不在 wiki/_relations.md「关系类型一览」里——新增类型要先在表里写明判断标准与逻辑性质")
    want = render(rows)
    if not OUT.exists():
        errs.append("wiki/ontology.ttl 不存在，运行 python3 wiki/scripts/ontology.py 生成")
    elif OUT.read_text(encoding="utf-8") != want:
        errs.append("wiki/ontology.ttl 与 _relations.md 不一致，运行 python3 wiki/scripts/ontology.py 重新生成")
    return errs


def main() -> int:
    rows, errs = read_table()
    if "--check" in sys.argv:
        errs = errors()
        for e in errs:
            print(e)
        return 1 if errs else 0
    if errs:
        for e in errs:
            print(e)
        return 1
    OUT.write_text(render(rows), encoding="utf-8")
    print(f"已生成 {OUT.relative_to(WIKI.parent)}：{len(rows)} 种关系，"
          + "、".join(f"{r['type']}（{r['prop']}）" for r in rows if r["prop"] != "无"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
