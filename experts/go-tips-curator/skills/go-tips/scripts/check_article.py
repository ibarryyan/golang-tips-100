#!/usr/bin/env python3
"""校验一篇新写完的文章是否符合本专栏的结构规范，并检查编号冲突。

用法：
    python3 check_article.py --draft <文章路径> --repo <仓库根目录>
    python3 check_article.py --draft a.md --repo . --json-out /tmp/result.json

检查项：
    1. 编号是否与已有 120 条冲突
    2. 是否声明了「本篇知识点清单」
    3. 每个知识点是否有小标题 + 代码块 + 运行结果
    4. 是否有结尾
    5. 是否缺少代码块语言标注之外的硬性问题
    6. 引用的 code 目录是否存在
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_index import build_index  # noqa: E402


def load_draft(path: Path) -> str:
    return path.read_text(encoding="utf-8")


CN_DIGITS = {
    "零": 0, "一": 1, "二": 2, "三": 3, "四": 4, "五": 5,
    "六": 6, "七": 7, "八": 8, "九": 9,
}


def cn_to_int(s: str) -> int:
    """解析「九十九」「一百二十」这类中文数字，常见范围 1-999。"""
    if not s:
        return 0
    # 纯阿拉伯数字
    if s.isdigit():
        return int(s)
    total = 0
    section = 0
    for ch in s:
        if ch in CN_DIGITS:
            section = CN_DIGITS[ch]
        elif ch == "十":
            section = section * 10 if section else 10
            total += section
            section = 0
        elif ch == "百":
            section = section * 100 if section else 100
            total += section
            section = 0
        elif ch == "千":
            section = section * 1000 if section else 1000
            total += section
            section = 0
    return total + section


def strip_code_blocks(text: str) -> str:
    """把代码块替换为空行，避免代码里的数字被误判为知识点编号。"""
    return re.sub(r"```.*?```", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)


def check_article_no(text: str, expected: int):
    """校验「第X篇」的篇号是否等于下一篇应有的篇号。"""
    findings = []
    m = re.search(r"《Go小技巧&易错点100例》第([一二三四五六七八九十百千]+|[0-9]+)篇", text)
    if not m:
        return findings
    actual = cn_to_int(m.group(1))
    if actual and actual != expected:
        findings.append({
            "level": "error",
            "msg": f"篇号写成「第{m.group(1)}篇」({actual})，按现有 44 篇进度应为第 {expected} 篇",
        })
    return findings


def check_numbering(text: str, existing_numbers: dict, max_no: int):
    """找出草稿里声明的编号，判断冲突。"""
    findings = []
    # 先剔除代码块，避免误报
    clean = strip_code_blocks(text)
    # 匹配形如 `1.xxx` 或 `**1.xxx**` 的知识点行（行首）
    candidates = re.findall(r"(?:^|\n)\s*(?:[-*]\s*)?\*{0,2}(\d{1,3})\.\s*([^\n*|]{2,60})", clean)
    declared = []
    for no_str, title in candidates:
        no = int(no_str)
        # 只认那些看起来像全局编号的（在 1..max_no+20 范围内）
        if no <= max_no + 20:
            declared.append((no, title.strip()))

    if not declared:
        findings.append({
            "level": "warn",
            "msg": "没有识别到编号，可能缺少「本篇知识点清单」或编号格式不符",
        })
        return findings, declared

    # 冲突检查
    conflicts = [(no, t) for no, t in declared if no in existing_numbers]
    if conflicts:
        for no, t in conflicts:
            findings.append({
                "level": "error",
                "msg": f"编号 {no} 已被占用：「{existing_numbers[no]}」，你的「{t}」与它重复",
            })

    # 连续性 & 起始位置
    nums = [n for n, _ in declared]
    expect_start = max_no + 1
    if min(nums) != expect_start:
        findings.append({
            "level": "warn",
            "msg": f"编号从 {min(nums)} 开始，但按现有进度应从 {expect_start} 开始",
        })
    for a, b in zip(sorted(nums), sorted(nums)[1:]):
        if b - a != 1:
            findings.append({
                "level": "error",
                "msg": f"编号不连续：{a} 之后是 {b}",
            })

    # 重复声明
    if len(nums) != len(set(nums)):
        findings.append({"level": "error", "msg": "草稿内部有重复编号"})

    return findings, declared


def check_structure(text: str, declared):
    findings = []

    # 标题格式
    if not re.search(r"《Go小技巧&易错点100例》第[一二三四五六七八九十百]+篇", text):
        findings.append({
            "level": "warn",
            "msg": "缺少规范标题「《Go小技巧&易错点100例》第X篇」",
        })

    # 每个知识点应有 ### 小标题
    h3_count = len(re.findall(r"^###\s+", text, re.M))
    if declared and h3_count < len(declared):
        findings.append({
            "level": "warn",
            "msg": f"声明了 {len(declared)} 个知识点，但只有 {h3_count} 个 ### 小标题",
        })

    # 代码块
    code_blocks = re.findall(r"```(\w*)\n(.*?)```", text, re.S)
    if not code_blocks:
        findings.append({"level": "error", "msg": "没有任何代码块，本专栏每篇必须有可运行示例"})
    else:
        lang_tagged = [c for c in code_blocks if c[0] == "go"]
        if lang_tagged:
            findings.append({
                "level": "warn",
                "msg": f"有 {len(lang_tagged)} 个代码块标注了 go 语言，已发布文章均不标注",
            })

    # 运行结果：应存在「运行结果」「输出」「报错」之类的引导
    if not re.search(r"(运行结果|运行后|会输出|输出如下|会出现|报错|结果是)", text):
        findings.append({
            "level": "warn",
            "msg": "没有找到运行结果的引导语，本专栏要求给出实际输出或明确的「不确定」说明",
        })

    # 结尾
    if not re.search(r"本篇结束", text):
        findings.append({"level": "warn", "msg": "缺少结尾「本篇结束~」"})

    # 导流话术（已发布文章不带）
    for bad in ["点赞", "在看", "转发", "关注我", "打赏", "赞赏"]:
        if bad in text:
            findings.append({
                "level": "warn",
                "msg": f"出现导流/互动话术「{bad}」，已发布文章不使用此类表述",
            })

    return findings


def check_code_refs(text: str, repo: Path):
    findings = []
    for m in re.finditer(r"code/(code_\d+)", text):
        d = repo / "code" / m.group(1)
        if not d.exists():
            findings.append({
                "level": "error",
                "msg": f"引用了不存在的目录 code/{m.group(1)}",
            })
    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", required=True, help="草稿文件路径")
    ap.add_argument("--repo", default=".", help="仓库根目录")
    ap.add_argument("--json-out", help="JSON 结果输出路径")
    args = ap.parse_args()

    repo = Path(args.repo).resolve()
    draft = Path(args.draft).resolve()
    if not draft.exists():
        sys.exit(f"找不到草稿：{draft}")

    index = build_index(repo)
    existing = {}
    for e in index["entries"]:
        for p in e["points"]:
            existing[p["no"]] = p["title"]
    max_no = index["stats"]["max_number"]

    text = load_draft(draft)

    num_findings, declared = check_numbering(text, existing, max_no)
    findings = (
        num_findings
        + check_article_no(text, len(index["entries"]) + 1)
        + check_structure(text, declared)
        + check_code_refs(text, repo)
    )

    errors = [f for f in findings if f["level"] == "error"]
    warns = [f for f in findings if f["level"] == "warn"]

    print(f"草稿：{draft.name}")
    print(f"识别到 {len(declared)} 个编号：{[n for n, _ in declared]}")
    print(f"下一篇可用编号应为：{max_no + 1}")
    print()
    if errors:
        print(f"错误 {len(errors)} 项（必须修复）：")
        for f in errors:
            print(f"  [错误] {f['msg']}")
    if warns:
        print(f"提示 {len(warns)} 项（建议修复）：")
        for f in warns:
            print(f"  [提示] {f['msg']}")
    if not errors and not warns:
        print("全部检查通过。")

    result = {
        "draft": str(draft),
        "declared_numbers": [n for n, _ in declared],
        "next_available": max_no + 1,
        "errors": errors,
        "warnings": warns,
        "passed": not errors,
    }
    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"\n结果已写入 {args.json_out}")

    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
