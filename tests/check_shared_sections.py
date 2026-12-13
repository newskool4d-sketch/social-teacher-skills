# SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
# SPDX-License-Identifier: Apache-2.0
"""두 스킬이 각자 동봉한 참조 문서의 공유 구간이 같은지 검사한다.

사용: python tests/check_shared_sections.py   (저장소 루트에서)

참조 문서는 스킬마다 한 벌씩 들어 있어(설치된 플러그인에서 스킬은 자기 폴더만 읽는다) 손으로
고치다 보면 한쪽만 바뀐다. 두 사본에 같아야 하는 구간을
    <!-- shared:NAME … -->
    …
    <!-- /shared:NAME -->
으로 감싸 두고, 여기서 두 사본의 같은 이름 구간을 비교한다. 다음은 실패다:
  - 같은 이름 구간의 내용이 다름
  - 한쪽 사본에만 있는 이름, 같은 파일 안의 중복 이름, 열고 닫힘이 맞지 않는 표식
  - 닫는 표식이 문장 중간에 놓임 — 문장의 뒷부분이 비교에서 빠져 사본끼리 갈라진다
  - 표식이 하나도 없음(검사가 조용히 아무것도 안 보는 상태)
표준 라이브러리 전용.
"""
import difflib
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ("plugin/skills/ko12-lesson-planning", "plugin/skills/ko12-lesson-differentiation")
FILES = ("SKILL.md", "references/social.md", "references/history.md",
         "references/curriculum-kr-mcp.md")
# 목록 항목 안에 들어간 구간은 들여쓰기가 다르다 — 표식 앞 공백을 허용하고, 내용은 공통 들여쓰기를
# 걷어 낸 뒤 비교한다.
OPEN = re.compile(r"^\s*<!-- shared:([a-z0-9-]+)\b.*-->\s*$")
CLOSE = re.compile(r"^\s*<!-- /shared:([a-z0-9-]+) -->\s*$")
# 구간의 마지막 줄은 문장·표·코드 펜스의 끝이어야 한다.
COMPLETE = re.compile(r"[.)|`:]$")


def sections(path: Path):
    """{이름: 내용} — 표식 오류는 ValueError."""
    lines = path.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
    out, cur, buf = {}, None, []
    for no, ln in enumerate(lines, 1):
        m_open, m_close = OPEN.match(ln), CLOSE.match(ln)
        if m_open:
            if cur:
                raise ValueError(f"{path}:{no}: '{cur}'이 닫히기 전에 '{m_open.group(1)}'이 열림")
            cur, buf = m_open.group(1), []
            if cur in out:
                raise ValueError(f"{path}:{no}: 이름 중복 '{cur}'")
        elif m_close:
            if m_close.group(1) != cur:
                raise ValueError(f"{path}:{no}: 닫는 표식 '{m_close.group(1)}'이 열린 '{cur}'과 다름")
            last = next((b.rstrip() for b in reversed(buf) if b.strip()), "")
            if not COMPLETE.search(last):
                raise ValueError(f"{path}:{no}: '{cur}'이 문장 중간에서 닫힘 — …{last[-30:]}")
            out[cur], cur = textwrap.dedent("\n".join(buf)), None
        elif cur:
            buf.append(ln)
    if cur:
        raise ValueError(f"{path}: '{cur}'이 닫히지 않음")
    return out


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    fails, total = [], 0
    for rel in FILES:
        a_path, b_path = (ROOT / s / rel for s in SKILLS)
        try:
            a, b = sections(a_path), sections(b_path)
        except ValueError as e:
            fails.append(str(e))
            continue
        for name in sorted(set(a) ^ set(b)):
            only = SKILLS[0] if name in a else SKILLS[1]
            fails.append(f"{rel}: '{name}'이 {only.split('/')[-1]}에만 있음")
        for name in sorted(set(a) & set(b)):
            total += 1
            if a[name] != b[name]:
                diff = "\n".join(list(difflib.unified_diff(
                    a[name].split("\n"), b[name].split("\n"), "planning", "differentiation",
                    lineterm="", n=0))[:12])
                fails.append(f"{rel}: '{name}' 내용이 다름\n{diff}")
            else:
                print(f"[PASS] {rel} — {name}")
    if total == 0:
        fails.append("공유 표식이 하나도 없음")
    if fails:
        print("\n공유 구간 FAIL:\n  " + "\n  ".join(fails))
        return 1
    print(f"\n공유 구간 {total}개 — 두 사본 일치")
    return 0


if __name__ == "__main__":
    sys.exit(main())
