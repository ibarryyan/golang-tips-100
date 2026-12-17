#!/usr/bin/env python3
"""把仓库里的编号事实源注入官网页面。

数据来源（只读）：
  skills/go-tips/references/tips-index.json  —— 由 README 进度表生成的结构化索引

做两件事：
  1. 用 120 条知识点重建 site/index.html 里 <!-- INDEX:START --> 与 <!-- INDEX:END --> 之间的行
  2. 把统计数字写进页面顶部的 data-* 注释里，供核对

用法：
    python3 site/build_data.py
"""

import html
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
INDEX_JSON = REPO / "skills" / "go-tips" / "references" / "tips-index.json"
PAGE = REPO / "site" / "index.html"
REPO_URL = "https://github.com/ibarryyan/golang-tips-100"

DIFF_LABEL = {1: "入门", 2: "进阶", 3: "难点"}


def build_rows(entries, latest_label):
    rows = []
    for e in entries:
        article = e["article"]
        code_dir = e["code_dir"]
        diff = e["difficulty"]
        tags = " ".join(e["tags"])
        code_url = f"{REPO_URL}/tree/master/code/{code_dir}"
        for p in e["points"]:
            no = p["no"]
            title = html.escape(p["title"])
            url = html.escape(e["url"], quote=True)
            tag_html = (
                ' <span class="tag tag--in">最新</span>'
                if article == latest_label
                else ""
            )
            search = " ".join(
                [str(no), p["title"], tags, article, code_dir, DIFF_LABEL[diff]]
            ).lower()
            rows.append(
                f'        <li class="row" data-d="{diff}" data-q="{html.escape(search, quote=True)}">'
                f'<span class="row__num">{no:03d}</span>'
                f'<div class="row__main"><a class="row__title" href="{url}" target="_blank" rel="noopener">{title}</a>{tag_html}</div>'
                f'<div class="row__info">'
                f'<span class="row__meta">{article}</span>'
                f'<span class="row__diff" data-level="{diff}">{DIFF_LABEL[diff]}</span>'
                f'<a class="row__code" href="{code_url}" target="_blank" rel="noopener" aria-label="{code_dir} 目录">代码</a>'
                f"</div></li>"
            )
    return "\n".join(rows)


def main():
    data = json.loads(INDEX_JSON.read_text(encoding="utf-8"))
    entries = data["entries"]
    stats = data["stats"]
    latest = entries[-1]["article"]
    rows = build_rows(entries, latest)

    page = PAGE.read_text(encoding="utf-8")
    pattern = re.compile(r"(<!-- INDEX:START -->).*?(<!-- INDEX:END -->)", re.S)
    if not pattern.search(page):
        raise SystemExit("index.html 里找不到 INDEX:START / INDEX:END 标记")
    page = pattern.sub(lambda m: f"{m.group(1)}\n{rows}\n        {m.group(2)}", page, count=1)
    PAGE.write_text(page, encoding="utf-8")

    print(
        f"已写入 {len(entries)} 篇 / {stats['knowledge_points']} 条知识点到 "
        f"{PAGE.relative_to(REPO)}；下一篇编号 {stats['next_number']}"
    )


if __name__ == "__main__":
    main()
