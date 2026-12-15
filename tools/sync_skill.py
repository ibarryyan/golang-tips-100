#!/usr/bin/env python3
"""在仓库 skill 与各处副本之间同步，防止多份副本漂移。

三处副本及其作用：
  1. `skills/go-tips/`                         仓库内源码，唯一主体
  2. `experts/go-tips-curator/skills/go-tips/` 专家包内嵌，专家必须自带 skill 才能读仓库
  3. `~/.workbuddy/skills/go-tips/`            本机安装，让你日常写稿时 skill 能被加载

1 是唯一事实源。2 供专家使用，3 供你本机使用，两者都由 1 单向复制而来，
所以改 skill 一律改 1，再跑同步。

用法：
    python3 tools/sync_skill.py --check        # 只比对，不写入，有差异返回 1
    python3 tools/sync_skill.py --sync         # 仓库 -> 专家包 + 本机（最常用）
    python3 tools/sync_skill.py --to-expert    # 仓库 -> 专家包
    python3 tools/sync_skill.py --to-local     # 仓库 -> 本机
    python3 tools/sync_skill.py --to-repo      # 反向，把专家包内容拉回仓库（慎用）

默认比较文件内容哈希，不看时间戳，避免无意义的差异。
"""

import argparse
import hashlib
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_SRC = REPO_ROOT / "skills" / "go-tips"
EXPERT_SKILL = REPO_ROOT / "experts" / "go-tips-curator" / "skills" / "go-tips"
LOCAL_SKILL = Path.home() / ".workbuddy" / "skills" / "go-tips"

IGNORE_DIRS = {"__pycache__", ".git"}
IGNORE_FILES = {".DS_Store", ".symlink_probe"}


def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def collect(root: Path) -> dict:
    """收集 root 下的文件 -> 相对路径 : 哈希。"""
    result = {}
    if not root.exists():
        return result
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if any(part in IGNORE_DIRS for part in rel.parts):
            continue
        if p.name in IGNORE_FILES:
            continue
        result[str(rel)] = file_hash(p)
    return result


def diff(a: dict, b: dict):
    only_a = sorted(set(a) - set(b))
    only_b = sorted(set(b) - set(a))
    changed = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    return only_a, only_b, changed


def copy_tree(src: Path, dst: Path):
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(
        src, dst,
        ignore=shutil.ignore_patterns(*IGNORE_DIRS, *IGNORE_FILES),
    )


def report(name: str, src: Path, dst: Path) -> bool:
    """比对一处副本，返回是否有差异。"""
    if not dst.exists():
        print(f"\n[{name}] 副本不存在：{dst}")
        return True
    a = collect(src)
    b = collect(dst)
    only_a, only_b, changed = diff(a, b)
    if not (only_a or only_b or changed):
        print(f"[{name}] 一致（{len(a)} 个文件）")
        return False
    print(f"[{name}] 有差异：仅源有 {len(only_a)}，仅副本有 {len(only_b)}，内容不同 {len(changed)}")
    for label, items in (("仅源有", only_a), ("仅副本有", only_b), ("内容不同", changed)):
        for item in items:
            print(f"    [{label}] {item}")
    return True


def main():
    ap = argparse.ArgumentParser(description="skill 多副本同步")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="只比对，不写入")
    mode.add_argument("--sync", action="store_true", help="仓库 -> 专家包 + 本机")
    mode.add_argument("--to-expert", action="store_true", help="仓库 -> 专家包")
    mode.add_argument("--to-local", action="store_true", help="仓库 -> 本机")
    mode.add_argument("--to-repo", action="store_true", help="专家包 -> 仓库（慎用）")
    args = ap.parse_args()

    if not SKILL_SRC.exists():
        sys.exit(f"找不到仓库 skill：{SKILL_SRC}")

    print(f"仓库 skill（唯一事实源）：{SKILL_SRC}")
    if not os.access(SKILL_SRC, os.W_OK):
        sys.exit(f"仓库 skill 不可写：{SKILL_SRC}")

    has_diff = False
    has_diff |= report("专家包", SKILL_SRC, EXPERT_SKILL)
    has_diff |= report("本机安装", SKILL_SRC, LOCAL_SKILL)

    if not has_diff:
        print("\n全部一致。")
        return 0

    if args.check or not (args.sync or args.to_expert or args.to_local or args.to_repo):
        print("\n未写入。用 --sync 同步到全部副本，或 --to-expert / --to-local 指定单处。")
        return 1

    if args.to_repo:
        copy_tree(EXPERT_SKILL, SKILL_SRC)
        print(f"\n已从专家包拉回仓库：{SKILL_SRC}")
        return 0

    if args.sync or args.to_expert:
        copy_tree(SKILL_SRC, EXPERT_SKILL)
        print(f"\n已同步到专家包：{EXPERT_SKILL}")
    if args.sync or args.to_local:
        copy_tree(SKILL_SRC, LOCAL_SKILL)
        print(f"已同步到本机：{LOCAL_SKILL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
