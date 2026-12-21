#!/usr/bin/env python3
"""Claim ID 分配与校验。

每条 Claim 在标题下第一行带一个稳定 ID：

    ### Claim: 论断内容
    - **ID**：graphrag-c01
    - **来源**：...

规则：
1. ID 格式为 `<页面文件名>-c<两位以上数字>`，前缀取 Claim 最初所在页面。
2. ID 一经分配不再修改：论断改写、置信度变化、状态变为 outdated、
   甚至移到别的页面，ID 都保持不变（所以前缀与当前页面不一致是允许的）。
3. 全库唯一，不复用：新 ID 取同前缀已用过的最大编号 + 1
   （已用过 = 当前工作区 ∪ git HEAD 中出现过的 ID）。

用法：
    python3 wiki/scripts/claim-ids.py            # 校验（默认），有错误时退出码 1
    python3 wiki/scripts/claim-ids.py assign     # 给缺 ID 的 Claim 分配 ID，然后校验
"""
from __future__ import annotations

import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent
ROOT = WIKI.parent
PAGE_DIRS = ["concepts", "methods", "decisions"]

RE_CLAIM_HEADING = re.compile(r"^### Claim[:：]")
RE_ID_LINE = re.compile(r"^- \*\*ID\*\*：\s*(\S+)\s*$")
RE_ID_FORMAT = re.compile(r"^([a-z0-9][a-z0-9-]*)-c(\d{2,})$")
RE_BLOCK_END = re.compile(r"^(#{1,3} |>)")


def page_files() -> list[Path]:
    files: list[Path] = []
    for d in PAGE_DIRS:
        files.extend(sorted((WIKI / d).glob("*.md")))
    return files


def claim_blocks(lines: list[str]):
    """Yield (heading_index, [id values found], first_meta_index) for each Claim."""
    i = 0
    n = len(lines)
    while i < n:
        if RE_CLAIM_HEADING.match(lines[i]):
            head = i
            ids: list[tuple[int, str]] = []
            first_meta = None
            j = i + 1
            while j < n and not RE_BLOCK_END.match(lines[j]):
                if first_meta is None and lines[j].startswith("- **"):
                    first_meta = j
                m = RE_ID_LINE.match(lines[j])
                if m:
                    ids.append((j, m.group(1)))
                j += 1
            yield head, ids, first_meta
            i = j
        else:
            i += 1


def ids_in_head() -> set[str]:
    """IDs present in git HEAD, so removed IDs are never reused."""
    found: set[str] = set()
    for d in PAGE_DIRS:
        rel = f"wiki/{d}"
        try:
            out = subprocess.run(
                ["git", "-C", str(ROOT), "grep", "-h", "-E", r"^- \*\*ID\*\*：", "HEAD", "--", rel],
                capture_output=True, text=True, check=False,
            ).stdout
        except FileNotFoundError:
            return found
        for line in out.splitlines():
            # git grep with a tree prefixes "HEAD:path:" unless -h; -h strips filename
            line = line.split(":", 2)[-1] if line.startswith("HEAD:") else line
            m = RE_ID_LINE.match(line)
            if m:
                found.add(m.group(1))
    return found


def collect() -> tuple[dict[str, list[tuple[Path, int]]], list[str], int]:
    """Return id -> locations, error list, total claim count."""
    where: dict[str, list[tuple[Path, int]]] = defaultdict(list)
    errors: list[str] = []
    total = 0
    for f in page_files():
        lines = f.read_text(encoding="utf-8").split("\n")
        for head, ids, _ in claim_blocks(lines):
            total += 1
            loc = f"{f.relative_to(ROOT)}:{head + 1}"
            if not ids:
                errors.append(f"缺 ID：{loc}")
                continue
            if len(ids) > 1:
                errors.append(f"多个 ID：{loc} → {', '.join(v for _, v in ids)}")
            line_no, value = ids[0]
            if line_no != head + 1:
                errors.append(f"ID 行不在标题下第一行：{loc}")
            if not RE_ID_FORMAT.match(value):
                errors.append(f"ID 格式不对：{loc} → {value}（应为 <页面名>-c<两位以上数字>）")
            for _, v in ids:
                where[v].append((f, head + 1))
    for value, locs in where.items():
        if len(locs) > 1:
            pretty = "; ".join(f"{p.relative_to(ROOT)}:{ln}" for p, ln in locs)
            errors.append(f"ID 重复：{value} → {pretty}")
    return where, errors, total


def max_numbers(used: set[str]) -> dict[str, int]:
    mx: dict[str, int] = defaultdict(int)
    for v in used:
        m = RE_ID_FORMAT.match(v)
        if m:
            mx[m.group(1)] = max(mx[m.group(1)], int(m.group(2)))
    return mx


def assign() -> int:
    where, _, _ = collect()
    used = set(where) | ids_in_head()
    mx = max_numbers(used)
    added = 0
    for f in page_files():
        lines = f.read_text(encoding="utf-8").split("\n")
        prefix = f.stem
        inserts: list[tuple[int, str]] = []
        for head, ids, first_meta in claim_blocks(lines):
            if ids:
                continue
            mx[prefix] += 1
            new_id = f"{prefix}-c{mx[prefix]:02d}"
            inserts.append((head + 1, f"- **ID**：{new_id}"))
        if not inserts:
            continue
        for idx, text in reversed(inserts):
            # ID 行紧跟标题；原来标题和元数据之间的空行挪到 ID 行之后不需要
            if idx < len(lines) and lines[idx].strip() == "":
                lines[idx] = text
            else:
                lines.insert(idx, text)
        f.write_text("\n".join(lines), encoding="utf-8")
        added += len(inserts)
    print(f"已分配 {added} 个 Claim ID")
    return added


def check() -> int:
    where, errors, total = collect()
    removed = sorted(ids_in_head() - set(where))
    moved = []
    for value, locs in where.items():
        m = RE_ID_FORMAT.match(value)
        if m and len(locs) == 1 and m.group(1) != locs[0][0].stem:
            moved.append(f"{value} → {locs[0][0].relative_to(ROOT)}")
    print(f"Claim 共 {total} 条，带 ID {sum(len(v) for v in where.values())} 个")
    if moved:
        print(f"提示：{len(moved)} 条 Claim 的 ID 前缀与所在页面不同（迁移过页面，允许）")
    if removed:
        print(f"警告：{len(removed)} 个 ID 在 HEAD 中存在、工作区里没有了。"
              "Claim 退役应改状态为 outdated 并保留正文，不应删除：")
        for v in removed:
            print(f"  - {v}")
    if errors:
        print(f"错误 {len(errors)} 处：")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("校验通过")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "assign":
        assign()
        sys.exit(check())
    elif cmd == "check":
        sys.exit(check())
    else:
        print(__doc__)
        sys.exit(2)
