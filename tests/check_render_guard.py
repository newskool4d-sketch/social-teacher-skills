# SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
# SPDX-License-Identifier: Apache-2.0
"""렌더러 구조 검증 회귀 검사.

사용: python tests/check_render_guard.py   (저장소 루트에서)

오타 난 블록 type·키(블록·카드·facet·섹션·문서), 잘못된 값 타입이 든 lesson.json은 파일을 하나도 쓰지 않고
`error:`로 멈춰야 한다 — 예전에는 해당 블록이 종료코드 0으로 조용히 사라져 답란·자료가
빠진 학습지가 나갔다. null 값과 문자열·블록 혼합 목록은 'None'이나 Python 표현을 찍지
않고 렌더되어야 한다. 표준 라이브러리 전용.
"""
from __future__ import annotations

import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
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


def tiered(plan_keys, sheet_keys=("t1", "t2")):
    """수업 설계 패키지에 수준별 학습지 3종을 더한다 — lesson_plan이 끌어 쓰는 과제는 plan_keys."""
    def mutate(d):
        d["shared"].update({"t1": "과제 하나", "t2": "과제 둘"})
        refs = lambda keys: [{"type": "from_shared", "key": k} for k in keys]
        blocks(d).extend(refs(plan_keys))
        d["documents"] += [{"id": f"worksheet_group_{g}", "audience": "student", "title": "학습지",
                            "sections": [{"heading": "과제", "blocks": refs(sheet_keys)}]}
                           for g in "abc"]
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
    # 모르는 키 — 내용이 든 채 조용히 버려지던 자리
    "facet_typo_students": shared_ref({"teacher": "교사 대본", "students": "자료를 읽고 쓰시오"}),
    "card_item_key_typo": add({"type": "cards", "items": [{"heading": "이해함", "body": "근거"}]}),
    "callout_title_key": add({"type": "callout", "kind": "teacher-note", "title": "주의",
                              "text": "본문"}),
    "source_card_source_key": add({"type": "source_card", "title": "표", "source": "통계청",
                                   "excerpt": "자료"}),
    "table_header_typo": add({"type": "table", "header": ["연도"], "rows": [["1987"]]}),
    "phase_duration_key": add({"type": "phase_header", "name": "도입", "duration": 5}),
    "answer_box_text_key": add({"type": "answer_box", "text": "여기에 쓰시오"}),
    "columns_label_key": add({"type": "columns", "label": "견주기", "left": [], "right": []}),
    "nested_group_key_typo": add({"type": "group", "blocks": [
        {"type": "paragraph", "text": "본문", "titel": "제목"}]}),
    "from_shared_key_typo": lambda d: (d["shared"].__setitem__("zz", "본문"), blocks(d).append(
        {"type": "from_shared", "key": "zz", "labels": "1"})),
    "shared_text_extra_key": shared_ref({"title": "제목", "text": "본문"}),
    "doc_footer_key": lambda d: d["documents"][0].__setitem__("footer", "학습맵 미연결"),
    "section_title_key": rename("section", "heading", "title"),
    "lesson_plan_missing_task": tiered(("t1",)),
    "hwpx_facet_typo": shared_ref({"teacher": "교사 대본", "students": "자료를 읽고 쓰시오"}),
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
    # 스키마의 선택 키·렌더러가 받아 주는 옛 키, 값이 빈 모르는 키는 멈추지 않는다
    blocks(d).extend([
        {"type": "callout", "style": "note", "label": "메모", "body": "본문ZZ6"},
        {"type": "fill_table", "cols": 2, "blank_rows": 1},
        {"type": "paragraph", "text": "본문ZZ7", "label": None, "items": []},
    ])
    d["documents"][0]["footer_note"] = "푸터ZZ8"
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
            "내용 8건 모두 출력": all(f"ZZ{i}" in text for i in range(1, 9)),
        }
        # 같은 입력을 hwpx로도 렌더해 표 셀의 null이 'None'으로 찍히지 않는지 본다.
        rc_h, err_h, _, _, _ = run(tmp, "tolerated_hwpx", tolerated, "hwpx")
        sys.path.insert(0, str(ROOT / "tests"))
        from check_lesson import hwpx_text
        hx = "".join(hwpx_text(p) for p in (tmp / "tolerated_hwpx").glob("*.hwpx"))
        checks["hwpx 렌더 성공"] = rc_h == 0 and bool(hx)
        checks["hwpx에 None·Python 표현 없음"] = not any(t in hx for t in ("None", "{'", "['"))
        checks["hwpx에 내용 8건 모두 출력"] = all(f"ZZ{i}" in hx for i in range(1, 9))
        sys.path.insert(0, str(SCRIPTS))
        from lesson_common import _str_list, grade_number, strip_control
        checks["목록 자리의 문자열을 쪼개지 않음"] = _str_list("교과서, 지도") == ["교과서, 지도"]
        grades = {"중학교 2학년": 8, "고1": 10, "초등학교 4학년": 4,
                  "Grade 9 · 중학교 3학년": 9, "2022 개정 중학교 3학년": 9,
                  "중등 3학년": 9, "고등 1학년": 10, "중학교 사회 2학년": 8,
                  "고등학교 통합사회1 1학년": 10, "고등학교 2·3학년": 11, "초등 5~6학년": 5,
                  "4학년": 4, "통합사회1": None, "2학년": None}
        for raw, want in grades.items():
            checks[f"학년 파싱 {raw!r} → {want}"] = grade_number({"grade": raw}) == want
        checks["XML 금지 문자 제거"] = strip_control("가\uffff나\x01") == "가나"
        from lesson_common import md_tokens
        checks["곱셈 별표를 기울임으로 삼키지 않음"] = (
            "".join(t for t, _ in md_tokens("P*Q, 2*3=6")) == "P*Q, 2*3=6"
            and any(a.get("italic") for _, a in md_tokens("이것은 *강조* 다")))

        # 같은 글이 html·txt·md·hwpx에서 같은 글자로 나와야 한다 — 규칙을 한 형식만 고치는 일을 막는다
        formula = "총수입은 P*Q이고 이윤은 P*Q-C이다. *강조*와 **굵은 *기울임* 글**"
        run_args = add({"type": "paragraph", "text": formula})
        _, _, _, f_txt, f_html = run(tmp, "formula", run_args)
        run(tmp, "formula_md", run_args, "md")
        f_md = (tmp / "formula_md" / "lesson_plan.md").read_text(encoding="utf-8")
        run(tmp, "formula_hwpx", run_args, "hwpx")
        f_hwpx = hwpx_text(tmp / "formula_hwpx" / "lesson_plan.hwpx")
        plain = "총수입은 P*Q이고 이윤은 P*Q-C이다."
        checks["곱셈 별표: html·txt·hwpx에 그대로"] = all(plain in t for t in (f_html, f_txt, f_hwpx))
        checks["곱셈 별표: md는 이스케이프"] = plain.replace("*", "\\*") in f_md
        checks["강조 표기: html 태그"] = ("<i>강조</i>" in f_html
                                     and "<b>굵은 <i>기울임</i> 글</b>" in f_html)

        # 답란 열 너비: 학생이 쓰는 열이 질문 열보다 좁으면 안 된다 — 웹 문서는 너비를 지정하지 않아
        # 브라우저가 빈 열을 가장 좁게 잡았다(실측 436px 대 121px).
        from lesson_common import Theme
        from render_lesson_html import render_block

        def cols(headers, rows, kind="table"):
            h = render_block({"type": kind, "headers": headers, "rows": rows}, Theme(None))
            return [float(w) for w in re.findall(r'<col style="width:([\d.]+)%">', h)]
        q = "이 기록은 누가 언제 어떤 사정에서 남겼나"
        for kind in ("table", "fill_table"):
            w = cols(["묻는 것", "사료 가", "사료 나"], [[q, "", ""], [q, "____", ""]], kind)
            checks[f"답란 열 너비({kind}): 빈 열이 질문 열보다 넓음"] = (
                len(w) == 3 and w[1] == w[2] > w[0] and abs(sum(w) - 100) < 0.5)
        w = cols(["견줄 점", "자료 가", "자료 나"], [[q, "예", "보기 글"], [q, "", ""]])
        checks["답란 열 너비: 보기가 든 열도 질문 열만큼"] = len(w) == 3 and min(w[1:]) >= w[0]
        w = cols(["조항", "정하고 있는 것"], [["①", ""], ["②", ""]])
        checks["답란 열 너비: 번호가 붙은 질문 열은 좁게"] = len(w) == 2 and w[1] > 2 * w[0]
        checks["답란 열 너비: 질문 머리글 아래 번호·이름표만 있으면 쓰는 칸"] = (
            cols(["어떻게 해결할까?", "이웃도 좋을까?"], [["①", ""], ["②", ""]]) == []
            and cols(["어디인가요?", "무슨 문제인가요?"], [["자료 가:", ""]]) == [])
        checks["답란 열 너비: 빈칸이 없거나 전부 빈 표는 그대로"] = (
            cols(["낱말", "뜻"], [["수요", "사려는 마음"]]) == []
            and cols(["모둠", "본 것"], [["", ""], ["", ""]]) == [])

        checks["html: 한국어 문서 표시·어절 단위 줄바꿈"] = (
            '<html lang="ko">' in f_html and "word-break:keep-all" in f_html)
        rc_t, err_t, _, _, _ = run(tmp, "tiered_ok", tiered(("t1", "t2")))
        checks["수준별 학습지와 수업안의 과제가 같으면 통과"] = rc_t == 0

        # 한글이 시간 초과 뒤 임시 파일을 잡고 있어도(삭제 실패) 예외 없이 실패 사유를 돌려줘야
        # auto 엔진이 Python 산출물로 폴백한다.
        import hancom_engine as he
        held = []

        def hang(cmd, **kw):
            held.append(Path(kw["env"]["HANCOM_JOB"]).parent)
            raise subprocess.TimeoutExpired(cmd, 1)

        def locked(*_a, **_k):
            raise PermissionError("다른 프로세스가 파일을 사용 중")
        saved = subprocess.run, os.unlink, os.rmdir
        subprocess.run, os.unlink, os.rmdir = hang, locked, locked
        try:
            status = he.resave([tmp / "formula_hwpx" / "lesson_plan.hwpx"])
        except OSError as e:
            status = {"": f"예외 {type(e).__name__}"}
        finally:
            subprocess.run, os.unlink, os.rmdir = saved
            for p in held:
                shutil.rmtree(p, ignore_errors=True)
        checks["한글 시간 초과 + 임시 파일 잠김 → 폴백"] = (
            len(status) == 1 and all("시간 초과" in v for v in status.values()))

        # 품질 검사기 F11: 한글은 저장할 때 표 전체 높이만 실제 배치값으로 바꾼다 — 그것은
        # 통과시키되, 내장 렌더러 산출물의 어긋남과 행 안의 셀 높이 불일치는 계속 잡는다.
        from check_hwpx_quality import Report, check_format
        built = tmp / "formula_hwpx" / "lesson_plan.hwpx"

        def f11(app=None, table=False, cell=False):
            out = tmp / "f11.hwpx"
            with zipfile.ZipFile(built) as src, zipfile.ZipFile(out, "w") as dst:
                for info in src.infolist():
                    body = src.read(info.filename).decode("utf-8")
                    if app and info.filename == "version.xml":
                        body = re.sub(r' application="[^"]*"', f' application="{app}"', body)
                    if info.filename == "Contents/section0.xml":
                        if table:   # 표의 hp:sz — 셀 크기는 hp:cellSz라 걸리지 않는다
                            body = re.sub(r'(<hp:sz [^>]*?height=")(\d+)',
                                          lambda m: m[1] + str(int(m[2]) + 777), body)
                        if cell:   # 둘째 칸 하나만 — 같은 행의 첫째 칸과 어긋난다
                            body = re.sub(r'(colAddr="1".*?<hp:cellSz [^>]*?height=")(\d+)',
                                          lambda m: m[1] + str(int(m[2]) + 777), body,
                                          count=1, flags=re.S)
                    dst.writestr(info.filename, body)
            rep = Report(out)
            with zipfile.ZipFile(out) as zf:
                check_format(zf, rep)
            return [m for m in rep.fails if m.startswith("F11")]
        hangul_app = "Hancom Office Hangul"
        checks["F11: 내장 산출물 통과"] = not f11()
        checks["F11: 내장 산출물의 표 높이 어긋남을 잡음"] = bool(f11(table=True))
        checks["F11: 모르는 프로그램이 저장한 파일도 검사"] = bool(f11("Other App", table=True))
        checks["F11: 한글이 바꾼 표 전체 높이는 통과"] = not f11(hangul_app, table=True)
        checks["F11: 한글 재저장본의 행 안 셀 높이 불일치를 잡음"] = any(
            "셀 높이 불일치" in m for m in f11(hangul_app, cell=True))

        # 품질 검사기 F4: 번호 붙은 제목과 인용문 속 번호("1. 법령을 위반하는 사항")는 목록이 아니다.
        # 진짜 목록·과제 번호의 내어쓰기가 사라지면 계속 잡는다.
        def numbered(d):
            d["documents"][0]["sections"][-1]["heading"] = "1. 들어가기 — 전체 활동"
            blocks(d).extend([
                {"type": "source_card", "title": "조문", "excerpt": "다음 사항은 제외한다.\n1. 법령을 위반하는 사항\n2. 세금"},
                {"type": "list", "ordered": True, "items": ["첫째 일", "둘째 일"]}])
            sheet = next(x for x in d["documents"] if x["id"] == "student_materials")
            sheet["sections"][-1]["blocks"].append({"type": "from_shared", "key": "q1", "label": "1"})
        run(tmp, "f4", numbered, "hwpx")

        def f4(flat=None, doc="lesson_plan"):
            out = tmp / "f4.hwpx"
            with zipfile.ZipFile(tmp / "f4" / f"{doc}.hwpx") as src, zipfile.ZipFile(out, "w") as dst:
                for info in src.infolist():
                    body = src.read(info.filename)
                    if flat and info.filename == "Contents/header.xml":
                        body = re.sub(rf'(<hh:paraPr id="{flat}".*?</hh:paraPr>)',
                                      lambda m: re.sub(r'(<hc:(?:intent|left) value=")-?\d+', r"\g<1>0", m[1]),
                                      body.decode("utf-8"), flags=re.S).encode("utf-8")
                    dst.writestr(info.filename, body)
            rep = Report(out)
            with zipfile.ZipFile(out) as zf:
                check_format(zf, rep)
            return [m for m in rep.fails if m.startswith("F4")]
        checks["F4: 번호 붙은 제목·인용문 속 번호는 통과"] = not f4()
        checks["F4: 목록의 내어쓰기가 사라지면 잡음"] = bool(f4(flat=5))
        checks["F4: 과제 번호의 내어쓰기가 사라지면 잡음"] = (
            not f4(doc="student_materials") and bool(f4(flat=12, doc="student_materials")))

        # 번호가 다른 라벨과 합쳐진 문단("1. 학생에게 보이는 과제: …")도 번호 항목이다.
        def merged(d):
            d["shared"]["k_list"] = {"type": "list", "label": "찾을 것", "items": ["가", "나"]}
            d["shared"]["k_fill"] = {"type": "fill_in", "label": "고른 말"}
            d["shared"]["k_year"] = {"type": "labeled", "label": "2026. 7. 1. 시행", "text": "조문"}
            blocks(d).extend([{"type": "from_shared", "key": "q1", "label": "1"},
                              {"type": "from_shared", "key": "k_list", "label": "2"},
                              {"type": "from_shared", "key": "k_fill", "label": "3"},
                              {"type": "from_shared", "key": "k_year"}])
        run(tmp, "f4m", merged, "hwpx")
        with zipfile.ZipFile(tmp / "f4m" / "lesson_plan.hwpx") as zf:
            sec = zf.read("Contents/section0.xml").decode("utf-8")
        pr = {re.sub(r"<[^>]+>", "", body)[:8]: ref for ref, body in
              re.findall(r'<hp:p paraPrIDRef="(\d+)"[^>]*>(.*?)</hp:p>', sec, re.S)}
        hang = {k: v for k, v in pr.items() if re.match(r"[123]\. (학생에|찾을|고른)", k)}
        checks["F4: 다른 라벨과 합쳐진 번호도 내어쓰기"] = (
            len(hang) == 3 and set(hang.values()) == {"12"})
        checks["F4: 날짜로 시작하는 라벨은 본문 그대로"] = pr.get("2026. 7.") == "0"

        # 차별화 검사: 심화 모둠만 자료 한 종을 더 받을 수 있다(R7 '추가 자료와 교차 검증').
        base_d = json.loads((ROOT / "pilot/middle-school/differentiation.json").read_text(encoding="utf-8"))
        ddir = tmp / "diff"
        ddir.mkdir()
        (ddir / "d.json").write_text(json.dumps(base_d, ensure_ascii=False), encoding="utf-8")
        subprocess.run([sys.executable, str(SCRIPTS / "render_documents.py"), str(ddir / "d.json"),
                        "--outdir", str(ddir), "--formats", "html,txt"], capture_output=True)

        def start_ok(extra, drop=False):
            d = copy.deepcopy(base_d)
            sheets = {x["id"]: x for x in d["documents"]}
            for sheet, keys in extra.items():
                for k in keys:
                    d["shared"].setdefault(k, d["shared"]["source_a"])
                    sheets[sheet]["sections"][-1]["blocks"].append({"type": "from_shared", "key": k})
            if drop:
                for s in sheets["worksheet_group_c"]["sections"]:
                    s["blocks"] = [b for b in s["blocks"] if b.get("key") != "source_b"]
            (ddir / "m.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "tests/check_differentiation.py"),
                                str(ddir / "m.json"), str(ddir)], capture_output=True, text=True,
                               encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
            return "출발점 ok" in r.stdout
        checks["출발점: 같은 자료면 통과"] = start_ok({})
        checks["출발점: 심화 모둠의 추가 자료 한 종은 통과"] = start_ok({"worksheet_group_c": ["source_x"]})
        checks["출발점: 심화 모둠의 추가 자료 두 종은 잡음"] = not start_ok(
            {"worksheet_group_c": ["source_x", "source_y"]})
        checks["출발점: 기초 모둠의 추가 자료는 잡음"] = not start_ok({"worksheet_group_a": ["source_x"]})
        checks["출발점: 심화 모둠에 공통 자료가 빠지면 잡음"] = not start_ok({}, drop=True)

        from lesson_common import ALIASES, BLOCK_TYPES, _BLOCK_KEYS
        checks["모든 블록 타입에 키 목록이 있음"] = (
            {ALIASES.get(t, t) for t in BLOCK_TYPES} == set(_BLOCK_KEYS))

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
