# SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
# SPDX-License-Identifier: Apache-2.0
"""차별화 패키지 DoD 검사.

사용: python tests/check_differentiation.py <differentiation.json> <outdir>
                                            [--lesson pilot/<p>/lesson.json]

검사 항목:
  1. 문서 구성 — teacher_plan 1 + worksheet_group_a/b/c 3, audience가 맞게 적힘
  2. 렌더 무결성 — 네 문서의 html·txt가 나왔고 U+FFFD 없음
  3. 공유 과제 — 세 학습지와 teacher_plan이 같은 tN 집합을 from_shared로 참조(1개 이상)
  4. 같은 출발점 — 세 학습지가 같은 사료·자료 키(source_*)와 같은 정리 문항 키를 끌어 씀.
     심화(worksheet_group_c)만 자료 한 종을 더 쓸 수 있다(R7 '추가 자료와 교차 검증')
  5. 시간 — teacher_plan의 phase_header minutes 합계 == shared.duration
  6. 교사용 내용 차단 — 학습지를 학생용으로 확장했을 때 teacher-note 콜아웃이 없음
  7. 성취기준 일치 — --lesson을 주면 그 수업의 standard_code·standard_text와 같음
표준 라이브러리 전용. 내용의 질(R1–R8)은 판정하지 않는다 — 구조와 정합만 본다.
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent
                       / "plugin/skills/ko12-lesson-differentiation/scripts"))
from lesson_common import btype, expand_document, resolve_callout_kind  # noqa: E402
from render_documents import build_doc  # noqa: E402

SHEETS = ("worksheet_group_a", "worksheet_group_b", "worksheet_group_c")


def walk_blocks(blocks):
    for b in blocks or []:
        if not isinstance(b, dict):
            continue
        yield b
        for key in ("blocks", "left", "right"):
            yield from walk_blocks(b.get(key))


def shared_keys(doc):
    return [str(b.get("key")) for s in doc.get("sections", [])
            for b in walk_blocks(s.get("blocks")) if b.get("type") == "from_shared"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("outdir")
    ap.add_argument("--lesson", default=None)
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    data = json.load(open(args.source, encoding="utf-8"))
    shared = data.get("shared") or {}
    docs = {str(d.get("id")): d for d in data.get("documents", [])}
    failures = []

    # 1. 문서 구성
    for doc_id, aud in (("teacher_plan", "teacher"),) + tuple((s, "student") for s in SHEETS):
        if doc_id not in docs:
            failures.append(f"[구성] 문서 없음: {doc_id}")
        elif docs[doc_id].get("audience") != aud:
            failures.append(f"[구성] {doc_id}의 audience가 {aud}가 아님: "
                            f"{docs[doc_id].get('audience')!r}")
    if failures:
        print("\n차별화 DoD FAIL:\n  " + "\n  ".join(failures))
        sys.exit(1)

    # 2. 렌더 무결성
    texts = {}
    for doc_id in docs:
        for ext in ("html", "txt"):
            path = os.path.join(args.outdir, f"{doc_id}.{ext}")
            if not (os.path.exists(path) and os.path.getsize(path) > 0):
                failures.append(f"[렌더] 누락 또는 빈 파일: {path}")
                continue
            body = open(path, encoding="utf-8").read()
            if "�" in body:
                failures.append(f"[렌더] 깨진 문자: {path}")
            if ext == "txt":
                texts[doc_id] = body
    if not failures:
        print(f"  렌더 ok: 문서 {len(docs)}종 html·txt")

    # 3. 공유 과제
    tasks = {d: {k for k in shared_keys(docs[d]) if re.fullmatch(r"t\d+", k)}
             for d in ("teacher_plan",) + SHEETS}
    ref = set().union(*(tasks[s] for s in SHEETS))
    if not ref:
        failures.append("[과제] 학습지가 공유 과제(tN)를 하나도 참조하지 않음")
    for d, keys in tasks.items():
        if ref - keys:
            failures.append(f"[과제] {d}에 없음: {', '.join(sorted(ref - keys))}")
    if ref and not any(f.startswith("[과제]") for f in failures):
        print(f"  과제 ok: {', '.join(sorted(ref))} — 학습지 3종과 teacher_plan이 같은 집합")

    # 4. 같은 출발점
    def start(d):
        keys = shared_keys(docs[d])
        return ({k for k in keys if k.startswith("source")},
                {k for k in keys if k in ("exit_ticket", "anchor_task")})
    base = start(SHEETS[1])
    for s in SHEETS:
        sources, closing = start(s)
        extra = sources - base[0] if s == "worksheet_group_c" else set()
        if (sources - extra, closing) != base or len(extra) > 1:
            failures.append(f"[출발점] {s}의 자료·정리 문항 키가 나 모둠 학습지와 다름: "
                            f"{sorted(start(s)[0] | start(s)[1])}")
    if not any(f.startswith("[출발점]") for f in failures):
        extra = start("worksheet_group_c")[0] - base[0]
        print("  출발점 ok: 세 학습지가 같은 자료·질문·정리 문항 키를 끌어 씀"
              + (f" (심화 추가 자료: {', '.join(extra)})" if extra else ""))

    # 5. 시간
    minutes = [b.get("minutes") for s in docs["teacher_plan"].get("sections", [])
               for b in walk_blocks(s.get("blocks")) if b.get("type") == "phase_header"]
    if any(not isinstance(m, int) or m <= 0 for m in minutes):
        failures.append(f"[시간] 단계 분이 양의 정수가 아님: {minutes}")
    elif sum(minutes) != shared.get("duration"):
        failures.append(f"[시간] 단계 합계 {sum(minutes)}분 != duration "
                        f"{shared.get('duration')}분 ({minutes})")
    else:
        print(f"  시간 ok: {' + '.join(map(str, minutes))} = {sum(minutes)}분")

    # 6. 교사용 내용 차단 — ✋ 글리프는 student-note와 같아 렌더본으로는 가를 수 없다.
    #    학생용으로 확장한 블록에서 teacher-note 콜아웃을 찾는다.
    def notes(blocks):
        for b in blocks:
            if btype(b) == "callout" and resolve_callout_kind(b) == "teacher-note":
                yield b
            for k in ("blocks", "left", "right"):
                yield from notes(b.get(k) or [])
    leaked = []
    for s in SHEETS:
        full = build_doc(data, docs[s])
        expanded = expand_document(full, full["audience"])
        if any(True for sec in expanded["sections"] for _ in notes(sec["blocks"])):
            leaked.append(s)
    if leaked:
        failures.append(f"[교사용 노출] 학습지에 교사 노트 콜아웃: {', '.join(leaked)}")
    else:
        print("  교사용 차단 ok: 학습지에 교사 노트 없음")

    # 7. 성취기준 일치
    if args.lesson:
        lesson = json.load(open(args.lesson, encoding="utf-8")).get("shared") or {}
        for key in ("standard_code", "standard_text"):
            if lesson.get(key) != shared.get(key):
                failures.append(f"[성취기준] {key}가 원본 수업과 다름\n"
                                f"    차별화: {shared.get(key)!r}\n    수업: {lesson.get(key)!r}")
        if not any(f.startswith("[성취기준]") for f in failures):
            print("  성취기준 ok: 원본 수업과 코드·원문 일치")

    if failures:
        print("\n차별화 DoD FAIL:\n  " + "\n  ".join(failures))
        sys.exit(1)
    print("\n차별화 DoD 체크리스트 통과")


if __name__ == "__main__":
    main()
