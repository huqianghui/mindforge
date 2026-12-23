#!/usr/bin/env python3
"""维护界面的本机写入服务：只监听 127.0.0.1，所有写入都经过 claims.py 的写入接口。

用法：
    python3 wiki/scripts/maintain-server.py            # 默认端口 8765
    python3 wiki/scripts/maintain-server.py --port 9000
    python3 wiki/scripts/maintain-server.py --wiki /tmp/copy/wiki   # 指向一份拷贝做测试

再在 wiki/visualizer 里 `npm run dev`，打开「维护」。开发服务器把 /api 代理到这里。

接口：
    GET  /api/health
    GET  /api/claims                    全部 Claim 的摘要（检索在前端做）
    GET  /api/claim/<ID>                原文、计算结果、修改记录
    POST /api/claim/<ID>/preview        {text} → 按证据重算后的结果，不写入
    POST /api/claim/<ID>                {text, reason} → claims.write_claim，操作者记「人工（维护界面）」
    GET  /api/edges                     边、依据、是否候选、是否已人工批准
    POST /api/edge                      {source, type, target, action: approve|reject, reason}
    GET  /api/risks                     风险备注（按证据项现算，不写进文件）
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import claims as C  # noqa: E402
import claim_scoring as CS  # noqa: E402

ACTOR = "人工（维护界面）"
SMALL_N = 3  # 本人实测样本量低于这个数，算"样本量小"
RE_N = __import__("re").compile(r"n\s*=\s*(\d+)")


def point_to(wiki: Path) -> None:
    """把 claims.py 的路径常量改到另一份 wiki（测试用）。函数在调用时读这些全局变量。"""
    C.WIKI = wiki
    C.ROOT = wiki.parent
    C.CLAIM_DIR = wiki / "claims"
    C.RETIRED_FILE = wiki / "scripts" / "retired-claim-ids.txt"


# ---------------------------------------------------------------- 读

def claim_summary(c: dict) -> dict:
    f = c["fields"]
    items, _ = CS.parse_evidence(c["raw"])
    return {
        "id": c["id"], "statement": c["statement"], "about": c["about"],
        "grade": f.get("等级", ""), "status": C.status_value(c), "cls": f.get("时效类别", ""),
        "lastVerified": f.get("最近核实", ""), "evidence": len(items),
    }


def claim_detail(cid: str) -> dict | None:
    p = C.CLAIM_DIR / f"{cid}.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8")
    body, _ = C.split_audit(text)
    r = CS.score_text(body)
    return {"id": cid, "text": body, "score": r, "history": C.history(cid)}


def fmt_edge(e: tuple[str, str, str]) -> str:
    return f"[[{e[0]}]] `{e[1]}` [[{e[2]}]]"


def approved_edges() -> set[tuple[str, str, str]]:
    """节点修改记录里由人批准过的边。"""
    out: set[tuple[str, str, str]] = set()
    for slug, p in C.page_files().items():
        _, audit = C.split_audit(p.read_text(encoding="utf-8"))
        human = [l for l in audit if "｜人工" in l[:40]]
        for e in C.edges_in_text(slug, p.read_text(encoding="utf-8")):
            if any(f"批准关系 {fmt_edge(e)}" in l or f"新增关系 {fmt_edge(e)}" in l for l in human):
                out.add(e)
    return out


def edges() -> list[dict]:
    claims = C.load_claims()
    sup = C.edge_support(claims)
    det = C.page_edges_detail()
    ok = approved_edges()
    by_edge: dict[tuple[str, str, str], list[str]] = {}
    for c in claims:
        for a, t, b in c["about_edges"]:
            for e in ((a, t, b), (b, t, a)) if t == "contrasts" else ((a, t, b),):
                by_edge.setdefault(e, []).append(c["id"])
    rank = {"候选": 0, "无依据": 1, "依据弱": 2, "有依据": 3}
    out = []
    for e, level in sup.items():
        cand = det.get(e, False)
        state = "候选" if cand else level
        out.append({"source": e[0], "type": e[1], "target": e[2], "support": level, "candidate": cand,
                    "approved": e in ok, "claims": by_edge.get(e, []),
                    "needsReview": cand or (level != "有依据" and e not in ok), "rank": rank[state]})
    out.sort(key=lambda x: (not x["needsReview"], x["rank"], x["source"], x["target"]))
    return out


def risks() -> list[dict]:
    """风险备注：等级只说明有没有证据，不说明对不对。这里只做能从证据项直接判断的几类。"""
    out = []
    for c in C.load_claims():
        if C.status_value(c) == "outdated":
            continue
        items, _ = CS.parse_evidence(c["raw"])
        v = CS.valid(items)
        if not v:
            continue
        g = c["fields"].get("等级", "")
        sup = [it for it in v if it["stance"] == "支持"]
        notes = []
        lived = [it for it in sup if CS.effective_tier(it) == "亲历"]
        others = [it for it in sup if CS.effective_tier(it) in ("一手", "二手")]
        if g == "已验证" and len(lived) == 1 and lived[0]["kind"] == "本人实测" and not others:
            m = RE_N.search(lived[0]["note"])
            if m and int(m.group(1)) < SMALL_N:
                notes.append(f"已验证只靠一次本人实测，样本量 n={m.group(1)}")
        side = [it for it in v if it["stance"] == "旁证"]
        if len(v) >= 3 and len(side) * 2 >= len(v):
            notes.append("证据大多是旁证，可能装了几个判断，该拆开")
        if all(it["kind"] == "推断" for it in v) and c["fields"].get("时效类别") == "理论与方法":
            notes.append("只有推断的设计主张，靠实践记录升级")
        if any(("待确认" in it["note"] or "仅摘要" in it["note"]) for it in v):
            notes.append("有证据标着待确认或仅摘要，核实后才算一手")
        if notes:
            s = claim_summary(c)
            s["notes"] = notes
            out.append(s)
    return out


# ---------------------------------------------------------------- 写

def save_claim(cid: str, text: str, reason: str) -> tuple[bool, str]:
    ok, msg = C.write_claim(cid, text, ACTOR, reason)
    if ok:
        C.write_index()
    return ok, msg


def append_page_audit(slug: str, line_change: str, reason: str) -> tuple[bool, str]:
    """文本没有变化的结构动作（批准一条存量边）：直接在节点修改记录里追加一行，格式与 write_page 相同。"""
    p = C.page_path(slug)
    if p is None:
        return False, f"{slug} 不存在"
    body, audit = C.split_audit(p.read_text(encoding="utf-8"))
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    audit.append(f"- {stamp}｜{ACTOR}｜{line_change}｜—｜{reason.replace('｜', '/').strip()}"
                 f"｜校验 {C.page_structure_hash(slug, body)}")
    p.write_text(body + f"\n\n{C.AUDIT_HEADING}\n\n" + "\n".join(audit) + "\n", encoding="utf-8")
    return True, f"{slug}：{line_change}"


def act_edge(source: str, typ: str, target: str, action: str, reason: str) -> tuple[bool, str]:
    if not reason.strip():
        return False, "理由必须填写"
    p = C.page_path(source)
    if p is None:
        return False, f"{source} 不存在"
    text = p.read_text(encoding="utf-8")
    body, _ = C.split_audit(text)
    e = (source, typ, target)
    det = C.edges_in_text(source, body)
    if e not in det:
        return False, "这条边不在起点节点的关联里"
    lines = body.split("\n")
    sec, idx = None, None
    for i, line in enumerate(lines):
        if line.startswith("## "):
            sec = line[3:].strip()
        elif sec in ("关联概念", "关联方法"):
            m = C.RE_PAGE_EDGE.match(line)
            if m and (m.group(1).strip(), m.group(2)) == (target, typ):
                idx = i
                break
    if idx is None:
        return False, "没找到这条边所在的行"
    if action == "reject":
        del lines[idx]
        return C.write_page(source, "\n".join(lines), ACTOR, reason)
    if action == "approve":
        if det[e]:
            lines[idx] = lines[idx].rstrip()[: -len(C.CANDIDATE_MARK)].rstrip()
            return C.write_page(source, "\n".join(lines), ACTOR, reason)
        return append_page_audit(source, f"批准关系 {fmt_edge(e)}", reason)
    return False, f"未知动作 {action}"


# ---------------------------------------------------------------- HTTP

class Handler(BaseHTTPRequestHandler):
    def _send(self, code: int, obj) -> None:
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n).decode("utf-8") or "{}")

    def log_message(self, format, *args):  # 安静一点，只打印写操作
        if self.command == "POST":
            sys.stderr.write("%s\n" % (format % args))

    def do_GET(self):
        path = unquote(urlparse(self.path).path)
        if path == "/api/health":
            return self._send(200, {"ok": True, "wiki": str(C.WIKI)})
        if path == "/api/claims":
            return self._send(200, [claim_summary(c) for c in C.load_claims() if c["id"]])
        if path.startswith("/api/claim/"):
            d = claim_detail(path.split("/")[3])
            return self._send(200, d) if d else self._send(404, {"error": "不存在"})
        if path == "/api/edges":
            return self._send(200, edges())
        if path == "/api/risks":
            return self._send(200, risks())
        self._send(404, {"error": "未知路径"})

    def do_POST(self):
        path = unquote(urlparse(self.path).path)
        try:
            b = self._body()
        except json.JSONDecodeError:
            return self._send(400, {"error": "请求体不是 JSON"})
        parts = path.split("/")
        if path.startswith("/api/claim/") and len(parts) == 5 and parts[4] == "preview":
            body, _ = C.split_audit(b.get("text", ""))
            return self._send(200, CS.score_text(body))
        if path.startswith("/api/claim/") and len(parts) == 4:
            ok, msg = save_claim(parts[3], b.get("text", ""), b.get("reason", ""))
            return self._send(200 if ok else 422, {"ok": ok, "message": msg})
        if path == "/api/edge":
            ok, msg = act_edge(b.get("source", ""), b.get("type", ""), b.get("target", ""),
                               b.get("action", ""), b.get("reason", ""))
            return self._send(200 if ok else 422, {"ok": ok, "message": msg})
        self._send(404, {"error": "未知路径"})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--wiki", type=Path, help="指向另一份 wiki 目录（测试用）")
    a = ap.parse_args()
    if a.wiki:
        point_to(a.wiki.resolve())
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    print(f"维护服务：http://127.0.0.1:{a.port}  wiki={C.WIKI}")
    srv.serve_forever()


if __name__ == "__main__":
    main()
