# SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
# SPDX-License-Identifier: Apache-2.0
"""루브릭 CSV 형식 검사.

사용: python tests/check_rubrics.py   (저장소 루트에서)

검사: UTF-8(BOM 없음), 머리행 고정, ID 중복 없음, Bucket 값이 정해진 목록 안, Criterion과
What pass requires가 비어 있지 않음. 문면의 타당성은 보지 않는다. 표준 라이브러리 전용.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = ["ID", "Bucket", "Criterion", "What pass requires", "Notes", "Conditional"]
BUCKETS = {"P — Pedagogy", "R — Rigor", "O — Output / Formatting", "M — Model Scaffolding",
           "V — Visual", "L — Live Conversation"}


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    fails, n_rows = [], 0
    files = sorted((ROOT / "evals").glob("*/rubrics/*.csv"))
    if not files:
        fails.append("루브릭 CSV가 없음")
    seen = {}
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        raw = f.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            fails.append(f"{rel}: UTF-8 BOM이 있음 — 모든 루브릭은 BOM 없이")
        rows = list(csv.reader(raw.decode("utf-8-sig").splitlines()))
        if rows[0] != HEADER:
            fails.append(f"{rel}: 머리행이 다름 — {rows[0]}")
            continue
        for no, r in enumerate(rows[1:], 2):
            n_rows += 1
            if len(r) != len(HEADER):
                fails.append(f"{rel}:{no}: 열 수 {len(r)}")
                continue
            rid, bucket, crit, req = r[0], r[1], r[2], r[3]
            if (rel.split("/")[1], rid) in seen:
                fails.append(f"{rel}:{no}: ID 중복 {rid} (같은 스킬의 {seen[(rel.split('/')[1], rid)]})")
            seen[(rel.split("/")[1], rid)] = rel
            if bucket not in BUCKETS:
                fails.append(f"{rel}:{no}: Bucket {bucket!r}가 목록 밖")
            if not crit.strip() or not req.strip():
                fails.append(f"{rel}:{no}: Criterion 또는 What pass requires가 비어 있음")
    if fails:
        print("루브릭 FAIL:\n  " + "\n  ".join(fails))
        return 1
    print(f"루브릭 {len(files)}개 파일 · {n_rows}항목 — 형식 OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
