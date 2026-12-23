#!/usr/bin/env python3
"""把 managed app「维护 → 我的建议」导出的建议写回知识库（负责人在本机裁决，规则见 wiki/_relations.md「约束与校验」）。

    python3 wiki/scripts/apply-proposals.py inbox/proposals/<日期>.json                  # 只预览，不写
    python3 wiki/scripts/apply-proposals.py <文件> --accept p-1,p-2 --reject 'p-3=理由'  # 写回采纳的，记下驳回的

建议只有四种（format mindforge-proposals/1）：
  claim-evidence  给 Claim 追加一条证据项（人工审定、反对证据也是这一种）→ claims.write_claim，等级由脚本重算
  claim-text      改论断：改了含义要负责人裁决，这里只生成草稿到 inbox/proposals/drafts/，不写入
  edge-approve    批准关系：候选边去掉「（候选）」，存量边在起点节点修改记录里记「批准关系」
  edge-retire     退役关系：删掉起点节点里的那一行
写入全部经 claims.py（Claim 经 write_claim，节点经 write_page / 节点修改记录），操作者记「人工（维护建议：提交人）」。
提交之后内容已经变了的（Claim 的最近更新日期和提交时不同、边已不存在），预览里标出来，要加 --allow-drift 才会写。
处理结果写到 <文件>.result.json。
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import claims as C  # noqa: E402
import claim_scoring as CS  # noqa: E402

ROOT = C.ROOT
DRAFTS = ROOT / "inbox" / "proposals" / "drafts"
KINDS = {"claim-evidence": "追加证据", "claim-text": "修改论断", "edge-approve": "批准关系", "edge-retire": "退役关系"}


def maintain_module():
    """边的批准与退役沿用本机维护界面的实现（maintain-server.py 的 act_edge），只换操作者。"""
    spec = importlib.util.spec_from_file_location("maintain_server", Path(__file__).with_name("maintain-server.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def actor_of(p: dict) -> str:
    return f"人工（维护建议：{p.get('createdBy', {}).get('name') or '未知'}）"


def reason_of(p: dict) -> str:
    return f"{p['reason']}（维护建议 {p['id']}，{p['createdAt'][:10]} 提交）"


def evidence_line(e: dict) -> str:
    return "  - " + "｜".join([e["kind"], e["date"], e["stance"], e["source"]] + ([e["note"]] if e.get("note") else []))


def add_evidence(text: str, e: dict) -> str | None:
    """在「证据」字段的最后一条后面追加一行；找不到证据字段返回 None。"""
    body, audit = C.split_audit(text)
    lines = body.split("\n")
    start = next((i for i, l in enumerate(lines) if l.startswith("- **证据**：")), None)
    if start is None:
        return None
    end = start + 1
    while end < len(lines) and lines[end].startswith("  - "):
        end += 1
    lines.insert(end, evidence_line(e))
    new = "\n".join(lines)
    return new + (f"\n\n{C.AUDIT_HEADING}\n\n" + "\n".join(audit) if audit else "")


def claim_file(cid: str) -> Path:
    return C.CLAIM_DIR / f"{cid}.md"


def last_updated(text: str) -> str:
    m = re.search(r"^- \*\*最近更新\*\*：\s*(\d{4}-\d{2}-\d{2})", text, re.M)
    return m.group(1) if m else ""


def preview(p: dict) -> dict:
    """返回 {ok, drift, summary, detail}；不写任何文件。"""
    kind, target = p["kind"], p["target"]
    out = {"ok": True, "drift": "", "summary": "", "detail": ""}
    if kind.startswith("claim"):
        f = claim_file(target)
        if not f.exists():
            return {**out, "ok": False, "summary": f"Claim {target} 已不存在（可能已合并或退役）"}
        text = f.read_text(encoding="utf-8")
        base = p.get("base", {}).get("lastUpdated")
        if base and last_updated(text) != base:
            out["drift"] = f"提交时最近更新是 {base}，现在是 {last_updated(text)}"
        if kind == "claim-evidence":
            e = p["payload"]["evidence"]
            draft = add_evidence(text, e)
            if draft is None:
                return {**out, "ok": False, "summary": "这条 Claim 没有「证据」字段"}
            before = CS.score_text(C.split_audit(text)[0])
            after = CS.score_text(C.split_audit(draft)[0])
            if after["errors"]:
                return {**out, "ok": False, "summary": "证据项不合规：" + "；".join(after["errors"])}
            change = f"等级 {before['grade']}→{after['grade']}，状态 {before['status']}→{after['status']}" if (before["grade"], before["status"]) != (after["grade"], after["status"]) else f"等级不变（{after['grade']}）"
            out.update(summary=f"追加证据：{evidence_line(e).strip()[2:]}", detail=f"{change}；{after['why']}")
        else:
            st = p["payload"].get("statement")
            out.update(summary="改论断（含义的改动要负责人裁决，只生成草稿）", detail=(f"论断改为：{st}；" if st else "") + (p["payload"].get("note") or ""))
        return out
    src, typ, dst = target.split("|")
    edges = C.page_edges_detail()
    if (src, typ, dst) not in edges:
        return {**out, "ok": False, "summary": f"关系 {src} `{typ}` {dst} 已不存在"}
    cand = edges[(src, typ, dst)]
    if kind == "edge-approve":
        if not cand and (src, typ, dst) in C.approved_edges():
            return {**out, "ok": False, "summary": "这条关系已经批准过"}
        out["summary"] = "批准关系：" + ("去掉「（候选）」标记" if cand else "存量边，在起点节点修改记录里记「批准关系」")
    else:
        out["summary"] = f"退役关系：删掉 {src} 里指向 {dst} 的 `{typ}` 一行"
    out["detail"] = f"{src} `{typ}` {dst}"
    return out


def apply(p: dict, ms) -> tuple[bool, str]:
    kind, target = p["kind"], p["target"]
    if kind == "claim-evidence":
        text = claim_file(target).read_text(encoding="utf-8")
        return C.write_claim(target, add_evidence(text, p["payload"]["evidence"]), actor_of(p), reason_of(p))
    if kind == "claim-text":
        DRAFTS.mkdir(parents=True, exist_ok=True)
        text = claim_file(target).read_text(encoding="utf-8")
        st, note = p["payload"].get("statement"), p["payload"].get("note")
        if st:
            text = re.sub(r"^### Claim[:：].*$", f"### Claim: {st}", text, count=1, flags=re.M)
        head = f"<!-- 维护建议 {p['id']}（{p['createdBy'].get('name')}）：{p['reason']}{'；还要改：' + note if note else ''}。\n     裁决后用 claims.py edit {target} <本文件> 写入；改了含义的，考虑新建一条取代旧的 -->\n"
        out = DRAFTS / f"{target}.{p['id']}.md"
        out.write_text(head + text, encoding="utf-8")
        return True, f"草稿已生成：{out.relative_to(ROOT)}（没有写入 Claim）"
    src, typ, dst = target.split("|")
    ms.ACTOR = actor_of(p)  # act_edge 与 append_page_audit 用模块里的操作者
    return ms.act_edge(src, typ, dst, "approve" if kind == "edge-approve" else "reject", reason_of(p))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--accept", default="", help="采纳的建议 ID，逗号分隔")
    ap.add_argument("--reject", action="append", default=[], help="驳回：'ID=理由'，可多次给出")
    ap.add_argument("--allow-drift", action="store_true", help="提交后内容已变的建议也写回")
    a = ap.parse_args()
    path = Path(a.file)
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("format") != "mindforge-proposals/1":
        print(f"不认识的格式：{data.get('format')}")
        return 1
    props = {p["id"]: p for p in data["proposals"]}
    accept = [x.strip() for x in a.accept.split(",") if x.strip()]
    reject = dict(x.split("=", 1) if "=" in x else (x, "") for x in a.reject)
    unknown = [x for x in accept + list(reject) if x not in props]
    if unknown:
        print("这些 ID 不在文件里：" + "、".join(unknown))
        return 1
    if not accept and not reject:
        for p in props.values():
            r = preview(p)
            flag = "✗" if not r["ok"] else ("⚠" if r["drift"] else "·")
            print(f"{flag} {p['id']}  {KINDS[p['kind']]}  {p['target']}  （{p['createdBy'].get('name')}，{p['createdAt'][:10]}）")
            print(f"    {r['summary']}")
            if r["detail"]:
                print(f"    {r['detail']}")
            if r["drift"]:
                print(f"    ⚠ 提交后内容已变：{r['drift']}")
            print(f"    理由：{p['reason']}")
        print("\n只是预览，没有写入。裁决后：--accept ID,ID  --reject 'ID=理由'；提交后已变的要加 --allow-drift")
        return 0
    result_path = path.with_suffix(".result.json")
    results = json.loads(result_path.read_text(encoding="utf-8")) if result_path.exists() else {}
    ms = maintain_module()
    for pid in accept:
        p = props[pid]
        r = preview(p)
        if not r["ok"]:
            results[pid] = {"status": "skipped", "message": r["summary"]}
        elif r["drift"] and not a.allow_drift:
            results[pid] = {"status": "skipped", "message": f"提交后内容已变（{r['drift']}），没有写；确认后加 --allow-drift"}
        else:
            ok, msg = apply(p, ms)
            results[pid] = {"status": ("drafted" if p["kind"] == "claim-text" else "applied") if ok else "failed", "message": msg}
        print(f"{pid}：{results[pid]['status']}｜{results[pid]['message']}")
    for pid, why in reject.items():
        results[pid] = {"status": "rejected", "message": why}
        print(f"{pid}：rejected｜{why}")
    if any(r["status"] == "applied" for r in results.values()):
        C.write_index()  # 等级、状态变了，节点里的 Claims 索引跟着刷新
    result_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"结果写到 {result_path}；写回后运行 claims.py check，再提交")
    return 0


if __name__ == "__main__":
    sys.exit(main())
