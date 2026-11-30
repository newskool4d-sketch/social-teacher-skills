#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 science-teacher-skills contributors
# SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
# SPDX-License-Identifier: Apache-2.0
"""판정 JSON을 루브릭 순서대로 접어 집계표와 무결성 검사를 낸다.

사용: python evals/runs/aggregate.py 2026-08-06            # 집계를 화면에만 출력
      python evals/runs/aggregate.py 2026-08-06 --write    # summary.md도 다시 쓴다

루브릭은 현재 트리의 CSV를 읽는다. 판정 뒤에 루브릭에 항목이 추가됐으면 그 칸은
'미판정'으로 세고 통과율에서 뺀다 — 과거 실행의 summary.md를 현재 루브릭으로 덮어쓰지
않도록 쓰기는 --write를 줄 때만 한다.
표준 라이브러리만 쓴다. 저장소 어디서 실행해도 동작하도록 이 파일 위치를 기준으로 경로를 푼다.
"""
import csv
import json
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
EVALS = os.path.dirname(HERE)
# 판정 파일이 "rubrics" 필드로 자기 루브릭을 선언하지 않던 초기 실행(2026-08-06
# 이전 형식) 호환용 기본값.
DEFAULT_RUBRICS = ["ko12-lesson-planning/rubrics/shared.csv",
                   "ko12-lesson-planning/rubrics/social.csv"]
MARK = {True: "○", False: "×", "skip": "–"}


def rubric_order(rubrics):
    order, meta = [], {}
    for rel in rubrics:
        if not os.path.exists(os.path.join(EVALS, rel)):
            # 과학판 시절 실행은 지금은 없는 루브릭(science.csv)을 가리킨다.
            sys.exit(f"루브릭 없음: {rel} — 이 실행은 현재 트리의 루브릭으로 재집계할 수 없다 "
                     "(당시 summary.md가 기록이다)")
        with open(os.path.join(EVALS, rel), encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                cid = row["ID"].strip()
                order.append(cid)
                meta[cid] = {
                    "criterion": row["Criterion"].strip(),
                    "conditional": row.get("Conditional", "").strip(),
                }
    return order, meta


def main():
    argv = [a for a in sys.argv[1:] if a != "--write"]
    write = "--write" in sys.argv[1:]
    run = argv[0] if argv else "2026-08-06"
    run_dir = os.path.join(HERE, run)
    files = sorted(f for f in os.listdir(run_dir) if f.startswith("verdicts-"))
    if not files:
        sys.exit(f"판정 파일 없음: {run_dir}")

    # 같은 날짜 디렉터리에 서로 다른 루브릭의 판정이 섞일 수 있다(예: planning과
    # hwpx-format). 판정 파일이 선언한 루브릭 목록별로 묶어 따로 집계한다.
    groups: dict[tuple, dict] = {}
    for fname in files:
        with open(os.path.join(run_dir, fname), encoding="utf-8") as f:
            data = json.load(f)
        key = tuple(data.get("rubrics") or DEFAULT_RUBRICS)
        name = data["package"].split("/")[-1]
        if fname.startswith("verdicts-hwpx-format-"):
            name = fname[len("verdicts-hwpx-format-"):-len(".json")]
        groups.setdefault(key, {})[name] = {v["id"]: v for v in data["verdicts"]}

    sections = []
    for rubrics, runs in groups.items():
        sections.append(aggregate_group(run, list(rubrics), runs))
    text = "\n".join(sections)
    if write:
        with open(os.path.join(run_dir, "summary.md"), "w", encoding="utf-8") as f:
            f.write(text)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    sys.stdout.write(text)


def aggregate_group(run, rubrics, runs):
    order, meta = rubric_order(rubrics)
    pkgs = list(runs)

    problems = []
    for p, vs in runs.items():
        for cid in sorted(set(vs) - set(order)):
            problems.append(f"{p}: 루브릭에 없는 ID {cid}")
        for cid in sorted(set(order) - set(vs)):
            problems.append(f"{p}: 미판정 {cid}")

    family = os.path.dirname(os.path.dirname(rubrics[0])) or rubrics[0]
    out = [f"# evals 실채점 집계 — {run} — {family}", ""]
    out.append(f"루브릭 {len(order)}항목 × 패키지 {len(pkgs)}종 = {len(order) * len(pkgs)}칸")
    out.append("무결성: " + ("OK — 전수 판정, 루브릭 외 ID 0" if not problems else "; ".join(problems)))
    out.append("")

    tot, per = Counter(), {p: Counter() for p in pkgs}
    fails = []
    for cid in order:
        for p in pkgs:
            v = runs[p].get(cid)
            if v is None:          # 판정 뒤에 루브릭에 추가된 항목 — 통과율에서 뺀다
                tot["미판정"] += 1
                per[p]["미판정"] += 1
                continue
            key = {True: "PASS", False: "FAIL"}.get(v["pass"], "skip")
            tot[key] += 1
            per[p][key] += 1
            if key == "FAIL":
                fails.append((cid, p, v.get("verified", "UNVERIFIED"), v["explanation"]))

    scored = tot["PASS"] + tot["FAIL"]
    rate = f"{100 * tot['PASS'] / scored:.1f}%" if scored else "채점 칸 없음"
    out.append(f"PASS {tot['PASS']} / FAIL {tot['FAIL']} / skip {tot['skip']}"
               + (f" / 미판정 {tot['미판정']}" if tot["미판정"] else "")
               + f" — 채점 칸 기준 통과율 {tot['PASS']}/{scored} = {rate}")
    out.append("")
    for p in pkgs:
        c = per[p]
        s = c["PASS"] + c["FAIL"]
        rate = f"{100 * c['PASS'] / s:.1f}%" if s else "채점 칸 없음"
        out.append(f"- {p}: {c['PASS']}/{s} ({rate}), skip {c['skip']}"
                   + (f", 미판정 {c['미판정']}" if c["미판정"] else ""))
    out.append("")

    out.append("## FAIL 전건")
    out.append("")
    if not fails:
        out.append("없음")
    for cid, p, verified, ex in fails:
        out.append(f"- **{cid} / {p}** [{verified}] — {meta[cid]['criterion']}")
        out.append(f"  - {ex}")
    out.append("")

    out.append("## 항목 × 패키지")
    out.append("")
    out.append("| ID | 항목 | " + " | ".join(pkgs) + " |")
    out.append("|---|---|" + "---|" * len(pkgs))
    for cid in order:
        cells = []
        for p in pkgs:
            m = MARK.get(runs[p][cid]["pass"], "?") if cid in runs[p] else "?"
            cells.append(f"**{m}**" if m == "×" else m)
        out.append(f"| {cid} | {meta[cid]['criterion'][:46]} | " + " | ".join(cells) + " |")
    out.append("")
    out.append("○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 "
               "(판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)")

    return "\n".join(out) + "\n"


if __name__ == "__main__":
    main()
