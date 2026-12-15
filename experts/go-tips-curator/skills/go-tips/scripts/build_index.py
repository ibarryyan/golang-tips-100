#!/usr/bin/env python3
"""从 README 的进度表解析出结构化索引，并校验与仓库实际状态的一致性。

用法：
    python3 build_index.py                     # 解析并输出 JSON + Markdown 索引
    python3 build_index.py --check             # 只做一致性检查，不写文件
    python3 build_index.py --repo <path>       # 指定仓库根目录

设计原则：README 是唯一事实源。本脚本只读取，不修改 README。
"""

import argparse
import json
import re
import sys
from pathlib import Path


def parse_table_lines(readme_path: Path):
    """提取 README 中以 `| [第` 开头的进度表行。"""
    lines = readme_path.read_text(encoding="utf-8").splitlines()
    rows = []
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        # 进度行判定：第一格是 markdown 链接且带「第…篇」
        if not re.match(r"^\|\s*\[第", stripped):
            continue
        cells = split_row(stripped)
        if len(cells) < 5:
            continue
        rows.append((lineno, cells))
    return rows


def split_row(line: str):
    """按 | 切分表格行，忽略转义与行内 | （本表无此类情况）。"""
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    return [c.strip() for c in body.split("|")]


def parse_link(cell: str):
    """从 markdown 链接中取出 (text, url)。"""
    m = re.search(r"\[([^\]]+)\]\(([^)]+)\)", cell)
    if not m:
        return cell, ""
    return m.group(1), m.group(2)


def parse_knowledge_points(keyword_cell: str):
    """把 `1.xxx<br/>2.yyy` 拆成 [(序号, 标题)]，并取出关键词标签。"""
    text = keyword_cell.replace("<br/>", "\n").replace("<br>", "\n")
    points = []
    tags = []
    for seg in text.split("\n"):
        seg = seg.strip()
        if not seg:
            continue
        if seg.startswith("`") and "关键词" in seg:
            tags = [t.strip() for t in seg.strip("`").replace("关键词：", "").split("、") if t.strip()]
            continue
        m = re.match(r"^(\d+)\.\s*(.+)$", seg)
        if m:
            points.append((int(m.group(1)), m.group(2).strip()))
    return points, tags


def parse_difficulty(cell: str):
    stars = cell.count("⭐")
    return stars if stars else 0


def parse_int(cell: str):
    m = re.search(r"\d+", cell)
    return int(m.group()) if m else 0


def build_index(repo: Path):
    readme = repo / "README.md"
    if not readme.exists():
        sys.exit(f"找不到 README.md: {readme}")

    rows = parse_table_lines(readme)
    entries = []
    issues = []

    seen_numbers = {}
    for lineno, cells in rows:
        title, url = parse_link(cells[0])
        code_text, code_url = parse_link(cells[1]) if cells[1] != "-" else ("-", "")
        points, tags = parse_knowledge_points(cells[2])
        declared_count = parse_int(cells[3])
        difficulty = parse_difficulty(cells[4])

        # 从 code_url 提取目录名
        code_dir = ""
        m = re.search(r"/code/(code_\d+)$", code_url)
        if m:
            code_dir = m.group(1)

        # 篇号（中文数字）
        article = title

        entry = {
            "article": article,
            "url": url,
            "code_dir": code_dir,
            "declared_count": declared_count,
            "difficulty": difficulty,
            "tags": tags,
            "points": [{"no": n, "title": t} for n, t in points],
            "readme_line": lineno,
        }
        entries.append(entry)

        for n, t in points:
            if n in seen_numbers:
                issues.append(f"编号重复：{n}「{t}」与「{seen_numbers[n]}」都占用了该编号")
            seen_numbers[n] = t

        # 声明数量 vs 实际解析出的知识点数量
        if declared_count != len(points):
            issues.append(
                f"{article}: 表中「数量」标为 {declared_count}，但实际列出 {len(points)} 个知识点"
            )

        # code 目录是否存在
        if code_dir:
            d = repo / "code" / code_dir
            if not d.exists():
                issues.append(f"{article}: 引用的 {code_dir} 目录不存在")
            elif not list(d.glob("*.go")):
                issues.append(f"{article}: {code_dir} 目录存在但没有 .go 文件（有编号无代码）")

    # 仓库里有但表里没登记的 code 目录
    registered = {e["code_dir"] for e in entries if e["code_dir"]}
    code_root = repo / "code"
    if code_root.exists():
        for d in sorted(code_root.glob("code_*")):
            if d.name not in registered:
                go_files = [p.name for p in d.glob("*.go")]
                issues.append(
                    f"{d.name}: 目录存在（{len(go_files)} 个 .go 文件：{', '.join(go_files)}）但未登记进 README 进度表"
                )

    # 编号连续性
    numbers = sorted(seen_numbers)
    if numbers:
        expected = list(range(1, numbers[-1] + 1))
        missing = [n for n in expected if n not in seen_numbers]
        if missing:
            issues.append(f"编号不连续，缺失：{missing}")

    # Total 声明核对
    total_line = re.search(r"Total[：:]\s*(\d+)", readme.read_text(encoding="utf-8"))
    declared_total = int(total_line.group(1)) if total_line else None
    max_no = numbers[-1] if numbers else 0

    return {
        "entries": entries,
        "issues": issues,
        "stats": {
            "articles": len(entries),
            "knowledge_points": len(seen_numbers),
            "max_number": max_no,
            "next_number": max_no + 1,
            "declared_total": declared_total,
            "code_dirs_registered": len(registered),
        },
    }


def render_markdown(index) -> str:
    s = index["stats"]
    out = []
    out.append("# Go 小技巧索引")
    out.append("")
    out.append("> 本文件由 `scripts/build_index.py` 从仓库 README.md 自动生成，请勿手工编辑。")
    out.append("> 修改内容请改 README 进度表，然后重新运行脚本。")
    out.append("")
    out.append("## 汇总")
    out.append("")
    out.append(f"- 已发布篇数：{s['articles']}")
    out.append(f"- 已占用编号：1 – {s['max_number']}（共 {s['knowledge_points']} 条）")
    out.append(f"- **下一篇可用编号：{s['next_number']}**")
    if s["declared_total"] is not None:
        out.append(f"- README 声明的 Total：{s['declared_total']}")
    out.append("")
    out.append("## 按编号查")
    out.append("")
    out.append("| 编号 | 知识点 | 篇号 | 目录 | 难度 |")
    out.append("| --- | --- | --- | --- | --- |")
    for e in index["entries"]:
        for p in e["points"]:
            stars = "⭐" * e["difficulty"] if e["difficulty"] else "-"
            out.append(
                f"| {p['no']} | {p['title']} | {e['article']} | {e['code_dir'] or '-'} | {stars} |"
            )
    out.append("")
    out.append("## 按篇查")
    out.append("")
    for e in index["entries"]:
        rng = ""
        if e["points"]:
            rng = f"{e['points'][0]['no']}–{e['points'][-1]['no']}"
        tagstr = "、".join(e["tags"]) if e["tags"] else "-"
        out.append(f"### {e['article']}（编号 {rng}）")
        out.append("")
        out.append(f"- 代码目录：`{e['code_dir'] or '-'}`")
        out.append(f"- 关键词：{tagstr}")
        out.append(f"- 难度：{'⭐' * e['difficulty'] if e['difficulty'] else '-'}")
        out.append(f"- 原文：{e['url']}" if e["url"] else "- 原文：-")
        out.append("")
        for p in e["points"]:
            out.append(f"  - {p['no']}. {p['title']}")
        out.append("")
    out.append("## 关键词反查")
    out.append("")
    tag_map = {}
    for e in index["entries"]:
        for t in e["tags"]:
            tag_map.setdefault(t, []).append(e["article"])
    for t in sorted(tag_map):
        out.append(f"- **{t}**：{', '.join(tag_map[t])}")
    out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".", help="仓库根目录")
    ap.add_argument("--check", action="store_true", help="只做一致性检查")
    ap.add_argument("--json-out", help="JSON 索引输出路径")
    ap.add_argument("--md-out", help="Markdown 索引输出路径")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    index = build_index(repo)

    s = index["stats"]
    print(f"已发布 {s['articles']} 篇，占用编号 1–{s['max_number']}（{s['knowledge_points']} 条）")
    print(f"下一篇可用编号：{s['next_number']}")

    if index["issues"]:
        print(f"\n发现 {len(index['issues'])} 个不一致：")
        for i, msg in enumerate(index["issues"], 1):
            print(f"  {i}. {msg}")
    else:
        print("\n未发现不一致。")

    if not args.check:
        if args.json_out:
            Path(args.json_out).write_text(
                json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            print(f"\nJSON 已写入 {args.json_out}")
        if args.md_out:
            Path(args.md_out).write_text(render_markdown(index), encoding="utf-8")
            print(f"Markdown 已写入 {args.md_out}")

    return 1 if index["issues"] else 0


if __name__ == "__main__":
    sys.exit(main())
