#!/usr/bin/env bash
# Copyright 2026 Anthropic, PBC
# Copyright 2026 Learning Commons
# Copyright 2026 social-teacher-skills contributors
# 원본: anthropics/k12-teacher-skills v0.6.0 — science-teacher-skills를 거쳐 이 저장소에서 수정함
#        (변경 내역은 CHANGELOG.md와 git 이력)
# SPDX-License-Identifier: Apache-2.0

# Render every document in one material-source JSON (lesson.json for lesson planning,
# differentiation.json for differentiation). It holds a `documents[]` array; each entry's
# `id` becomes the output filename. Both skills ship this same file. Writes .html, .txt and .md by default; an
# editable .hwpx (opens in 한글) is written only when FORMATS includes hwpx, and is saved by
# the 한글 installed on this computer when available (Python-rendered fallback otherwise).
# Standard library only — no third-party packages, nothing to install.
# Fail-fast: any renderer error stops the run.
#
# Usage: bash scripts/render_all.sh SOURCE_JSON "$OUTPUT_DIR" [html,txt,md,hwpx]
set -euo pipefail
# Windows 콘솔·파이프(cp949)에서도 한국어 메시지와 파일 목록이 깨지지 않게 한다.
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8

json="${1:?usage: render_all.sh SOURCE_JSON OUTPUT_DIR [FORMATS]}"
outdir="${2:?usage: render_all.sh SOURCE_JSON OUTPUT_DIR [FORMATS]}"
# 출력 형식: 쉼표 목록. 기본은 html·txt·md, hwpx는 요청할 때만 (예: html,txt,md,hwpx).
formats="${3:-html,txt,md}"
here="$(cd "$(dirname "$0")" && pwd)"
# Python 3 해석기 — python.org 설치본 Windows에는 python3가 없을 수 있다.
PY=""
for cand in python3 python; do
  if command -v "$cand" >/dev/null 2>&1 && "$cand" -c 'import sys; sys.exit(sys.version_info < (3, 8))' 2>/dev/null; then
    PY="$cand"; break
  fi
done
if [ -z "$PY" ]; then
  echo "error: Python 3를 찾을 수 없음 — 문서를 만들려면 Python 3(3.8 이상)가 필요하다" >&2
  exit 3
fi

text_formats=""
want_hwpx=0
parsed=""
IFS=',' read -r -a requested <<< "$formats"
for f in "${requested[@]}"; do
  f="$(echo "$f" | tr -d '[:space:]')"
  case "$f" in
    html|txt|md) text_formats="${text_formats:+$text_formats,}$f"; parsed="$parsed,$f" ;;
    hwpx) want_hwpx=1; parsed="$parsed,hwpx" ;;
    "") ;;
    *) echo "error: unknown format '$f' — use html, txt, md, hwpx" >&2; exit 2 ;;
  esac
done
if [ -z "$text_formats" ] && [ "$want_hwpx" -eq 0 ]; then
  echo "error: no output format requested" >&2; exit 2
fi

mkdir -p "$outdir"
# 문서별 출력 파일명(정제된 id) — 게이트·한글 엔진은 이번 실행에서 쓴 파일만 다룬다.
# 목록을 못 얻으면(JSON 오류·id 중복·수준 불일치 등) 여기서 멈춘다 — 빈 목록으로 진행하면
# 게이트와 한글 재저장이 출력 폴더의 모든 hwpx로 번진다.
if ! stems="$("$PY" "$here/render_documents.py" "$json" --list-ids)"; then
  exit 1
fi
stems="$(printf '%s' "$stems" | tr -d '\r')"
if [ -n "$text_formats" ]; then
  "$PY" "$here/render_documents.py" "$json" --outdir "$outdir" --formats "$text_formats"
fi
if [ "$want_hwpx" -eq 1 ]; then
  "$PY" "$here/render_lesson_hwpx.py" "$json" --outdir "$outdir"
  # 최소 품질 게이트: 구조·인코딩·영어 크롬·마크다운 리터럴. 실패하면 여기서 멈춘다 —
  # 게이트에 걸린 산출물은 교사에게 전달하지 않는다. (전체 검사는 저장소의
  # tests/check_hwpx_quality.py — hwpx-quality-loop 참고.)
  # shellcheck disable=SC2086  # stems는 [A-Za-z0-9_-]만 — 단어 분리가 안전하다
  "$PY" "$here/check_hwpx_min.py" "$outdir" $stems
  # 출력 엔진: 설치된 한글이 기본(HWPX_ENGINE=auto) — 한글로 열어 다시 저장한다.
  # 한글이 없거나 실패하면 위에서 게이트를 통과한 Python 산출물을 그대로 쓴다.
  # shellcheck disable=SC2086
  "$PY" "$here/hancom_engine.py" "$outdir" $stems --engine "${HWPX_ENGINE:-auto}"
fi

# 이전 실행의 잔여물(문서를 빼거나 이름을 바꾼 뒤, 또는 이번에 요청하지 않은 형식)은
# 지우지 않고 알린다 — 이번 산출물로 착각해 교사에게 제시하는 일을 막는다.
for f in "$outdir"/*.html "$outdir"/*.txt "$outdir"/*.md "$outdir"/*.hwpx; do
  [ -n "$stems" ] && [ -e "$f" ] || continue
  name="$(basename "$f")"
  ext="${name##*.}"
  stem="${name%.*}"
  case "$parsed," in *",$ext,"*) ;; *) stem="" ;; esac
  case " $(echo $stems) " in
    *" $stem "*) ;;
    *) echo "warning: 이번 실행에서 만들지 않은 이전 파일: $name — 교사에게 제시하지 말 것" >&2 ;;
  esac
done

# Persist the source JSON alongside the rendered artifacts so later revision
# turns can re-render from it (same file name as the source — lesson.json or
# differentiation.json; copying a file onto itself is harmless here).
cp "$json" "$outdir/$(basename "$json")" 2>/dev/null || true

# Delivery guarantee: when $OUTPUT_DIR is set and the render went elsewhere
# (a staging dir like /tmp/out), mirror EVERYTHING into $OUTPUT_DIR too.
# Revision turns re-render from the source JSON that lands there;
# hand-copying a subset there is the failure this removes.
if [ -n "${OUTPUT_DIR:-}" ] && [ "$(cd "$outdir" && pwd)" != "$(mkdir -p "$OUTPUT_DIR" && cd "$OUTPUT_DIR" && pwd)" ]; then
  cp -R "$outdir"/. "$OUTPUT_DIR"/
fi
