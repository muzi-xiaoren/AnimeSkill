#!/usr/bin/env bash
#
# download_subtitles.sh — 下载视频字幕，用于采集动画台词（Phase 1 的 Agent 2/3）。
#
# 依赖 yt-dlp（https://github.com/yt-dlp/yt-dlp）。
#   安装：pip install -U yt-dlp   或   brew install yt-dlp
#
# 用法：
#   bash download_subtitles.sh <视频URL> [输出目录] [语言优先顺序]
#
# 示例：
#   bash download_subtitles.sh "https://www.youtube.com/watch?v=xxxx"
#   bash download_subtitles.sh "https://www.bilibili.com/video/BVxxxx" ./subs "zh-Hans,zh,ja,en"
#
# 优先级：人工字幕 > 自动生成字幕；语言默认 中文简体 > 中文 > 日文 > 英文。
# 输出：SRT 文件到指定目录（默认 ./subtitles）。下一步用 srt_to_transcript.py 洗成纯文本。

set -euo pipefail

URL="${1:-}"
OUT_DIR="${2:-./subtitles}"
LANGS="${3:-zh-Hans,zh-Hant,zh,ja,en}"

if [[ -z "$URL" ]]; then
  echo "用法: bash download_subtitles.sh <视频URL> [输出目录] [语言优先顺序]" >&2
  echo "示例: bash download_subtitles.sh 'https://youtube.com/watch?v=xxxx' ./subs 'zh-Hans,ja,en'" >&2
  exit 1
fi

if ! command -v yt-dlp >/dev/null 2>&1; then
  echo "错误：未找到 yt-dlp。请先安装： pip install -U yt-dlp" >&2
  exit 1
fi

mkdir -p "$OUT_DIR"

echo "==> 目标: $URL"
echo "==> 输出目录: $OUT_DIR"
echo "==> 语言优先: $LANGS"

# 先尝试人工字幕
echo "==> 尝试下载人工字幕..."
if yt-dlp \
  --skip-download \
  --write-subs \
  --sub-langs "$LANGS" \
  --convert-subs srt \
  --output "$OUT_DIR/%(title)s.%(ext)s" \
  "$URL" 2>/dev/null; then
  :
fi

# 如果没扒到任何 srt，退回自动生成字幕
if ! ls "$OUT_DIR"/*.srt >/dev/null 2>&1; then
  echo "==> 无人工字幕，退回自动生成字幕..."
  yt-dlp \
    --skip-download \
    --write-auto-subs \
    --sub-langs "$LANGS" \
    --convert-subs srt \
    --output "$OUT_DIR/%(title)s.%(ext)s" \
    "$URL" || true
fi

echo ""
if ls "$OUT_DIR"/*.srt >/dev/null 2>&1; then
  echo "==> 完成。字幕文件："
  ls -1 "$OUT_DIR"/*.srt
  echo ""
  echo "下一步： python3 srt_to_transcript.py <上面的.srt> [输出.txt]"
else
  echo "==> 没有找到任何字幕。可能该视频无字幕，或平台不支持。" >&2
  echo "    可改用官方引进的正版字幕，或让用户提供原作字幕文件。" >&2
  exit 2
fi
