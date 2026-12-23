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
