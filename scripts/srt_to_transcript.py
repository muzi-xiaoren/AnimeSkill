#!/usr/bin/env python3
"""srt_to_transcript.py — 把 SRT/VTT 字幕洗成干净的纯文本台词。

用于 Phase 1：下载的动画字幕含时间戳、序号、HTML 标签、连续重复行，
直接喂给调研 Agent 噪音太大。这个脚本去掉这些，留下可读的台词流。

用法：
    python3 srt_to_transcript.py <input.srt|input.vtt> [output.txt]

不给 output.txt 时，输出到 <input>.transcript.txt。
"""

import re
import sys
from pathlib import Path

# 时间戳行：00:00:01,000 --> 00:00:04,000  （SRT 逗号 / VTT 句点都覆盖）
TIMESTAMP = re.compile(r"^\d{1,2}:\d{2}:\d{2}[.,]\d{1,3}\s*-->")
# 纯序号行
INDEX_LINE = re.compile(r"^\d+\s*$")
# HTML / VTT 标签，如 <i> <c.color> <00:00:01.000>
TAG = re.compile(r"<[^>]+>")
# VTT 的对齐/定位属性
VTT_CUE_SETTING = re.compile(r"(align|position|line|size):\S+")


def clean_line(line: str) -> str:
    line = TAG.sub("", line)
    line = VTT_CUE_SETTING.sub("", line)
    # 去掉 VTT 说话人标记 如 "- " 前缀里的多余空白
    return line.strip()


def parse(path: Path) -> list[str]:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    # 统一换行
    raw = raw.replace("\r\n", "\n").replace("\r", "\n")

    lines_out: list[str] = []
    last = None
    for line in raw.split("\n"):
        s = line.strip()
        if not s:
            continue
        if s.upper() == "WEBVTT" or s.startswith("NOTE"):
            continue
        if TIMESTAMP.search(s):
            continue
        if INDEX_LINE.match(s):
            continue
        text = clean_line(s)
        if not text:
            continue
        # 去掉与上一行完全重复的（自动字幕常见滚动重复）
        if text == last:
            continue
        lines_out.append(text)
        last = text
    return lines_out


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1

    in_path = Path(sys.argv[1])
    if not in_path.exists():
        print(f"错误：找不到文件 {in_path}", file=sys.stderr)
        return 1

    out_path = (
        Path(sys.argv[2])
        if len(sys.argv) >= 3
        else in_path.with_suffix(".transcript.txt")
    )

    lines = parse(in_path)
    if not lines:
        print("警告：没有解析出任何台词，可能不是有效的 SRT/VTT。", file=sys.stderr)
        return 2

    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"==> 已写出 {len(lines)} 行台词 -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
