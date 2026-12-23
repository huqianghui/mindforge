#!/usr/bin/env python3
"""按规则生成两个标准文件：wiki/ontology.ttl（OWL 本体）与 wiki/shapes.ttl（SHACL 形状）。不手改，只改规则源头。

规则源头：
- 关系类型、中文名、判断标准、逻辑性质：wiki/_relations.md「关系类型一览」
- 层级关系、方向禁令：wiki/scripts/claims.py 的 HIERARCHY_TYPES、DECISION_NOT_SOURCE
- 等级、状态、时效类别、证据类型与立场：wiki/scripts/claim_scoring.py（规则见 wiki/_scoring.md）
- Claim 之间的四种关系：wiki/scripts/claims.py 的 RELATION_TYPES

逻辑性质三个取值：可传递 → owl:TransitiveProperty；对称 → owl:SymmetricProperty；无 → 只是 owl:ObjectProperty。

两个文件的分工：ontology.ttl 讲"有哪些类和关系、关系有什么逻辑性质"，给推理机用（开放世界：没写的不等于不存在）；
shapes.ttl 讲"数据必须长什么样"，给 SHACL 引擎做校验（封闭世界：缺了就报违反）。

用法（只依赖标准库）：
    python3 wiki/scripts/ontology.py          # 重新生成两个文件
    python3 wiki/scripts/ontology.py --check  # 只检查，不一致时退出码 1（claims.py check 也会调用 errors()）
真正用 SHACL 引擎跑全库校验见 wiki/scripts/rdf_check.py（需要 rdflib、pyshacl）。
"""
import re
import sys
from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
TABLE = WIKI / "_relations.md"
OUT = WIKI / "ontology.ttl"
SHAPES = WIKI / "shapes.ttl"
PROPS = {"可传递": "owl:TransitiveProperty", "对称": "owl:SymmetricProperty", "无": None}
ROW = re.compile(r"^\| `([a-z-]+)` \|")
NS = "https://huqianghui.github.io/mindforge/ontology#"
CLAIM_REL = {"支持": "supports", "反驳": "contradicts", "限定": "qualifies", "取代": "supersedes"}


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
        "# 由 wiki/scripts/ontology.py 按 wiki/_relations.md 与 wiki/_scoring.md 生成，勿手改",
        f"@prefix mf: <{NS}> .",
        "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
        "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
        "",
        'mf: a owl:Ontology ;',
        '    rdfs:label "Mindforge 知识本体"@zh ;',
        '    rdfs:comment "结构层（三类节点与关系类型）与论断层（Claim、证据项）；校验规则见同目录 shapes.ttl"@zh .',
        "",
        "# ---- 结构层：类",
        'mf:Node a owl:Class ; rdfs:label "节点"@zh .',
    ]
    for c, zh in (("Concept", "概念"), ("Method", "方法"), ("Decision", "决策")):
        out.append(f'mf:{c} a owl:Class ; rdfs:subClassOf mf:Node ; rdfs:label "{zh}"@zh .')
    out += [
        "mf:Concept owl:disjointWith mf:Method , mf:Decision .",
        "mf:Method owl:disjointWith mf:Decision .",
        'mf:title a owl:DatatypeProperty ; rdfs:label "标题"@zh ; rdfs:domain mf:Node .',
        'mf:alias a owl:DatatypeProperty ; rdfs:label "别名"@zh ; rdfs:domain mf:Node .',
        "",
        "# ---- 结构层：关系（逻辑性质来自 _relations.md 的逻辑性质列）",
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
    out += [
        "# ---- 边：三元组本身没有身份，要挂 Claim 就把边做成对象",
        'mf:Edge a owl:Class ; rdfs:label "边"@zh .',
        'mf:edgeSource a owl:ObjectProperty ; rdfs:domain mf:Edge ; rdfs:range mf:Node .',
        'mf:edgeTarget a owl:ObjectProperty ; rdfs:domain mf:Edge ; rdfs:range mf:Node .',
        'mf:relType a owl:DatatypeProperty ; rdfs:domain mf:Edge .',
        'mf:description a owl:DatatypeProperty ; rdfs:domain mf:Edge .',
        'mf:candidate a owl:DatatypeProperty ; rdfs:domain mf:Edge .',
        'mf:support a owl:DatatypeProperty ; rdfs:label "依据"@zh ; rdfs:domain mf:Edge .',
        'mf:reviewed a owl:DatatypeProperty ; rdfs:label "审过"@zh ; rdfs:domain mf:Edge .',
        "",
        "# ---- 论断层：Claim 与证据项（字段规则见 wiki/_scoring.md）",
        'mf:Claim a owl:Class ; rdfs:label "论断"@zh .',
        'mf:EvidenceItem a owl:Class ; rdfs:label "证据项"@zh .',
        'mf:about a owl:ObjectProperty ; rdfs:label "关于"@zh ; rdfs:domain mf:Claim ; rdfs:range mf:Node .',
        'mf:aboutEdge a owl:ObjectProperty ; rdfs:label "关于关系"@zh ; rdfs:domain mf:Claim ; rdfs:range mf:Edge .',
        'mf:hasEvidence a owl:ObjectProperty ; rdfs:label "证据"@zh ; rdfs:domain mf:Claim ; rdfs:range mf:EvidenceItem .',
    ]
    for zh, en in CLAIM_REL.items():
        out.append(f'mf:{en} a owl:ObjectProperty ; rdfs:label "{zh}"@zh ; rdfs:domain mf:Claim ; rdfs:range mf:Claim .')
    for p, d, zh in (("statement", "Claim", "论断原文"), ("grade", "Claim", "等级"), ("confidence", "Claim", "置信度"),
                     ("status", "Claim", "状态"), ("timeClass", "Claim", "时效类别"), ("firstSeen", "Claim", "首次出现"),
                     ("lastVerified", "Claim", "最近核实"), ("sourceText", "Claim", "来源"),
                     ("kind", "EvidenceItem", "证据类型"), ("stance", "EvidenceItem", "立场"), ("date", "EvidenceItem", "日期"),
                     ("origin", "EvidenceItem", "出处"), ("note", "EvidenceItem", "说明")):
        out.append(f'mf:{p} a owl:DatatypeProperty ; rdfs:label "{zh}"@zh ; rdfs:domain mf:{d} .')
    return "\n".join(out).rstrip() + "\n"


def _sparql(msg: str, select: str) -> list[str]:
    body = "\n".join("            " + x for x in select.strip().split("\n"))
    return ["    sh:sparql [", f"        sh:message {lit(msg)} ;", '        sh:select """',
            f"            PREFIX mf: <{NS}>", body, '            """ ] ;']


def render_shapes(rows: list[dict]) -> str:
    import claim_scoring as cs
    from claims import DECISION_NOT_SOURCE, HIERARCHY_TYPES
    rel = [f"mf:{camel(r['type'])}" for r in rows]
    directed = [f"mf:{camel(r['type'])}" for r in rows if r["prop"] != "对称"]
    enum = lambda xs: "( " + " ".join(lit(x) for x in xs) + " )"
    out = [
        "# 由 wiki/scripts/ontology.py 生成，勿手改。形状 = 目标（管哪些节点）+ 约束（它们必须满足什么）",
        "@prefix sh: <http://www.w3.org/ns/shacl#> .",
        f"@prefix mf: <{NS}> .",
        "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
        "",
        "# ---- 节点",
        "mf:NodeShape a sh:NodeShape ;",
        "    sh:targetClass mf:Concept , mf:Method , mf:Decision ;",
        '    sh:property [ sh:path mf:title ; sh:minCount 1 ; sh:maxCount 1 ; sh:message "节点要有且只有一个标题" ] .',
        "",
        "# ---- 边：端点存在、不写镜像、层级不成环、方向禁令（来自 claims.py 的同名规则）",
        "mf:EdgeShape a sh:NodeShape ;",
        f"    sh:targetSubjectsOf {' , '.join(rel)} ;",
    ]
    out += _sparql("关系指向不存在的节点", f"""SELECT $this ?value WHERE {{
  $this ?p ?value .
  FILTER ( ?p IN ({', '.join(rel)}) )
  FILTER NOT EXISTS {{ ?value a ?t . FILTER ( ?t IN (mf:Concept, mf:Method, mf:Decision) ) }}
}}""")
    out += _sparql("镜像边：同一种有向关系在两端各写了一次", f"""SELECT $this ?value WHERE {{
  $this ?p ?value . ?value ?p $this .
  FILTER ( ?p IN ({', '.join(directed)}) ) FILTER ( STR($this) < STR(?value) )
}}""")
    for t in HIERARCHY_TYPES:
        out += _sparql(f"层级成环：{t} 绕回了自己", f"SELECT $this WHERE {{ $this mf:{camel(t)}+ $this . }}")
    out += _sparql("方向写反：决策不做 " + "、".join(DECISION_NOT_SOURCE) + " 的起点", f"""SELECT $this ?value WHERE {{
  $this a mf:Decision ; ?p ?value . FILTER ( ?p IN ({', '.join('mf:' + camel(t) for t in DECISION_NOT_SOURCE)}) )
}}""")
    out += _sparql("类型用错：决策不做组成的两端，改用归属（belongs-to）", """SELECT $this ?value WHERE {
  $this mf:partOf ?value . { $this a mf:Decision } UNION { ?value a mf:Decision }
}""")
    out += _sparql("类型用错：归属只用于决策指向它所属的概念或方法", """SELECT $this ?value WHERE {
  $this mf:belongsTo ?value . { FILTER NOT EXISTS { $this a mf:Decision } } UNION { ?value a mf:Decision }
}""")
    out[-1] = out[-1].rstrip(" ;") + " ."
    out += [
        "",
        "# ---- Claim：枚举来自 claim_scoring.py，置信度由等级派生",
        "mf:ClaimShape a sh:NodeShape ;",
        "    sh:targetClass mf:Claim ;",
        '    sh:property [ sh:path mf:statement ; sh:minCount 1 ; sh:maxCount 1 ; sh:message "Claim 要有且只有一句论断" ] ;',
        '    sh:property [ sh:path mf:about ; sh:minCount 1 ; sh:message "「关于」至少一个节点" ] ;',
        "    # 不写 sh:class mf:Node：about 的 range 是 Node，开了 RDFS 推理后任何值都会被推成 Node，这条检查会永远通过",
        '    sh:property [ sh:path mf:about ; sh:or ( [ sh:class mf:Concept ] [ sh:class mf:Method ] [ sh:class mf:Decision ] ) ; sh:message "「关于」指向不存在的节点" ] ;',
        f'    sh:property [ sh:path mf:grade ; sh:minCount 1 ; sh:maxCount 1 ; sh:in {enum(cs.GRADES)} ; sh:message "等级不在三档里" ] ;',
        f'    sh:property [ sh:path mf:status ; sh:minCount 1 ; sh:maxCount 1 ; sh:in {enum(cs.STATUSES)} ; sh:message "状态不在枚举里" ] ;',
        f'    sh:property [ sh:path mf:timeClass ; sh:minCount 1 ; sh:maxCount 1 ; sh:in {enum(cs.CLASSES)} ; sh:message "时效类别不在枚举里" ] ;',
        '    sh:property [ sh:path mf:hasEvidence ; sh:minCount 1 ; sh:message "没有证据项" ] ;',
    ]
    cond = " || ".join(f'(?g = {lit(g)} && ?c != {v})' for g, v in cs.GRADES.items())
    out += _sparql("置信度与等级不一致", f"SELECT $this WHERE {{ $this mf:grade ?g ; mf:confidence ?c . FILTER ( {cond} ) }}")
    out += _sparql("「关于关系」指向不存在的边", "SELECT $this ?value WHERE { $this mf:aboutEdge ?value . FILTER NOT EXISTS { ?value mf:edgeSource ?s } }")
    out += _sparql("「关于关系」的两端必须都在「关于」里", """SELECT $this ?value WHERE {
  $this mf:aboutEdge ?value . { ?value mf:edgeSource ?n } UNION { ?value mf:edgeTarget ?n }
  FILTER NOT EXISTS { $this mf:about ?n }
}""")
    out += _sparql("被取代的 Claim 状态应为 outdated", 'SELECT $this ?value WHERE { $this mf:supersedes ?value . FILTER NOT EXISTS { ?value mf:status "outdated" } }')
    out[-1] = out[-1].rstrip(" ;") + " ."
    out += [
        "",
        "# ---- 证据项",
        "mf:EvidenceShape a sh:NodeShape ;",
        "    sh:targetClass mf:EvidenceItem ;",
        f'    sh:property [ sh:path mf:kind ; sh:minCount 1 ; sh:maxCount 1 ; sh:in {enum(cs.KIND_TIER)} ; sh:message "证据类型不在枚举里" ] ;',
        f'    sh:property [ sh:path mf:stance ; sh:minCount 1 ; sh:maxCount 1 ; sh:in {enum(sorted(cs.STANCES))} ; sh:message "立场不在枚举里" ] ;',
        '    sh:property [ sh:path mf:date ; sh:datatype xsd:date ; sh:message "日期不是 YYYY-MM-DD" ] .',
    ]
    return "\n".join(out).rstrip() + "\n"


def errors(used_types: set[str] | None = None) -> list[str]:
    """表格错误、节点里用了表外的关系类型、两个生成文件与规则不一致。"""
    rows, errs = read_table()
    if errs:
        return errs
    known = {r["type"] for r in rows}
    for t in sorted((used_types or set()) - known):
        errs.append(f"关系类型 `{t}` 不在 wiki/_relations.md「关系类型一览」里——新增类型要先在表里写明判断标准与逻辑性质")
    for path, want in ((OUT, render(rows)), (SHAPES, render_shapes(rows))):
        name = path.relative_to(WIKI.parent)
        if not path.exists():
            errs.append(f"{name} 不存在，运行 python3 wiki/scripts/ontology.py 生成")
        elif path.read_text(encoding="utf-8") != want:
            errs.append(f"{name} 与规则不一致，运行 python3 wiki/scripts/ontology.py 重新生成")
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
    SHAPES.write_text(render_shapes(rows), encoding="utf-8")
    print(f"已生成 wiki/ontology.ttl 与 wiki/shapes.ttl：{len(rows)} 种关系，"
          + "、".join(f"{r['type']}（{r['prop']}）" for r in rows if r["prop"] != "无"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
