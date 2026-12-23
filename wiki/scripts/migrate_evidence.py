#!/usr/bin/env python3
"""迁移辅助（临时，全库迁移完成后删除）：从 Claim 已有的文字里生成证据项初稿，供人工逐条审阅。

只整理已有依据，不补新证据。规则见 wiki/_scoring.md。

用法：
    python3 wiki/scripts/migrate_evidence.py propose <输出目录> <页面 slug>...   # 生成初稿 JSON 并打印审阅表
    python3 wiki/scripts/migrate_evidence.py apply <初稿目录> <操作者> <理由>      # 按（审过的）初稿经写入接口写入
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import claim_scoring as cs  # noqa: E402
import claims as C  # noqa: E402

RE_MDLINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
RE_BARE = re.compile(r"(?<![(\[])(https?://[^\s)）\]>，。；]+)")
RE_N = re.compile(r"n\s*=\s*(\d[\d,]*)|(\d[\d,]*)\s*次(?:请求|会话|实测|对照|复现|调用|测试)|(\d+)\s*(?:轮|组)(?:对照|实测|会话)?|(\d+)\s*session", re.I)
MEAS = re.compile(r"实测|真机|复现|跑通|抓包|压测|探测|我测|测了|实际踩坑|Playwright|getStats")
CLASS_MAP = [("产品", "产品与服务"), ("实测", "实测经验"), ("理论", "理论与方法"), ("论文", "理论与方法"),
             ("规范", "产品与服务"), ("判断", "理论与方法"), ("文献", "理论与方法")]
OFFICIAL_HOSTS = ("learn.microsoft.com", "azure.microsoft.com", "devblogs.microsoft.com", "techcommunity.microsoft.com",
                  "developers.openai.com", "platform.openai.com", "code.claude.com", "docs.anthropic.com",
                  "docs.github.com", "github.blog", "microsoft.github.io")


def url_kind(url: str) -> tuple[str, str]:
    host = re.sub(r"^www\.", "", re.match(r"https?://([^/]+)", url).group(1).lower())
    if host == "github.com":
        if re.search(r"/(issues|discussions|pull)/", url):
            return "第三方文章", ""
        return "官方文档", "官方仓库"
    if host == "arxiv.org":
        return "实验论文", "待确认是否读过全文"
    if host in OFFICIAL_HOSTS or host.startswith(("docs.", "learn.")):
        return "官方文档", ""
    if host.endswith(("ietf.org", "w3.org", "rfc-editor.org")):
        return "规范", ""
    return "第三方文章", ""


def propose(c: dict) -> dict:
    raw = C.split_audit(c["raw"])[0]
    f = c["fields"]
    first = f.get("首次出现", "")[:10]
    if not re.match(r"\d{4}-\d{2}-\d{2}$", first):
        # 「首次出现」不完整：用来源文章的 created 日期（论断第一次出现在材料里的时间），不用 wiki 入库日
        for name in re.findall(r"\[\[([^\]|#]+)", f.get("来源", "")):
            sf = find_source(name.strip())
            m = re.search(r'^created:\s*"?(\d{4}-\d{2}-\d{2})', sf.read_text(encoding="utf-8"), re.M) if sf else None
            if m:
                first = m.group(1)
                break
    review = f.get("复核", "")
    rdate = review[:10] if re.match(r"\d{4}-\d{2}-\d{2}", review) else first
    items, seen, flags = [], set(), []
    body_wo_review = raw.replace(review, "")
    links = [(t, u, first) for t, u in RE_MDLINK.findall(body_wo_review)]
    links += [(t, u, rdate) for t, u in RE_MDLINK.findall(review)]
    md_urls = {u for _, u, _ in links}
    for u in RE_BARE.findall(review):
        if u not in md_urls:
            links.append((re.sub(r"^https?://(www\.)?", "", u)[:50], u, rdate))
    for u in RE_BARE.findall(body_wo_review):
        if u not in md_urls:
            links.append((re.sub(r"^https?://(www\.)?", "", u)[:50], u, first))
    for title, url, d in links:
        if url in seen:
            continue
        seen.add(url)
        kind, note = url_kind(url)
        items.append(dict(kind=kind, date=d, stance="支持", source=f"[{title.replace('｜', '/')}]({url})", note=note))
    srcs = re.findall(r"\[\[[^\]]+\]\]", f.get("来源", ""))
    text = c["statement"] + " " + c["evidence"] + " " + f.get("置信度", "")
    if MEAS.search(text):
        m = RE_N.search(text)
        n = next((g for g in m.groups() if g), None) if m else None
        note = f"n={n}" if n else ""
        if not n:
            flags.append("实测无n")
        items.insert(0, dict(kind="本人实测", date=first, stance="支持", source=srcs[0] if srcs else "本人", note=note))
        rest = srcs[1:]
    else:
        rest = srcs
    for s in rest if MEAS.search(text) else srcs:
        items.append(dict(kind="推断", date=first, stance="支持", source=s, note=""))
    et = f.get("证据类型", "")
    cls = next((v for k, v in CLASS_MAP if k in et), "")
    if not cls:
        flags.append("类别?")
    if not any(cs.KIND_TIER[i["kind"]] != "推断" for i in items):
        flags.append("仅推断")
    return dict(id=c["id"], title=c["statement"], cls=cls, old_type=et, old_conf=f.get("置信度", ""), items=items, flags=flags)


SRC_DIRS = ("Notes", "Azure", "paper", "book", "product", "daily-work-item")
_SRC_CACHE: dict[str, Path | None] = {}


def find_source(name: str) -> Path | None:
    if name not in _SRC_CACHE:
        hit = None
        for d in SRC_DIRS:
            hits = list((C.ROOT / d).rglob(f"{name}.md"))
            if hits:
                hit = hits[0]
                break
        _SRC_CACHE[name] = hit
    return _SRC_CACHE[name]


def bigrams(t: str) -> set[str]:
    t = t.lower()
    out = set(re.findall(r"[a-z0-9][a-z0-9.+#-]{2,}", t))
    for run in re.findall(r"[\u4e00-\u9fff]+", t):
        out |= {run[i:i + 2] for i in range(len(run) - 1)}
    return out


def candidates(c: dict, k: int = 1) -> list[dict]:
    """来源文章里与这条 Claim 最相关的 k 段：段落摘要、段内链接、实测数字。"""
    q = bigrams(c["statement"] + " " + c["evidence"][:400])
    out = []
    for name in re.findall(r"\[\[([^\]|#]+)", c["fields"].get("来源", "")):
        f = find_source(name.strip())
        if not f:
            out.append(dict(source=name, missing=True))
            continue
        text = f.read_text(encoding="utf-8")
        paras = [x for x in re.split(r"\n\s*\n", text) if len(x) > 40 and not x.startswith("---")]
        scored = sorted(((len(q & bigrams(x)) / (len(q) ** 0.5 + 1), x) for x in paras), reverse=True)[:k]
        for sc, x in scored:
            out.append(dict(source=name, score=round(sc, 2), text=re.sub(r"\s+", " ", x)[:220],
                            links=RE_MDLINK.findall(x), nums=re.findall(r"n\s*=\s*\d+|\d[\d,]*\s*(?:次|轮|组|个会话|session)", x)[:4]))
    return out


def render(p: dict, raw: str) -> str:
    """把初稿写成草稿文本：去掉「证据类型」，在「状态」后插入「时效类别」和「证据」。"""
    body = C.split_audit(raw)[0]
    body = re.sub(r"^- \*\*证据类型\*\*：.*\n", "", body, flags=re.M)
    lines = [f"- **时效类别**：{p['cls']}", "- **证据**："]
    for it in p["items"]:
        seg = [it["kind"], it["date"], it["stance"], it["source"]] + ([it["note"]] if it["note"] else [])
        lines.append("  - " + "｜".join(seg))
    return re.sub(r"(^- \*\*状态\*\*：.*\n)", lambda m: m.group(1) + "\n".join(lines) + "\n", body, count=1, flags=re.M)


def grade_of(p: dict) -> str:
    r = cs.score_text(render(p, (C.CLAIM_DIR / f"{p['id']}.md").read_text(encoding="utf-8")))
    return f"{r['grade']}/{r['status']}" + ("（错：" + "；".join(r["errors"]) + "）" if r["errors"] else "")


def merge(keep: str, dels: list[str], date: str = "") -> tuple[bool, str]:
    from datetime import date as _d
    date = date or _d.today().isoformat()
    kp = C.CLAIM_DIR / f"{keep}.md"
    body, _ = C.split_audit(kp.read_text(encoding="utf-8"))
    kc = C.parse_claim_text(body)
    lines = body.split("\n")
    about = list(kc["about"])
    edges = list(kc["about_edges"])
    srcs = re.findall(r"\[\[[^\]]+\]\]", kc["fields"].get("来源", ""))
    kitems, _ = cs.parse_evidence(body)
    have = {(x["kind"], x["date"], x["stance"], x["source"]) for x in kitems}
    new_items = []
    for dd in dels:
        dc = C.parse_claim_text(C.split_audit((C.CLAIM_DIR / f"{dd}.md").read_text(encoding="utf-8"))[0])
        about += [a for a in dc["about"] if a not in about]
        edges += [e for e in dc["about_edges"] if e not in edges]
        srcs += [s for s in re.findall(r"\[\[[^\]]+\]\]", dc["fields"].get("来源", "")) if s not in srcs]
        for x in cs.parse_evidence(dc["raw"])[0]:
            k = (x["kind"], x["date"], x["stance"], x["source"])
            if k not in have:
                have.add(k); new_items.append(x)

    def setf(name, val):
        for i, l in enumerate(lines):
            if l.startswith(f"- **{name}**："):
                lines[i] = f"- **{name}**：{val}"
                return
    setf("关于", "、".join(f"[[{a}]]" for a in about))
    if edges:
        val = "；".join(f"[[{a}]] `{t}` [[{b}]]" for a, t, b in edges)
        if "关于关系" in kc["fields"]:
            setf("关于关系", val)
        else:
            ai = next(i for i, l in enumerate(lines) if l.startswith("- **关于**："))
            lines.insert(ai + 1, f"- **关于关系**：{val}")
    setf("来源", "、".join(srcs))
    if "证据" in kc["fields"]:
        ei = next(i for i, l in enumerate(lines) if l.startswith("- **证据**："))
        j = ei + 1
        while j < len(lines) and lines[j].startswith("  - "):
            j += 1
        for x in new_items:
            seg = [x["kind"], x["date"], x["stance"], x["source"]] + ([x["note"]] if x["note"] else [])
            lines.insert(j, "  - " + "｜".join(seg)); j += 1
    rel = re.compile(r"^- \*\*(支持|反驳|限定|取代)\*\*：\[\[(" + "|".join(map(re.escape, dels)) + r")\]\]")
    lines = [l for l in lines if not rel.match(l)]  # 保留条目指向被并入条目的关系：合并后无意义
    lines += ["", f"> {date} 合并重复 Claim：{'、'.join(dels)} 并入本条（同一论断），来源、证据与「关于」已合并。"]
    ok, msg = C.write_claim(keep, "\n".join(lines), "Claude Code（合并重复）",
                            "同一论断重复建了多条，并入保留的这条，被删 ID 记入 retired-claim-ids.txt")
    if not ok:
        return ok, msg
    rf = C.WIKI / "scripts" / "retired-claim-ids.txt"
    retired = rf.read_text(encoding="utf-8")
    for dd in dels:
        (C.CLAIM_DIR / f"{dd}.md").unlink()
        if dd not in retired:
            retired += ("" if retired.endswith("\n") else "\n") + f"{dd}\t{keep}\t{date}\n"
    rf.write_text(retired, encoding="utf-8")
    # 其他 Claim 里指向被删条目的关系，改指保留条目
    for c in C.load_claims():
        if c["id"] == keep:
            continue
        b, _ = C.split_audit(c["raw"])
        nb = b
        for dd in dels:
            nb = re.sub(rf"(^- \*\*(?:支持|反驳|限定|取代)\*\*：\[\[){re.escape(dd)}(\]\])", rf"\g<1>{keep}\2", nb, flags=re.M)
        if nb != b:
            C.write_claim(c["id"], nb, "Claude Code（合并重复）", f"关系目标 {'、'.join(dels)} 已并入 {keep}，改指保留条目")
    C.write_index()
    return True, msg


def main() -> int:
    cmd = sys.argv[1]
    out = Path(sys.argv[2])
    if cmd == "propose":
        out.mkdir(parents=True, exist_ok=True)
        pages = set(sys.argv[3:])
        for c in C.load_claims():
            if C.primary(c) not in pages or "证据" in c["fields"]:
                continue
            p = propose(c)
            (out / f"{c['id']}.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")
            its = " ".join(f"{i['kind'][:2]}{'(' + cs.publisher(i['source']) + ')' if cs.publisher(i['source']) not in (None, '本人') else ''}{'' if i['stance'] == '支持' else '/' + i['stance']}{'[' + i['note'][:8] + ']' if i['note'] else ''}" for i in p["items"])
            print(f"{c['id']}｜{p['old_conf'][:4]}｜{p['cls'] or '?'}｜{grade_of(p)}｜{its}｜{','.join(p['flags'])}｜{c['statement'][:34]}")
        return 0
    if cmd == "context":
        # 打印一批初稿的来源段落候选，供逐条审阅
        for j in sorted(out.glob("*.json")):
            p = json.loads(j.read_text(encoding="utf-8"))
            if sys.argv[3:] and not any(p["id"].startswith(x) for x in sys.argv[3:]):
                continue
            c = next(x for x in C.load_claims() if x["id"] == p["id"])
            print(f"## {p['id']}｜{p['old_type'] or '无类别'}｜{c['statement'][:70]}")
            for cand in candidates(c):
                if cand.get("missing"):
                    print(f"  ! 来源找不到：{cand['source']}")
                    continue
                print(f"  · [{cand['score']}] {cand['text']}")
                for t, u in cand["links"][:4]:
                    print(f"      ↳ {t[:40]} {u}")
                if cand["nums"]:
                    print(f"      # {' / '.join(cand['nums'])}")
        return 0
    if cmd == "merge":
        # merge <保留 ID> <被并入 ID>...：同一论断的重复 Claim 并入保留条目（来源、证据、「关于」合并），被删 ID 记入 retired-claim-ids.txt
        keep, dels = sys.argv[2], sys.argv[3:]
        ok, msg = merge(keep, dels)
        print(msg)
        return 0 if ok else 1
    if cmd == "apply":
        actor, reason = sys.argv[3], sys.argv[4]
        ok_n = 0
        for j in sorted(out.glob("*.json")):
            p = json.loads(j.read_text(encoding="utf-8"))
            raw = (C.CLAIM_DIR / f"{p['id']}.md").read_text(encoding="utf-8")
            ok, msg = C.write_claim(p["id"], render(p, raw), actor, reason)
            ok_n += ok
            if not ok:
                print("失败", p["id"], msg)
        C.write_index()
        print(f"写入 {ok_n} 条")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
