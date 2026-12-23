#!/usr/bin/env python3
"""/knowledge-gap 维度 1~3：分类统计、成熟度、暗引用。用法 python3 wiki/scripts/gap-stats.py .（2026-12-07 起固定口径，见当期报告第二节）。"""
import re, json, os, sys
from pathlib import Path
from collections import defaultdict
sys.path.insert(0, str(Path(__file__).resolve().parent))
import claims as _claimstore  # noqa: E402
CLAIM_TEXT = _claimstore.claims_text_by_page()

ROOT = Path(sys.argv[1])
W = ROOT / "wiki"
KINDS = {"concepts": "concept", "methods": "method", "decisions": "decision"}
SKIP_DIRS = {"personal-journal", ".git", "node_modules", ".obsidian", ".trash"}

pages = {}
for d, kind in KINDS.items():
    for p in sorted((W / d).glob("*.md")):
        if p.name.startswith("_"):
            continue
        pages[p.stem] = {"kind": kind, "text": p.read_text(encoding="utf-8") + CLAIM_TEXT.get(p.stem, ""), "path": p}

# 全库 md 文件名（不读 personal-journal 内容，只用文件名判断 wikilink 是否存在也不需要它）
names = set()
for dp, dns, fns in os.walk(ROOT):
    dns[:] = [x for x in dns if x not in SKIP_DIRS]
    for f in fns:
        if f.endswith(".md") or f.endswith(".canvas") or f.endswith(".base"):
            rel = os.path.relpath(os.path.join(dp, f), ROOT)
            names.add(Path(f).stem)
            names.add(rel[:-3] if rel.endswith(".md") else rel)

def section(text, name):
    parts = re.split(r"(?m)^## ", text)
    for s in parts:
        if s.startswith(name):
            return s
    return ""

def claims(text):
    out = []
    for block in re.split(r"(?m)^(?=### Claim: )", text)[1:]:
        block = block.split("\n## ", 1)[0]
        title = block.split("\n", 1)[0][10:].strip()
        c = re.search(r"\*\*置信度\*\*：([\d.]+)", block)
        g = re.search(r"\*\*等级\*\*：(\S+)", block)  # 等级由 claims.py 按证据算（wiki/_scoring.md）
        s = re.search(r"\*\*状态\*\*：(\w+)", block)
        u = re.search(r"\*\*最近更新\*\*：([\d-]+)", block)
        f = re.search(r"\*\*首次出现\*\*：([\d-]+)", block)
        out.append({"title": title, "conf": float(c.group(1)) if c else None, "grade": g.group(1) if g else "",
                    "status": s.group(1) if s else "", "updated": u.group(1) if u else "",
                    "first": f.group(1) if f else "", "body": block})
    return out

REL = re.compile(r"^- \[\[([^\]|#]+)[^\]]*\]\] — `([a-z-]+)`", re.M)
PRACTICE = re.compile(r"实测|实践|实战|实跑|实验|真机|验证过")

# index 分类
idx = (W / "index.md").read_text(encoding="utf-8")
cat_of = {}
cur = None
for line in idx.splitlines():
    m = re.match(r"^### (.+)", line)
    if m:
        cur = m.group(1).strip()
        continue
    if line.startswith("## "):
        if not line.startswith("## 概念索引") and not line.startswith("## 方法索引") and not line.startswith("## 决策索引"):
            cur = None
        else:
            cur = None
        continue
    if cur:
        for s in re.findall(r"\[\[([^\]|#]+)", line):
            cat_of.setdefault(s.strip(), cur)

rows = {}
dark = defaultdict(list)
for slug, v in pages.items():
    t = v["text"]
    cl = claims(t)
    rels = REL.findall(section(t, "关联概念"))
    src = section(t, "来源日记") or section(t, "来源")
    src_items = set(re.findall(r"^- \[\[([^\]|#]+)", src, re.M))
    links_method = any(pages.get(x, {}).get("kind") == "method" for x, _ in rels)
    if v["kind"] == "method":
        links_method = True
    practice = any(PRACTICE.search(c["body"]) for c in cl) or any(PRACTICE.search(s) for s in src_items)
    active = [c for c in cl if c["status"] in ("active", "")]
    confs = [c["conf"] for c in cl if c["conf"] is not None]
    avg = sum(confs) / len(confs) if confs else 0
    strong = sum(1 for c in cl if c["grade"] in ("可用", "已验证")) / len(cl) if cl else 0  # 可用 + 已验证占比
    n = len(cl)
    s_claim = 0 if n == 0 else (1 if n <= 2 else 2 if n <= 4 else 3)
    # 证据等级分（/knowledge-gap 维度 3）：可用 + 已验证占比 <30%=1, 30%-60%=2, >60%=3
    s_conf = 0 if not cl else (1 if strong < 0.3 else 2 if strong <= 0.6 else 3)
    ns = len(src_items)
    s_src = 0 if ns == 0 else (1 if ns == 1 else 2 if ns == 2 else 3)
    nr = len(rels)
    s_rel = 1 if nr <= 1 else 2 if nr <= 3 else 3
    s_m = 3 if links_method else 0
    s_p = 3 if practice else 0
    score = s_claim * .2 + s_conf * .25 + s_src * .2 + s_rel * .15 + s_m * .1 + s_p * .1
    level = "萌芽" if score <= 1.0 else "成长" if score <= 1.8 else "成熟" if score <= 2.4 else "精通"
    # 暗引用：wiki 页里任何 [[x]] 找不到目标
    body_nocode = re.sub(r"`[^`]*`", "", re.sub(r"```.*?```", "", t, flags=re.S))
    for tgt in re.findall(r"\[\[([^\]|#]+)", body_nocode):
        tg = tgt.strip()
        if tg not in names and tg not in pages:
            dark[tg].append(slug)
    rows[slug] = dict(kind=v["kind"], cat=cat_of.get(slug, "（未入 index）"), claims=n, active=len(active),
                      avg=round(avg, 3), low=sum(1 for c in cl if c["grade"] == "待验证"), sources=ns, rels=nr,
                      method=links_method, practice=practice, score=round(score, 3), level=level,
                      stale=sum(1 for c in cl if c["status"] == "stale"),
                      new_since=sum(1 for c in cl if c["first"] > "2026-11-23"),
                      unv_new=sum(1 for c in cl if c["first"] > "2026-11-23" and c["grade"] == "待验证"))

tot_claims = sum(r["claims"] for r in rows.values())
wavg = sum(r["score"] * r["claims"] for r in rows.values()) / max(1, tot_claims)
print("pages", len(rows), {k: sum(1 for r in rows.values() if r["kind"] == k) for k in ("concept", "method", "decision")})
print("claims", tot_claims, "status:", {s: sum(1 for p in pages.values() for c in claims(p["text"]) if c["status"] == s) for s in ("active", "stale", "conflicting", "outdated", "retired")})
print("new claims since 11-23:", sum(r["new_since"] for r in rows.values()), " of which 待验证:", sum(r["unv_new"] for r in rows.values()))
print("weighted maturity", round(wavg, 3))
lv = defaultdict(int)
for r in rows.values():
    lv[r["level"]] += 1
print("levels", dict(lv))
print("待验证 total", sum(r["low"] for r in rows.values()))
print("single-source pages", sum(1 for r in rows.values() if r["sources"] <= 1), "zero-source", sum(1 for r in rows.values() if r["sources"] == 0))
# 孤立页：进出两个方向都没有边（层级边只在子节点一侧写，根节点只有进来的边，不算孤立）
_linked = set()
for _s, _v in pages.items():
    for _x, _ in REL.findall(section(_v["text"], "关联概念")) + REL.findall(section(_v["text"], "关联方法")):
        _linked |= {_s, _x}
print("orphans (no edges either way)", [s for s in rows if s not in _linked])
print("outgoing-only 0 rels (roots etc.)", [s for s, r in rows.items() if r["rels"] == 0 and s in _linked])

cats = defaultdict(list)
for s, r in rows.items():
    cats[r["cat"]].append((s, r))
print("\n| 分类 | 页 | Claims | Claim/页 | 链到方法 | 单来源 | 低置信 | 成熟度 |")
for c, lst in sorted(cats.items(), key=lambda x: -sum(r["claims"] for _, r in x[1])):
    cl = sum(r["claims"] for _, r in lst)
    m = sum(r["score"] * r["claims"] for _, r in lst) / max(1, cl)
    print(f"| {c} | {len(lst)} | {cl} | {cl/len(lst):.1f} | {sum(1 for _, r in lst if r['method'])} | {sum(1 for _, r in lst if r['sources']<=1)} | {sum(r['low'] for _, r in lst)} | {m:.2f} |")

print("\nlow-conf pages:", sorted([(r["low"], s) for s, r in rows.items() if r["low"]], reverse=True)[:15])
print("\nsingle-source pages by cat:")
for c, lst in cats.items():
    ss = [s for s, r in lst if r["sources"] <= 1]
    if ss:
        print(" ", c, len(ss), ss)
print("\ndark refs:")
for k, v in sorted(dark.items()):
    print(" ", k, "<-", sorted(set(v)))
json.dump(rows, open("/tmp/gap-stats-rows.json", "w"), ensure_ascii=False, indent=1)
