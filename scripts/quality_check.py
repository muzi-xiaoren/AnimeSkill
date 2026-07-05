#!/usr/bin/env python3
"""quality_check.py — 对生成的角色 SKILL.md 做机械化保真度自检（Phase 4）。

只检查能自动判定的项（结构、数量、关键段落是否存在）。
主观项（排他性、辨识度、正典纯度）仍需人工/子 agent 判断，脚本会提示。

用法：
    python3 quality_check.py <生成的 SKILL.md 路径>

退出码：0 = 全部机械项 PASS；1 = 有 FAIL；2 = 参数/文件错误。
"""

import re
import sys
from pathlib import Path

REQUIRED_SECTIONS = [
    ("身份卡", r"身份卡|我是谁"),
    ("角色扮演规则", r"角色扮演规则"),
    ("In-Universe Protocol", r"In-Universe|在世界观内回答"),
    ("心智模型", r"心智模型"),
    ("决策直觉", r"决策直觉"),
    ("表达 DNA", r"表达\s*DNA"),
    ("成长弧线", r"成长弧线"),
    ("价值观与反模式", r"价值观|反模式"),
    ("诚实边界", r"诚实边界"),
    ("调研来源", r"调研来源"),
]

RESULTS: list[tuple[str, bool, str]] = []


def check(name: str, passed: bool, detail: str = "") -> None:
    RESULTS.append((name, passed, detail))


def count_mental_models(body: str) -> int:
    """粗略数「心智模型」段落下的编号小节（### 1. / ### 2. ...）。"""
    m = re.search(r"##\s*心智模型(.*?)(\n##\s|\Z)", body, re.S)
    if not m:
        return 0
    block = m.group(1)
    return len(re.findall(r"^###\s", block, re.M))


def count_boundaries(body: str) -> int:
    m = re.search(r"##\s*诚实边界(.*?)(\n##\s|\Z)", body, re.S)
    if not m:
        return 0
    block = m.group(1)
    # 数 markdown 列表项
    return len(re.findall(r"^\s*[-*]\s+\S", block, re.M))


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"错误：找不到 {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8", errors="ignore")

    # frontmatter
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    check("有 frontmatter", bool(fm))
    if fm:
        desc = re.search(r"description:\s*\|?(.*?)(\n[a-zA-Z_]+:|\n---|\Z)", fm.group(1), re.S)
        desc_text = desc.group(1) if desc else ""
        check(
            "description ≤ 1024 字",
            len(desc_text) <= 1024,
            f"当前约 {len(desc_text)} 字",
        )

    body = text[fm.end():] if fm else text

    # 必需段落
    for name, pattern in REQUIRED_SECTIONS:
        check(f"含段落：{name}", bool(re.search(pattern, body)))

    # 心智模型数量 3-7
    n_models = count_mental_models(body)
    check("心智模型 3-7 个", 3 <= n_models <= 7, f"检测到 {n_models} 个")

    # 诚实边界 >= 3
    n_bound = count_boundaries(body)
    check("诚实边界 ≥ 3 条", n_bound >= 3, f"检测到 {n_bound} 条")

    # 防漂移：第四面墙条款
    check(
        "含「不打破第四面墙」约束",
        bool(re.search(r"第四面墙|作为一个\s*AI|出戏|不打破", body)),
    )

    # 表达 DNA：自称
    check("表达 DNA 提到自称", bool(re.search(r"自称", body)))

    # 正典截止点
    check("标了正典截止点", bool(re.search(r"正典截止|截止：|截止到", body)))

    # 输出
    print(f"\n保真度自检：{path.name}\n" + "=" * 40)
    fails = 0
    for name, passed, detail in RESULTS:
        mark = "PASS" if passed else "FAIL"
        if not passed:
            fails += 1
        line = f"[{mark}] {name}"
        if detail:
            line += f"  （{detail}）"
        print(line)

    print("=" * 40)
    print(f"机械项：{len(RESULTS) - fails}/{len(RESULTS)} 通过")
    print(
        "\n⚠️ 以下主观项脚本无法判定，需人工/子 agent 验证：\n"
        "   - 排他性（模型是否为该角色独有，而非套路）\n"
        "   - 辨识度（盲读 100 字能否认出是谁）\n"
        "   - 正典纯度（S+A 级来源占比 > 50%，无同人污染）"
    )
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
