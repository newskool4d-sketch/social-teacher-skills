# SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
# SPDX-License-Identifier: Apache-2.0
"""렌더러 구조 검증 회귀 검사.

사용: python tests/check_render_guard.py   (저장소 루트에서)

오타 난 블록 type·키, 잘못된 값 타입이 든 lesson.json은 파일을 하나도 쓰지 않고
`error:`로 멈춰야 한다 — 예전에는 해당 블록이 종료코드 0으로 조용히 사라져 답란·자료가
빠진 학습지가 나갔다. null 값과 문자열·블록 혼합 목록은 'None'이나 Python 표현을 찍지
않고 렌더되어야 한다. 표준 라이브러리 전용.
"""
from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "plugin/skills/ko12-lesson-planning/scripts"
BASE = json.loads((ROOT / "plugin/skills/ko12-lesson-planning/references/example_lesson.json")
                  .read_text(encoding="utf-8"))


def run(tmp: Path, name: str, mutate, fmt: str = "txt,html"):
    data = copy.deepcopy(BASE)
    mutate(data)
    src = tmp / f"{name}.json"
    src.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    out = tmp / name
    # render_all.sh가 부르는 것과 같은 명령을 직접 부른다.
    cmd = ([sys.executable, str(SCRIPTS / "render_lesson_hwpx.py"), str(src),
            "--outdir", str(out)] if fmt == "hwpx" else
           [sys.executable, str(SCRIPTS / "render_documents.py"), str(src),
            "--outdir", str(out), "--formats", fmt])
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                       env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    files = sorted(p.name for p in out.glob("*.*")) if out.exists() else []
    read = lambda ext: "".join(p.read_text(encoding="utf-8") for p in out.glob(f"*.{ext}"))
    err = (r.stderr.strip().splitlines() or [""])[-1]
    return r.returncode, err, files, read("txt"), read("html")


def blocks(d):
    return d["documents"][0]["sections"][0]["blocks"]


def add(blk):
    return lambda d: blocks(d).append(blk)


def shared_ref(value):
    def mutate(d):
        d["shared"]["zz"] = value
        blocks(d).append({"type": "from_shared", "key": "zz"})
    return mutate


def rename(level: str, old: str, new: str):
    def mutate(d):
        target = d["documents"][0] if level == "doc" else d["documents"][0]["sections"][0]
        target[new] = target.pop(old)
    return mutate


MUST_FAIL = {
    "unknown_type_tabel": add({"type": "tabel", "headers": ["가"], "rows": [["핵심 자료"]]}),
    "unknown_type_timeline": add({"type": "timeline"}),
    "answer_box_typo": add({"type": "answerbox", "height_pt": 100}),
    "quote_content": add({"type": "quote", "content": "인용문"}),
    "paragraph_field_typo": add({"type": "paragraph", "txt": "오타"}),
    "sections_key_typo": rename("doc", "sections", "section"),
    "blocks_key_typo": rename("section", "blocks", "block"),
    "text_is_list": add({"type": "paragraph", "text": ["줄1", "줄2"]}),
    "item_is_dict": add({"type": "list", "items": [{"text": "항목"}]}),
    "cell_is_dict": add({"type": "table", "rows": [[{"a": 1}]]}),
    "shared_unparsable_dict": shared_ref({"prompt": "질문"}),
    "shared_typed_facet": shared_ref({"type": "task", "teacher": "교사", "student": "학생"}),
    "callout_kind_typo": add({"type": "callout", "kind": "studnet-task", "text": "본문"}),
    "block_without_type": add({"text": "타입 없음"}),
    "hwpx_unknown_type": add({"type": "image", "caption": "그림"}),
    "audience_missing": lambda d: d["documents"][1].pop("audience"),
    "audience_typo": lambda d: d["documents"][1].__setitem__("audience", "students"),
    "id_case_duplicate": lambda d: (d["documents"][0].__setitem__("id", "Plan"),
                                    d["documents"][1].__setitem__("id", "plan")),
}


def tolerated(d):
    blocks(d).extend([
        {"type": "paragraph", "text": None},
        {"type": "labeled", "label": None, "text": "본문ZZ1"},
        {"type": "table", "headers": ["가", None], "rows": [["값ZZ2", None]]},
    ])
    d["shared"]["zmix"] = ["지도를 보고 답하시오ZZ3.", {"type": "workspace"}]
    d["shared"]["znest"] = [{"type": "paragraph", "text": "앞ZZ4"},
                            {"type": "from_shared", "key": "zmix"}]
    blocks(d).append({"type": "from_shared", "key": "znest"})
    # 본문이 표로 시작해도 label은 남아야 한다
    blocks(d).append({"type": "labeled", "label": "자료ZZ5",
                      "text": "| 항목 | 값 |\n|---|---|\n| 가 | 1 |"})


def main() -> int:
    fails = 0
    with tempfile.TemporaryDirectory(prefix="render_guard_") as t:
        tmp = Path(t)
        for name, mutate in MUST_FAIL.items():
            fmt = "hwpx" if name.startswith("hwpx_") else "txt,html"
            rc, err, files, _, _ = run(tmp, name, mutate, fmt)
            ok = rc != 0 and not files and err.startswith("error:")
            fails += not ok
            print(f"[{'PASS' if ok else 'FAIL'}] {name}: rc={rc} files={len(files)} {err[:110]}")

        rc, err, _, text, html = run(tmp, "tolerated", tolerated)
        checks = {
            "렌더 성공": rc == 0,
            "txt에 None 없음": "None" not in text,
            "html에 None 없음": ">None<" not in html and "None:" not in html,
            "Python 표현 없음": "{'" not in text and "&#x27;type&#x27;" not in html,
            "내용 5건 모두 출력": all(f"ZZ{i}" in text for i in (1, 2, 3, 4, 5)),
        }
        # 같은 입력을 hwpx로도 렌더해 표 셀의 null이 'None'으로 찍히지 않는지 본다.
        rc_h, err_h, _, _, _ = run(tmp, "tolerated_hwpx", tolerated, "hwpx")
        sys.path.insert(0, str(ROOT / "tests"))
        from check_lesson import hwpx_text
        hx = "".join(hwpx_text(p) for p in (tmp / "tolerated_hwpx").glob("*.hwpx"))
        checks["hwpx 렌더 성공"] = rc_h == 0 and bool(hx)
        checks["hwpx에 None·Python 표현 없음"] = not any(t in hx for t in ("None", "{'", "['"))
        checks["hwpx에 내용 5건 모두 출력"] = all(f"ZZ{i}" in hx for i in (1, 2, 3, 4, 5))
        sys.path.insert(0, str(SCRIPTS))
        from lesson_common import _str_list, grade_number, strip_control
        checks["목록 자리의 문자열을 쪼개지 않음"] = _str_list("교과서, 지도") == ["교과서, 지도"]
        grades = {"중학교 2학년": 8, "고1": 10, "초등학교 4학년": 4,
                  "Grade 9 · 중학교 3학년": 9, "2022 개정 중학교 3학년": 9}
        for raw, want in grades.items():
            checks[f"학년 파싱 {raw!r} → {want}"] = grade_number({"grade": raw}) == want
        checks["XML 금지 문자 제거"] = strip_control("가\uffff나\x01") == "가나"
        from lesson_common import md_tokens
        checks["곱셈 별표를 기울임으로 삼키지 않음"] = (
            "".join(t for t, _ in md_tokens("P*Q, 2*3=6")) == "P*Q, 2*3=6"
            and any(a.get("italic") for _, a in md_tokens("이것은 *강조* 다")))

        # 입력 파일 형식: BOM은 받고, cp949·문법 오류는 한 줄 오류로
        def raw_run(name, data: bytes):
            src = tmp / f"{name}.json"
            src.write_bytes(data)
            r = subprocess.run([sys.executable, str(SCRIPTS / "render_documents.py"), str(src),
                                "--outdir", str(tmp / name), "--formats", "txt"],
                               capture_output=True, text=True, encoding="utf-8",
                               env=dict(os.environ, PYTHONIOENCODING="utf-8"))
            return r.returncode, r.stderr.strip()
        body = json.dumps(BASE, ensure_ascii=False)
        rc, _ = raw_run("bom", b"\xef\xbb\xbf" + body.encode("utf-8"))
        checks["UTF-8 BOM 입력 허용"] = rc == 0
        rc, e = raw_run("cp949", body.encode("cp949", errors="replace"))
        checks["cp949 입력은 한 줄 오류"] = rc == 1 and e.startswith("error:") and "Traceback" not in e
        rc, e = raw_run("syntax", body[:-5].encode("utf-8"))
        checks["JSON 문법 오류는 위치가 담긴 한 줄 오류"] = rc == 1 and "행" in e and "Traceback" not in e

        # 한글 id는 한글 파일명으로, 빈 표 행도 칸이 보이게
        def hangul(d):
            d["documents"][0]["id"] = "수업안"
            blocks(d).append({"type": "table", "headers": ["가", "나"], "rows": [None, []]})
        rc_k, _, files_k, _, html_k = run(tmp, "hangul", hangul, "html")
        checks["한글 id → 한글 파일명"] = rc_k == 0 and "수업안.html" in files_k
        checks["빈 표 행도 칸 렌더"] = "<tr></tr>" not in html_k

        # 최소 게이트(G6): 마크다운 잔존은 막고, 성취기준 코드 뒤 괄호는 통과시킨다
        from check_hwpx_min import check as gate
        def gate_errs(text):
            def mut(d):
                blocks(d).append({"type": "paragraph", "text": text})
            name = "gate_" + str(abs(hash(text)) % 10**8)
            run(tmp, name, mut, "hwpx")
            return [e for f in (tmp / name).glob("lesson_plan.hwpx") for e in gate(f)]
        checks["게이트: 성취기준 코드 뒤 괄호 통과"] = not gate_errs("[9역13-03](확인 필요) 원문을 본다.")
        for label, text in (("백틱", "`코드` 표기"), ("줄머리 #", "## 소제목"), ("<br>", "줄<br>바꿈"),
                            ("짝 없는 **", "**굵게 시작만"), ("링크", "[자료](https://example.org)")):
            checks[f"게이트: {label} 잔존을 막음"] = bool(gate_errs(text))
        for label, ok in checks.items():
            fails += not ok
            print(f"[{'PASS' if ok else 'FAIL'}] tolerated: {label}" + ("" if ok else f" {err}"))
    print(f"\n{len(MUST_FAIL) + len(checks)}건 검사, FAIL {fails}건")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
