#!/usr/bin/env python3
"""一键检查仓库一致性：README 进度表 / code 目录 / 编号。

用法：
    python3 check_index.py --repo <仓库根目录>

等价于 build_index.py --check，单独存在是为了语义清晰 ——
日常维护时跑这个，只有需要重建索引时才跑 build_index.py。
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_index import build_index  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".", help="仓库根目录")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    index = build_index(repo)
    s = index["stats"]

    print("=" * 60)
    print(f"仓库：{repo}")
    print(f"已发布 {s['articles']} 篇，占用编号 1–{s['max_number']}（{s['knowledge_points']} 条）")
    print(f"下一篇可用编号：{s['next_number']}")
    if s["declared_total"] is not None:
        print(f"README 声明 Total：{s['declared_total']}")
    print("=" * 60)

    if index["issues"]:
        print(f"\n发现 {len(index['issues'])} 处不一致：\n")
        for i, msg in enumerate(index["issues"], 1):
            print(f"{i}. {msg}")
        print("\n建议逐条修复；若无须修复，确认是有意为之即可。")
        return 1

    print("\n未发现不一致，README / code / 编号三者一致。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
