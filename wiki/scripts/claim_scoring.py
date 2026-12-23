#!/usr/bin/env python3
"""Claim 等级计算：规则见 wiki/_scoring.md（唯一出处，本文件只实现，不另定规则）。

LLM 只写证据项；等级、置信度、状态、最近核实由这里算出。

证据项格式（Claim 文件里「证据」字段下的缩进列表）：

    - **证据**：
      - 类型｜日期｜立场｜出处｜说明（可选）

用法：
    python3 wiki/scripts/claim_scoring.py [目录]     # 报告目录里每条 Claim 的计算结果（默认 wiki/claims）
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

# ---- 枚举（与 _scoring.md 第二、四节一致）----
KIND_TIER = {
    "官方文档": "一手", "规范": "一手", "实验论文": "一手", "著作": "一手",
    "本人实测": "亲历", "实践": "亲历", "人工审定": "亲历",
    "第三方文章": "二手", "立场文章": "二手",
    "推断": "推断",
}
STANCES = {"支持", "限定", "反对", "旁证"}
CLASSES = {"产品与服务": 60, "实测经验": 120, "理论与方法": None}  # 复核周期（天），None=不按日期过期
GRADES = {"待验证": 0.5, "可用": 0.75, "已验证": 0.9}
STATUSES = ("active", "stale", "conflicting", "outdated")  # 生命周期状态（wiki/_scoring.md）
DOWNGRADE_MARKS = ("仅摘要", "待确认")
SAMPLE_MARK = re.compile(r"n\s*=\s*\d|步骤：")

# 发布者归并：表里没有的按注册域名
PUBLISHER = {
    "learn.microsoft.com": "Microsoft", "azure.microsoft.com": "Microsoft", "techcommunity.microsoft.com": "Microsoft",
    "devblogs.microsoft.com": "Microsoft", "labs.ai.azure.com": "Microsoft",
    "developers.openai.com": "OpenAI", "platform.openai.com": "OpenAI", "openai.com": "OpenAI",
    "docs.anthropic.com": "Anthropic", "code.claude.com": "Anthropic", "anthropic.com": "Anthropic",
    "pytorch.org": "PyTorch",
}

RE_ITEM = re.compile(r"^\s{2,}-\s*(.+)$")
RE_LINK = re.compile(r"\((https?://[^)\s]+)\)")
RE_WIKI = re.compile(r"\[\[[^\]]+\]\]")
RE_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def publisher(source: str) -> str | None:
    """出处 → 发布者；库内链接和本人归为"本人"；推断无来源。"""
    m = RE_LINK.search(source)
    if not m:
        return "本人" if RE_WIKI.search(source) else None
    u = urlparse(m.group(1))
    host = u.netloc.lower().removeprefix("www.")
    if host == "github.com":
        parts = [p for p in u.path.split("/") if p]
        return f"github:{parts[0].lower()}" if parts else host
    if host == "arxiv.org":
        return f"arxiv:{u.path.rstrip('/').split('/')[-1].split('v')[0]}"  # 无作者元数据时按论文去重
    if host in PUBLISHER:
        return PUBLISHER[host]
    labels = host.split(".")
    return ".".join(labels[-2:]) if len(labels) >= 2 else host


def parse_evidence(text: str) -> tuple[list[dict], list[str]]:
    """从 Claim 文本取证据项；返回 (items, errors)。"""
    items, errors, inside = [], [], False
    for line in text.split("\n"):
        if line.startswith("- **证据**："):
            inside = True
            continue
        if inside:
            m = RE_ITEM.match(line)
            if not m:
                if line.strip():
                    inside = False
                continue
            parts = [p.strip() for p in m.group(1).split("｜")]
            if len(parts) < 4:
                errors.append(f"证据项段数不足：{m.group(1)[:60]}")
                continue
            kind, d, stance, source = parts[:4]
            note = parts[4] if len(parts) > 4 else ""
            if kind not in KIND_TIER:
                errors.append(f"证据类型不在枚举里：{kind}")
            if stance not in STANCES:
                errors.append(f"立场不在枚举里：{stance}")
            if not RE_DATE.match(d):
                errors.append(f"日期格式错：{d}")
            items.append(dict(kind=kind, date=d, stance=stance, source=source, note=note))
    return items, errors


def effective_tier(it: dict) -> str:
    """证据项的有效档：带"仅摘要/待确认"的、没写样本量的本人实测，都按二手算。"""
    tier = KIND_TIER.get(it["kind"], "推断")
    if any(mk in it["note"] for mk in DOWNGRADE_MARKS) and tier in ("一手", "亲历"):
        return "二手"
    if it["kind"] == "本人实测" and not SAMPLE_MARK.search(it["note"]):
        return "二手"
    if it["kind"] == "人工审定" and "依据：" not in it["note"]:
        return "推断"  # 只写"同意"不算经验，只说明确认过证据分类
    return tier


def valid(items: list[dict]) -> list[dict]:
    return [it for it in items if not it["note"].startswith("失效")]


def grade(items: list[dict]) -> tuple[str, str]:
    """返回 (等级, 依据说明)。顺序与 _scoring.md 第三节一致，命中即停。"""
    v = valid(items)
    if any(it["stance"] == "反对" for it in v):
        return "待验证", "有未处理的反对证据"
    sup = [it for it in v if it["stance"] == "支持"]
    if any(effective_tier(it) == "亲历" for it in sup):
        return "已验证", "有本人实测或实践支持"
    if any(effective_tier(it) == "一手" for it in sup):
        return "可用", "有一手证据支持"
    origins: set[str] = {o for it in sup if effective_tier(it) != "推断" and (o := publisher(it["source"]))}
    if len(origins) >= 2:
        return "可用", f"{len(origins)} 个独立来源：{'、'.join(sorted(origins))}"
    return "待验证", "只有推断或单一来源" + (f"（{next(iter(origins))}）" if origins else "")


def last_verified(items: list[dict], review_line: str = "") -> str | None:
    dates = [it["date"] for it in valid(items) if KIND_TIER.get(it["kind"]) != "推断" and RE_DATE.match(it["date"])]
    m = re.match(r"(\d{4}-\d{2}-\d{2})\s*(确认|修订|降级)", review_line or "")
    if m:
        dates.append(m.group(1))
    return max(dates) if dates else None


def status(items: list[dict], cls: str, review_line: str, outdated: bool, today: date) -> str:
    if outdated:
        return "outdated"
    if any(it["stance"] == "反对" for it in valid(items)):
        return "conflicting"
    cycle = CLASSES.get(cls)
    lv = last_verified(items, review_line)
    if cycle is not None and (lv is None or (today - date.fromisoformat(lv)).days > cycle):
        return "stale"
    return "active"


def field(text: str, name: str) -> str:
    m = re.search(rf"^- \*\*{name}\*\*：(.*)$", text, re.M)
    return m.group(1).strip() if m else ""


def score_text(text: str, today: date | None = None) -> dict:
    today = today or date.today()
    items, errors = parse_evidence(text)
    cls = field(text, "时效类别")
    if cls not in CLASSES:
        errors.append(f"时效类别不在枚举里：{cls or '（缺）'}")
    if not items:
        errors.append("没有证据项")
    g, why = grade(items)
    review = field(text, "复核")
    outdated = field(text, "状态").startswith("outdated")
    return dict(grade=g, confidence=GRADES[g], why=why, last_verified=last_verified(items, review),
                status=status(items, cls, review, outdated, today), errors=errors)


DERIVED = ("最近核实", "等级", "置信度", "状态")


def set_field(lines: list[str], name: str, value: str, after: tuple[str, ...]) -> None:
    """有这个字段就替换值，没有就插在 after 里第一个存在的字段之后（都没有就插在最后一个元数据行之后）。"""
    pat = re.compile(rf"^- \*\*{name}\*\*：")
    for i, l in enumerate(lines):
        if pat.match(l):
            lines[i] = f"- **{name}**：{value}"
            return
    for a in after:
        ap = re.compile(rf"^- \*\*{a}\*\*：")
        for i, l in enumerate(lines):
            if ap.match(l):
                lines.insert(i + 1, f"- **{name}**：{value}")
                return
    last = max((i for i, l in enumerate(lines) if l.startswith("- **")), default=len(lines) - 1)
    lines.insert(last + 1, f"- **{name}**：{value}")


def apply_derived(text: str, today: date | None = None) -> tuple[str, dict]:
    """按证据重算等级、置信度、状态、最近核实，写回文本。返回 (新文本, 计算结果)。"""
    r = score_text(text, today)
    lines = text.split("\n")
    set_field(lines, "最近核实", r["last_verified"] or "无", ("最近更新",))
    set_field(lines, "等级", r["grade"], ("最近核实", "最近更新"))
    set_field(lines, "置信度", f"{r['confidence']}", ("等级",))
    set_field(lines, "状态", r["status"], ("置信度",))
    return "\n".join(lines), r


def main() -> int:
    d = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "claims"
    for p in sorted(d.glob("*.md")):
        if p.name.startswith("_"):
            continue
        r = score_text(p.read_text(encoding="utf-8"))
        print(f"{p.stem}\t{r['grade']}\t{r['confidence']}\t{r['status']}\t{r['last_verified']}\t{r['why']}"
              + (f"\t错误：{'；'.join(r['errors'])}" if r["errors"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
