#!/usr/bin/env python3
"""把全库导出成 RDF 数据，用 wiki/shapes.ttl（SHACL）校验，可选用 wiki/ontology.ttl 做 OWL 2 RL 推理。只读 wiki。

需要 rdflib、pyshacl、owlrl（见 wiki/scripts/requirements-rdf.txt），系统 Python 没装时用虚拟环境：
    python3 -m venv .venv-rdf && .venv-rdf/bin/pip install -r wiki/scripts/requirements-rdf.txt
用法：
    .venv-rdf/bin/python wiki/scripts/rdf_check.py              # SHACL 校验全库，有违反时退出码 1
    .venv-rdf/bin/python wiki/scripts/rdf_check.py --selftest   # 每类错误埋一处，确认每条形状都能报出来
    .venv-rdf/bin/python wiki/scripts/rdf_check.py --reason     # 再做一次 OWL 2 RL 推理，报推出的边数
    .venv-rdf/bin/python wiki/scripts/rdf_check.py --out DIR    # 同时把导出的 data.ttl 写到 DIR
这一步不进提交钩子（依赖第三方库）；提交时由 claims.py check 保证 shapes.ttl、ontology.ttl 与规则一致。
"""
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import claims as C  # noqa: E402
import claim_scoring as CS  # noqa: E402
import ontology as O  # noqa: E402

from rdflib import Graph, Literal, Namespace, URIRef  # noqa: E402
from rdflib.namespace import RDF, XSD  # noqa: E402

WIKI = Path(__file__).resolve().parent.parent
MF = Namespace(O.NS)
N = Namespace("https://huqianghui.github.io/mindforge/node/")
CL = Namespace("https://huqianghui.github.io/mindforge/claim/")
E = Namespace("https://huqianghui.github.io/mindforge/edge/")
TYPE = {"concept": MF.Concept, "method": MF.Method, "decision": MF.Decision}


def edge_iri(a, t, b):
    return E[f"{a}--{t}--{b}"]


def export() -> Graph:
    rows, errs = O.read_table()
    if errs:
        sys.exit("\n".join(errs))
    rel = {r["type"]: O.camel(r["type"]) for r in rows}
    sup, ok = C.edge_support(), C.approved_edges()
    g = Graph()
    g.bind("mf", MF); g.bind("n", N); g.bind("cl", CL); g.bind("e", E)
    for slug, p in C.page_files().items():
        node, text = N[slug], p.read_text(encoding="utf-8")
        g.add((node, RDF.type, TYPE[C.page_type(p)]))
        m = re.search(r'^title:\s*"?(.+?)"?\s*$', text, re.M)
        g.add((node, MF.title, Literal(m.group(1) if m else slug)))
    for (a, t, b), cand in C.page_edges_detail().items():
        if t not in rel:
            continue
        g.add((N[a], MF[rel[t]], N[b]))
        ei = edge_iri(a, t, b)
        g.add((ei, RDF.type, MF.Edge)); g.add((ei, MF.edgeSource, N[a])); g.add((ei, MF.edgeTarget, N[b]))
        g.add((ei, MF.relType, Literal(t))); g.add((ei, MF.candidate, Literal(cand)))
        s = sup.get((a, t, b), "无依据")
        g.add((ei, MF.support, Literal(s))); g.add((ei, MF.reviewed, Literal(s == "有依据" or (a, t, b) in ok)))
    for c in C.load_claims():
        if not c["id"]:
            continue
        ci, f = CL[c["id"]], c["fields"]
        g.add((ci, RDF.type, MF.Claim)); g.add((ci, MF.statement, Literal(c["statement"])))
        for a in c["about"]:
            g.add((ci, MF.about, N[a]))
        for a, t, b in c["about_edges"]:
            g.add((ci, MF.aboutEdge, edge_iri(a, t, b)))
        for k, p in (("等级", MF.grade), ("时效类别", MF.timeClass)):
            if f.get(k):
                g.add((ci, p, Literal(f[k].strip())))
        g.add((ci, MF.status, Literal(C.status_value(c))))
        try:
            # 按十进制文本写：直接写 float 0.9 会变成它的二进制近似值，和形状里的 0.9 比不相等
            g.add((ci, MF.confidence, Literal(str(C.confidence_value(c)), datatype=XSD.decimal)))
        except Exception:
            pass
        for r in c["relations"]:
            if r.get("target"):
                g.add((ci, MF[O.CLAIM_REL[r["type"]]], CL[r["target"]]))
        items, _ = CS.parse_evidence(c["raw"])
        for i, it in enumerate(items):
            ev = URIRef(f"{ci}/evidence/{i + 1}")
            g.add((ci, MF.hasEvidence, ev)); g.add((ev, RDF.type, MF.EvidenceItem))
            g.add((ev, MF.kind, Literal(it["kind"]))); g.add((ev, MF.stance, Literal(it["stance"])))
            dt = XSD.date if re.match(r"^\d{4}-\d{2}-\d{2}$", it["date"]) else None
            g.add((ev, MF.date, Literal(it["date"], datatype=dt)))
    return g


def violations(data: Graph) -> Counter:
    from pyshacl import validate
    _, report, _ = validate(data, shacl_graph=Graph().parse(O.SHAPES), ont_graph=Graph().parse(O.OUT),
                            inference="rdfs", advanced=True, allow_warnings=True)
    SH = Namespace("http://www.w3.org/ns/shacl#")
    return Counter(str(report.value(r, SH.resultMessage)) for r in report.subjects(RDF.type, SH.ValidationResult)
                   if report.value(r, SH.resultSeverity) == SH.Violation)


def selftest(base: Graph) -> int:
    """每类错误埋一处，看对应的形状有没有报出来。"""
    def first(p):
        return next(base.subject_objects(MF[p]))
    dec = next(base.subjects(RDF.type, MF.Decision)); con = next(base.subjects(RDF.type, MF.Concept))
    c1 = next(base.subjects(RDF.type, MF.Claim)); ev1 = next(base.objects(c1, MF.hasEvidence))
    cases = {
        "镜像边：同一种有向关系在两端各写了一次": lambda g: g.add((first("partOf")[1], MF.partOf, first("partOf")[0])),
        "层级成环：is-a 绕回了自己": lambda g: g.add((first("isA")[1], MF.isA, first("isA")[0])),
        "关系指向不存在的节点": lambda g: g.add((con, MF.uses, N["ghost-node"])),
        "方向写反：决策不做 grounds、constrains、implements 的起点": lambda g: g.add((dec, MF.grounds, con)),
        "类型用错：决策不做组成的两端，改用归属（belongs-to）": lambda g: g.add((dec, MF.partOf, con)),
        "类型用错：归属只用于决策指向它所属的概念或方法": lambda g: g.add((con, MF.belongsTo, N[str(first("partOf")[1]).split("/")[-1]])),
        "等级不在三档里": lambda g: g.set((c1, MF.grade, Literal("很可信"))),
        "「关于」指向不存在的节点": lambda g: g.add((c1, MF.about, N["no-such-node"])),
        "「关于关系」指向不存在的边": lambda g: g.add((c1, MF.aboutEdge, E["x--uses--y"])),
        "证据类型不在枚举里": lambda g: g.set((ev1, MF.kind, Literal("小道消息"))),
    }
    bad = 0
    for msg, inject in cases.items():
        g = Graph()
        for t in base:
            g.add(t)
        inject(g)
        hit = msg in violations(g)
        bad += not hit
        print(("✓ " if hit else "✗ 没报出：") + msg)
    return 1 if bad else 0


def reason(base: Graph) -> None:
    import owlrl
    g = Graph()
    for t in base + Graph().parse(O.OUT):
        g.add(t)
    before = Counter(p for _, p, _ in g)
    t0 = time.time()
    owlrl.DeductiveClosure(owlrl.OWLRL_Semantics).expand(g)
    after = Counter(p for _, p, _ in g)
    print(f"OWL 2 RL 推理 {time.time() - t0:.1f} 秒")
    for r in O.read_table()[0]:
        p = MF[O.camel(r["type"])]
        if after[p] != before[p]:
            print(f"  {r['type']}：{before[p]} → {after[p]}")


def main() -> int:
    t0 = time.time()
    data = export()
    print(f"导出 {len(data)} 个三元组（{time.time() - t0:.1f} 秒）")
    if "--out" in sys.argv:
        d = Path(sys.argv[sys.argv.index("--out") + 1]); d.mkdir(parents=True, exist_ok=True)
        data.serialize(d / "data.ttl", format="turtle")
    if "--selftest" in sys.argv:
        return selftest(data)
    if "--reason" in sys.argv:
        reason(data)
    t0 = time.time()
    v = violations(data)
    print(f"SHACL 校验 {time.time() - t0:.1f} 秒：违反 {sum(v.values())} 条")
    for m, n in v.most_common():
        print(f"  {n}\t{m}")
    return 1 if v else 0


if __name__ == "__main__":
    sys.exit(main())
