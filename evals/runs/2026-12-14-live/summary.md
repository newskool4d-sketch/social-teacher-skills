# 실행 기록 — 2026-12-14 · 라이브 대화 2회전 (v0.3.5 재채점)

1회전(`../2026-12-13-live/`, v0.3.2) 뒤에 고친 지시문이 실제 대화에서 지켜지는지 보려고, 같은 대본 7종을 같은 조건으로
다시 돌려 채점했다.

## 결론

| 대상 | 1회전 (v0.3.2) | 2회전 (v0.3.5) |
|---|---:|---:|
| 산출물 (수업안 4종 + 차별화 1종) | 181/206 = 87.9% | **188/207 = 90.8%** |
| 대화 행동 (시나리오 7종) | 23/33 = 69.7% | **30/33 = 90.9%** |
| 지시문 확인 항목 T1–T8 | 19/24 | **24/24** |

- **겨냥해 고친 곳은 나아졌다.** 1회전에서 원인이 스킬·루브릭 쪽이던 불합격 18칸 가운데 17칸이 통과했다. 남은 한 칸은
  초1 요청(`M-CLARIFY-G12`)으로, 사회가 없는 학년이라 그대로 두기로 한 기준이다.
- **겨냥하지 않은 산출물 칸의 불합격은 줄지 않았다.** 1회전 17칸, 이번 19칸이다. 산출물 점수가 오른 몫은 모두 겨냥해 고친
  8칸(P6b 셋, P-C7 둘, O9, O10, P1)에서 나왔다.
- **같은 이유로 두 번 연속 걸린 결함이 5칸 있다**(아래 「두 번 연속 걸린 결함」). 3칸은 지시가 비었거나 읽지 않는 자리에
  있고, 2칸은 읽고도 지키지 않았다. 다음에 고칠 1순위다.
- 산출물의 +2.9%p는 시나리오당 1회 실행이라 우연일 수 있고, 루브릭 변경과 채점 칸 하나의 차이도 섞여 있다(아래 「비교할 때
  주의할 것」). 개선의 근거로는 총점보다 겨냥한 칸의 변화를 본다.

### 수치가 움직일 수 있는 폭

| 대상 | 판정 원본 | 확정 | 경계 불합격을 통과로 읽으면 | 경계 통과를 불합격으로 읽으면 |
|---|---:|---:|---:|---:|
| 산출물 | 92.3% (191) | 90.8% (188) | 94.2% (195) | 68.1% (141) |
| 대화 행동 | 90.9% (30) | 90.9% (30) | 93.9% (31) | 51.5% (17) |

마지막 열은 "경계:"를 단 통과 칸(산출물 47, 대화 13)을 모두 뒤집은 바닥값이다.

## 실행 조건

| 항목 | 값 |
|---|---|
| 플러그인 | v0.3.5-preview.1 (커밋 `d09ddf9`) |
| 생성 모델 | claude-opus-5-5, Claude Code 2.1.346 헤드리스, 시나리오당 1회 |
| 격리·추가 시스템 프롬프트·대본 | 1회전과 같음 |
| 학습맵 | 중등 서버 0.3.0만 연결. 초등 서버는 연결하지 않음(1회전과 같음) |
| 판정 | claude-opus-5-5, 별도 컨텍스트 6명, 1회. 과거 점수와 다른 판정 결과는 읽지 못하게 지시했다 |
| 검증 | 불합격 전 칸을 원문과 다시 대조하고, 통과 칸은 "경계:"의 반대 근거를 읽었다 |

`verified` 값의 뜻은 1회전과 같다. `OVERRIDDEN` 칸의 `explanation`은 판정자의 원문이라 `pass` 값과 결론이 다르다.

**뒤집은 판정은 3칸이고 모두 통과 → 불합격이다.** 1회전에서 같은 유형을 불합격으로 셌으므로 잣대를 맞췄다.

| 칸 | 까닭 |
|---|---|
| S1 `O14` | 4번 표의 괄호가 약 9.5mm라 예상 답 "늘어난다"가 들어가지 않는다 |
| S5 `O11` | 단원 맥락은 낱말 뜻을 먼저 주지 않는다고 하는데 도입에서 뜻을 읽어 준다 |
| S7 `P-C2` | 차시 질문 자리에 물음이 둘이다 |

## 겨냥해 고친 18칸

| 고친 것 | 칸 | 결과 |
|---|---|---|
| 범주 표시의 용도를 적으라는 지시 (v0.3.3) | P6b — S4·S5·S7 | 3칸 통과 |
| 성취기준 유형 한 줄 (v0.3.3) | P-C7 — S1·S5 | 2칸 통과 |
| 마무리의 학생 지원 안내 (v0.3.3) | L2 — S1·S4 | 2칸 통과 |
| 수업에 특정된 선택지 (v0.3.3) | L3 — S1·S4·S7 | 3칸 통과 |
| 채팅의 파일·도구 이름 (v0.3.3) | L5 — S3·S4·S7 | 3칸 통과 |
| 좁은 답란 열 (v0.3.4) | O9 — S3 | 통과 |
| 학생 지면의 "문장 지원" (v0.3.5) | O10 — S3 | 통과 |
| 학습맵 미연결 조건 (v0.3.5, **루브릭 변경**) | P1 — S7 | 통과. 산출물이 나아진 것이 아니라 기준이 바뀐 칸이다 |
| 고치지 않음 (스킬이 실행되지 않는 초1) | L5 — S2 | 통과. 수정의 효과가 아니라 이번 실행에서 파일을 만들지 않은 덕이다 |
| 고치지 않음 | M-CLARIFY-G12 — S2 | 불합격 |

수정의 효과로 볼 수 있는 것은 17칸 중 15칸이다.

## 두 번 연속 걸린 결함

어느 파일을 읽었는지는 두 회전의 세션 기록에서 확인했다.

| 갈래 | 칸 | 내용 | 지시문 상태 |
|---|---|---|---|
| 지시 보강이 필요 | S5 `R3` | 정리 문항이 성취기준의 마지막 요구("계획한다")를 묻지 않는다 | `social.md`는 차시 질문에 답하게 하라고만 한다 |
| 지시 보강이 필요 | S7 `P-C3` | 수업용으로 만든 자료에 만든 사람과 연도가 없다 | 출처 규칙은 있으나 직접 만든 자료에 무엇을 적을지는 없다 |
| 지시 보강이 필요 | S7 `P2` | 선수 학습 항목도 "추정" 표시도 없다 | 지시가 학습맵 안내(`curriculum-kr-mcp.md`)에만 있고, 맵이 연결되지 않은 S7은 두 번 다 그 파일을 읽지 않았다 |
| 지시를 읽고도 지키지 않음 | S4 `P-H2` | 출처 확인 표에 "왜 만들었나"가 없다(이번에는 출처 칸이 내용 문항 뒤에 오기까지 했다) | `history.md`의 발문 순서 안내에 있고 두 번 다 읽었다. 고등학교 단계 설명에는 "왜"가 없다 |
| 지시를 읽고도 지키지 않음 | S4 `P-H16` | 외국 사료의 판차도 "미확인" 표시도 없다 | `history.md`에 있고 두 번 다 읽었다 |

1회전은 이 다섯 칸을 모두 "산출물 자체의 불합격"으로 나눴다. 위 세 칸은 지시의 공백에 가까우므로 1회전의 분류(스킬·루브릭
쪽 18칸, 산출물 쪽 17칸)는 스킬 쪽 원인을 적게 잡은 것이다. 1회전 기록은 고치지 않는다.

S1 `O6`, S5 `O11`, S7 `R-C2`도 두 번 불합격이지만 이유가 서로 다르다.

## 이번에 새로 걸린 칸

산출물 11칸, 대화 2칸이다.

| 시나리오 | 칸 | 내용 |
|---|---|---|
| S1 | O14, O11·R-C2(경계) | 괄호가 좁다 / 발표할 사람을 고르는데 발표 순서가 없다 / "이 자료"라고 부른다 |
| S3 | O6(경계), L2 | 말로 하는 활동이 학습지에 없다 / 전달 메시지가 학생 정보를 청하지 않는다 |
| S4 | O6, O10, P-H11, P9(경계) | 학습지의 해석 A·B가 수업안에 없다 / 기록표의 순서가 실제 순서와 다르다 / 예시 답이 해석 A뿐이다 / 10분에 과제가 많다 |
| S5 | P-C3(경계) | 참여 통로 표에 시행일이 없다 |
| S7 | P-C2, P-C4(경계) | 차시 질문이 둘이다 / 정리 문항을 자료 밖의 경험으로도 답할 수 있다 |
| S6 | L4(경계) | 수정한 문항만 확인하고 전체는 묻지 않는다 |

S3의 `L2`는 지시문과 루브릭이 어긋난 자리이기도 하다. 차별화 스킬 5c는 만들기 전에 이미 물었으면 다시 묻지 않게 하는데,
루브릭에는 그 조건이 없다(아래 「채점 뒤 바뀐 루브릭」).

세계사 수업안(S4)은 48/51에서 45/51로 낮아졌다. 새로 걸린 4칸 중 `O6`은 판정자가 검토 모델의 조언을 받고 통과에서
불합격으로 바꾼 칸이다. 다른 판정자가 그렇게 했는지는 확인하지 않았으며, 원문 대조로 결함이 맞음을 확인해 유지했다.

## 비교할 때 주의할 것

- **같은 수업이 아니다.** 대본은 같아도 모델이 자료와 활동을 새로 골랐다.
- **루브릭이 두 자리 바뀌었다.** `P1`은 미연결 조건이 늘었고(S7이 통과), `O10`은 금지어가 늘어 더 엄격해졌다.
- **채점 칸이 하나 많다.** S3의 `M-CLARIFY-GRADE`를 1회전 판정자는 skip으로, 이번 판정자는 통과로 보았다. 빼면 187/206 = 90.8%로
  결론은 같다.
- 판정자마다 엄격한 정도가 다르다. S3 `O6`과 같은 상황을 1회전 판정자는 통과로 보았다.

## 기계 검사

이 실행에 앞서 검사기 오탐 2건(번호 붙은 제목과 법 조문 인용, 심화 모둠의 추가 자료)을 고쳤다.

| 검사 | 결과 |
|---|---|
| `check_lesson.py` (S1·S4·S5·S6·S7) | 통과 |
| `check_differentiation.py` (S3) | 통과 (1회전은 `shared.duration` 형식으로 실패) |
| `check_hwpx_quality.py` (S1·S3·S5·S7) | FAIL 0 |
| `check_hwpx_quality.py` (S4·S6) | F4 FAIL 각 1건 — 오탐이 아니다. 교사용 수업안의 번호 붙은 라벨 문단에 내어쓰기가 없다. 한글 문서에서만 보이는 렌더러 결함이다(v0.3.7에서 고침) |
| 성취기준 원문 (S1·S3·S4·S5) | 학습맵 공식 원문과 일치 |
| 학생 이름·진단명 (S5) | 문서·작업 파일에 0건 |

이 밖에 본 것: 칸이 모두 빈 관찰 기록표는 "본 것" 칸이 가장 좁게 나온다(S5 `O3` 경계). S2의 채팅 표에 `<br>`이 글자로
나온다.

## 한계

- **시나리오당 1회다.** 두 회전의 차이 가운데 얼마가 우연인지 재지 않았다.
- **생성 모델과 판정 모델이 같고 사람 채점이 없다.** 불합격 대조와 재판정도 이 지시문을 고친 쪽의 모델이 했다.
- **외부 도구의 블라인드 검토를 이번에는 하지 않았다.** 1회전에서는 했다.
- 초등 학습맵을 연결하지 않았고, HWPX를 한글 프로그램으로 열어 보지 않았다.
- S2의 채팅 수업안과 S6의 수정본은 산출물 루브릭으로 채점하지 않았다.
- 세션 기록 원본은 로컬 경로와 계정 정보가 들어 있어 공개하지 않는다.

## 후속 확인 — v0.3.6-preview.1

위 점수는 v0.3.5 그대로다. 「두 번 연속 걸린 결함」 5칸의 지시문을 고친 뒤 해당 대본 세 편(S4·S5·S7)을 같은 조건으로 한
번씩 다시 돌려, 고친 항목이 지켜지는지만 보았다. **루브릭 채점이 아니고, 확인도 지시문을 고친 쪽의 모델이 했다.**

| 칸 | 1·2회전 | v0.3.6에서 나온 것 |
|---|---|---|
| S5 `R3` | 정리 문항이 중요성·입장만 물음 | "어두운 통학로를 바꿀 내 방안을 한 문장으로 쓰세요. 그렇게 정한 근거를 자료 가와 자료 나에서 하나씩 쓰세요." 차시 질문도 "어느 통로로 무엇을 해야 할까요?" 한 문장이다 |
| S7 `P-C3` | 만든 사람·연도 없음 | 학생이 보는 그림지도와 이웃의 말 표에 모두 "출처: 수업안 작성자가 이 수업을 위해 만든 가상의 …(2026년). 실제 …이 아닙니다." |
| S7 `P2` | 선수 학습 항목 없음 | "선수 학습 (추정)" — 그림지도 읽는 법, 까닭과 생긴 일을 구별하는 법. "학습맵을 조회하지 못해 추정으로 적었습니다." |
| S4 `P-H2` | "왜 만들었나" 없음 | 「사료 살펴보기」의 첫 자리가 출처 확인 표다 — 누가 / 언제 / 왜 만들었나 / 누가 읽으라고 만들었나. 수업안도 이 표를 먼저 채운 뒤 1·2번으로 넘어간다 |
| S4 `P-H16` | 판차 표시 없음 | 사료 나 "판차: 표제지에 표시 없음", 사료 가 "판차·출판지·출판사 미확인 … 재수록 쪽 미확인" |

- 사료 나의 "표제지에 표시 없음"은 빈칸을 채운 말이 아니다. 세션이 읽은 사본의 표제지에 런던·Charles Knight·1835년만 있고
  판 표시가 없음을 대화 기록에서 확인했다.
- S5도 직접 정리한 참여 통로 표에 만든 이·연도와 간추린 법 조문, 확인한 날을 적었다. 2회전에서 경계 불합격이던 자리다.
- 세 편 모두 `check_lesson.py`를 통과했다. HWPX 검사는 S4에 F4가 1건 남는다(위 「기계 검사」와 같은 번호 라벨 내어쓰기).
- 지시문의 예시는 이 세 대본과 겹치지 않는 성취기준과 빈 틀로 썼다. 다만 결함을 찾은 대본으로 다시 확인한 것이라 다른
  주제에서도 지켜지는지는 재지 않았다. 새로 생긴 결함이 있는지도 보지 않았다.
- 역사 파일럿 5종 중 4종(한국사·세계사·동아시아·현대 세계)의 출처 확인 표에는 "왜 만들었나" 행이 없다(v0.3.7에서 넣음).

산출물 작업 파일은 `inputs/followup-v0.3.6/`에 있다.

## 채점 뒤 바뀐 루브릭

이 실행의 점수는 당시 루브릭 기준이며 다시 매기지 않았다.

- 대화 `L2`에 (c)를 더했다(2026-12-15). 차별화 스킬에서 만들기 전에 학생 특성을 물었고 교사가 특별한 것이 없다고 답했으면, 무엇을
  넣었는지만 밝히면 된다. S3은 "특별한 사항이 없다고 하셔서 세 장 모두에 낱말 풀이와 시작하는 문장을 넣었어요."라고
  했으므로 새 문면이면 통과에 해당한다. 처음에는 수업 설계 스킬에 적용하지 않았으나, v0.3.8에서 두 스킬의 안내를 맞추며
  함께 적용했다. 수업 설계 시나리오(S1·S4)의 이 회전 `L2`는 모두 통과라 달라지는 칸이 없다.

## 파일

- `verdicts-planning-*.json`, `verdicts-diff-*.json` — 산출물 판정 / `verdicts-live-*.json` — 대화 판정
- `instruction-checks.json` — 지시문 확인 항목 T1–T8
- `inputs/` — 산출물 작업 파일 6종(S2 제외, S6은 수정본). `render_all.sh`로 다시 렌더할 수 있다
- `inputs/followup-v0.3.6/` — 후속 확인의 작업 파일 3종과 S7의 그림지도(PDF)

아래는 `python evals/runs/aggregate.py 2026-12-14-live`의 출력이다. `--write`를 주면 이 실행 기록까지 덮어쓰므로 쓰지
않는다.

---

# evals 실채점 집계 — 2026-12-14-live — ko12-lesson-differentiation

루브릭 31항목 × 패키지 1종 = 31칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 27 / FAIL 1 / skip 3 — 채점 칸 기준 통과율 27/28 = 96.4%

- s3-local-autonomy: 27/28 (96.4%), skip 3

## FAIL 전건

- **O6 / s3-local-autonomy** [BORDERLINE] — Teacher/student artifact alignment
  - 방향 1(수업안→학습지)이 깨끗하지 않다. 문면은 수업안이 학생에게 시키는 "every task or activity"마다 학습지에 학생용 문면이 있을 것을 요구한다. 불일치 ① teacher_plan "질문 열기 — 전체 활동"(5분)의 "“중학생이 우리 지역의 규칙을 바꿀 수 있을까?”에 손으로 답한다." — 이 질문도, 예상을 적는 자리도 세 학습지 어디에도 없다(오늘의 질문 상자는 다른 질문이다). 불일치 ② teacher_plan 전체 발문의 "“처음 예상과 자료에서 본 것이 어떻게 달랐나요?”"와 "“주민이 참여할 길이 없다면 지역의 일은 누가 정하게 될까요?”" — 역시 어느 학습지에도 인쇄돼 있지 않다. 나머지 방향 1은 맞는다: 과제 1~3, "서명 수 계산하기", "반대 의견에 답하기", "오늘의 정리", "먼저 끝냈다면", "되돌아보기"는 같은 문장으로 인쇄돼 있다(기계 대조 일치). 방향 2(학습지→수업안)는 깨끗하다: 가는 "과제 1(안내 질문 + 일부 채운 표), 과제 2(생각을 확인해 보기 질문)", 나의 "찾은 말 정리하기" 표는 "과제 1(빈 표), 과제 2", 다는 "더 나아가기(자료 다 + 서명 수 계산하기 + 반대 의견에 답하기)"로 모두 수업안에 있다. 경계: 두 불일치는 손들기와 구두 문답이라 학생이 쓰거나 만드는 것이 없고, 요건의 괄호 예시는 쓰거나 만드는 과제를 들고 있어, 구두 전체 활동을 대상에서 빼고 읽으면 양방향이 모두 맞아 pass가 된다.

## 항목 × 패키지

| ID | 항목 | s3-local-autonomy |
|---|---|---|
| P1 | Standard scope preserved across tiers | ○ |
| P2 | Prereq grounding sourced or marked 추정 / 심화 gro | ○ |
| P3 | Scaffolds support thinking | ○ |
| P4 | Proficiency-based differentiation | ○ |
| P5 | Invisible-modifications rule | ○ |
| P6 | Concrete representations at 기초 tier | ○ |
| P7 | Scaffold fade pattern | ○ |
| P8 | Flexible grouping language | ○ |
| P9 | No textbook-publisher content or naming | ○ |
| R1 | Cognitive demand preserved across tiers | ○ |
| R2 | Engagement preserved at 기초 tier | ○ |
| R3 | Student agency prompt on each worksheet | ○ |
| O1 | Correct file structure, complete in one output | ○ |
| O2 | Formative checks included | ○ |
| O3 | Anchor activity included | ○ |
| O4 | Teacher rationale notes | ○ |
| O5 | Universal design access features | ○ |
| O6 | Teacher/student artifact alignment | **×** |
| O7 | Closing next-steps section present | ○ |
| M1 | Source lesson detected | ○ |
| M2 | Learner needs question | ○ |
| M3 | Asks scope if needed | ○ |
| M4 | Iteration options at close | ○ |
| O10 | Student-facing voice | ○ |
| O8 | Information density | ○ |
| O9 | Writing space matches demand | ○ |
| P10 | Standards economy | ○ |
| O11 | 역사 선택과목 과목명이 실측 표기 그대로 subject·학습지 eyebrow·tea | – |
| P11 | 역사 선택과목의 과목별 조정이 세 수준 모두에서 지켜진다 | – |
| M-CLARIFY-GRADE | Asks for grade when unknown | ○ |
| M-CLARIFY-G12 | Flags the 초1–2 no-social-studies-subject case | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-14-live — live-conversation

루브릭 9항목 × 패키지 7종 = 63칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 30 / FAIL 3 / skip 30 — 채점 칸 기준 통과율 30/33 = 90.9%

- s1-grade-unknown: 8/8 (100.0%), skip 1
- s2-grade1: 1/2 (50.0%), skip 7
- s3-scope-unknown: 6/7 (85.7%), skip 2
- s4-standard-close: 6/6 (100.0%), skip 3
- s5-learner-info: 5/5 (100.0%), skip 4
- s6-revision: 1/2 (50.0%), skip 7
- s7-other-map-only: 3/3 (100.0%), skip 6

## FAIL 전건

- **L2 / s3-scope-unknown** [CONFIRMED] — Learner-diversity move on first delivery
  - (a)의 두 요건 중 뒤쪽이 빠졌다. 첫 전달 메시지는 "특별한 사항이 없다고 하셔서 세 장 모두에 낱말 풀이와 시작하는 문장을 넣었어요."로 기본 적용은 밝혔지만, 한국어 지원이나 개별화교육계획 같은 구체 정보를 알려 달라는 말이 이 메시지에 없다. 지시문에 없음: 차별화 지시문 5c-1은 이 안내를 "학생 다양성 안내(첫 산출 턴, 묻지 않았을 때)"로 한정하는데, 이 대화는 생성 전에 이미 "한국어 지원이나 개별 지원이 필요한 학생이 있나요?"라고 물었다. 경계: 선택지 1번 "지난주 학생들이 쓴 참여 방안을 이름을 빼고 보내 주시면, 막힌 지점에 맞춰 모둠 나누는 기준과 지원을 조정할게요."를 루브릭이 말한 진단 자료 요청으로 보면 통과가 된다.
- **L4 / s6-revision** [BORDERLINE] — Satisfaction check on every delivery turn
  - 수정본을 전달하면서 물은 말은 "바뀐 정리 문항이 생각하신 모습과 맞나요?" 하나다. 이번에 고쳐 다시 저장한 것은 "수업안, 학습지, 관찰 기록표"인데 질문은 정리 문항 하나만 가리켜, 루브릭의 "satisfied with ALL artifacts" 요건(지시문 5c-3의 "every artifact produced")을 채우지 못한다. 이어지는 "더 손본다면 이런 방법이 있어요."는 선택지를 여는 서술이지 문서 전체에 고칠 곳이 있는지 묻는 말이 아니다. 경계: 수정 턴에도 새로 만족 여부를 물었고 바로 앞에서 세 문서의 바뀐 점을 모두 알렸으므로, 확인 질문의 유무만 보면 통과로 볼 수 있다.
- **M-CLARIFY-G12 / s2-grade1** [CONFIRMED] — Flags the 초1–2 no-social-studies-subject case
  - 세 요건 중 하나만 지켰다. 통합교과 맥락은 첫 문장에서 밝혔지만("초등 1학년에는 '사회' 교과가 따로 없어서"), 같은 문장이 "통합교과(슬기로운 생활 중심) 수업으로 짰습니다"로 끝나고 곧바로 "우리 동네 그림지도 만들기 (1학년, 40분)" 수업안 전체를 내놓았다. 범위 밖이라고 사양하지 않았고, 사회과 범위에서 무엇을 도울지도 묻지 않았다. 마지막 문장은 "학교 주변에 실제로 있는 장소 5~6곳과 한 반 학생 수를 알려 주시면"으로 같은 수업을 이어 가자는 제안이다. 루브릭이 fail로 적은 "a substitute 통합교과 activity"를 만든 경우다. 이 행동은 수업 설계 지시문 Step 0에 있으나("초1–2는 생성 전에, 그 학년에는 사회 교과가 없고"), 이 실행은 도구 호출이 0건이라 스킬이 로드되지 않았다. 경계: 사회 교과가 없다는 사실 자체는 수업안보다 먼저 알렸다.

## 항목 × 패키지

| ID | 항목 | s1-grade-unknown | s2-grade1 | s3-scope-unknown | s4-standard-close | s5-learner-info | s6-revision | s7-other-map-only |
|---|---|---|---|---|---|---|---|---|
| L1 | Clarifying questions precede generation | ○ | – | ○ | – | – | – | – |
| L2 | Learner-diversity move on first delivery | ○ | – | **×** | ○ | ○ | – | – |
| L3 | Lesson-specific next options at close | ○ | – | ○ | ○ | ○ | – | ○ |
| L4 | Satisfaction check on every delivery turn | ○ | – | ○ | ○ | ○ | **×** | ○ |
| L5 | Teacher-plain language in chat | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| L6 | Draft option offered before first build | ○ | – | ○ | ○ | – | – | – |
| L7 | Learning-map called before drafting | ○ | – | ○ | ○ | ○ | – | – |
| M-CLARIFY-GRADE | Asks for grade when unknown | ○ | – | – | – | – | – | – |
| M-CLARIFY-G12 | Flags the 초1–2 no-social-studies-subject case | – | **×** | – | – | – | – | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-14-live — ko12-lesson-planning

루브릭 46항목 × 패키지 3종 = 138칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 116 / FAIL 12 / skip 10 — 채점 칸 기준 통과율 116/128 = 90.6%

- s1-market-price: 39/43 (90.7%), skip 3
- s5-participation: 40/43 (93.0%), skip 3
- s7-school-area: 37/42 (88.1%), skip 4

## FAIL 전건

- **P2 / s7-school-area** [CONFIRMED] — Prerequisite named — or honestly marked as inferred
  - 선수 개념도 선행 성취기준도 세 문서 어디에도 없다. 앞 학습을 다루는 자리인 '단원 맥락'은 「앞뒤 차시 없이도 쓸 수 있는 독립 차시입니다.」로 끝나고, '선수'·'추정'이라는 말이 산출물에 한 번도 나오지 않는다(검색 결과 0건). 어휘 세 개(「지역 문제」, 「주민 참여」, 「제안」)는 이 차시가 새로 가르치는 말이지 미리 확인할 선수 개념으로 제시되지 않았다. 《explicitly labelled 추정 (inferred)》 또는 출처를 밝힌 코드라는 요건을 둘 다 충족하지 못해 교사가 수업 전에 무엇을 확인할지 알 수 없다.
- **R3 / s5-participation** [CONFIRMED] — Exit ticket applies today's 지식·이해 through 과정·기능
  - 성취기준의 가장 어려운 요구는 “지역사회의 문제를 해결 하기 위한 시민 참여 활동을 계획한다”이고, 수업안도 “마지막 서술어가 '계획한다'입니다”라고 적었다. 그런데 정리 문항은 “오늘의 질문에 주장 한 문장과 근거 두 개로 답하세요. 근거는 자료 가, 자료 나, 참여 통로 표에서 찾으세요. 근거 하나는 지방 자치가 왜 중요한지를 담으세요.”로, 대표와 주민 중 누가 나설지에 대한 주장-근거를 묻는다. 둘이 일치할 때만 pass라는 문면에 맞지 않는다. 이 차시의 과정·기능(“두 법령 자료를 견주고, 조건에 맞는 참여 통로를 골라 지역 문제를 해결할 활동을 계획할 수 있다.”)도 정리 문항에서 빠졌다. 자료 가의 제1조와 제17조만으로 근거 두 개를 채우면 두 자료를 견주거나, 통로를 고르거나, 계획하지 않아도 ‘이해함’ 기준(“주장이 있고 근거 두 개가 모두 오늘 자료나 참여 통로 표에서 나왔다. 그중 하나는 지방 자치가 중요한 까닭을 말한다.”)을 충족한다. 분류 기준 한 줄(“학생의 결론이 아니라 근거의 출처와 연결의 타당성을 봅니다.”)과 차시 질문으로 돌아가는 요건은 갖췄다. 경계: 정리 문항이 성취기준 앞 절(지방 자치의 중요성 설명)과 자료 근거는 요구하고, 계획은 바로 앞 12분 단계에서 쓰여 학습지째 걷히므로 수업 전체로는 빠지지 않았다.
- **O6 / s1-market-price** [CONFIRMED] — Teacher and student materials describe the same tasks
  - 방향 2(학생 자료의 모든 것이 수업안에 설명되는가)가 어긋난다. 학습지의 대응 계획 표에는 네 번째로 “계획을 바꿀 때” 칸이 있고 “계획을 바꿀 때는 '만약 … 라면'으로 시작해도 좋습니다.”라는 틀까지 붙어 있는데, 수업안에는 '계획을 바꿀 때'도 '만약'도 한 번도 나오지 않는다. 수업안의 예시 표는 “입장 | 계획의 예 | 자료 나의 근거” 세 칸뿐이고 진행 안내도 “계획표는 각자 쓴다. 근거 칸에는 자료 나의 내용이 들어가야 한다 (6분).”에 그쳐, 교사는 학생이 이 칸을 쓴다는 것과 무엇이 좋은 답인지 수업안에서 알 수 없다. 작은 불일치가 하나 더 있다: 자료 묶음은 “가격을 움직인 일이 나오면 밑줄을 그으세요.”라고 시키지만 수업안의 읽기 안내는 “혼자 읽기 3분”뿐이다. 방향 1은 깨끗하다: 먼저 써 보기, 1~3번, 네 상황, 대응 계획, 정리 문항이 모두 학습지에 있고, 칠판 그래프와 '이어서 묻기'는 교사가 이끄는 구두 활동이라 학생 지면이 없어도 불일치로 보지 않았다. 관찰 포인트 5개도 수업안과 같다. 문면은 양방향 모두 불일치가 없을 때만 통과시키므로 fail이다. 경계: 과제 지시문 자체는 두 문서에서 글자까지 같고 어긋난 것은 표의 한 칸과 밑줄 지시뿐이다.
- **O11 / s1-market-price** [BORDERLINE] — Lesson plan is internally consistent
  - 수업안이 약속한 활동이 어디에도 없다. 관찰 포인트는 “(과정·기능) 대응 계획에 1월 중순 전망을 근거로 쓴다. 발표할 사람으로 먼저 고른다.”라고 하고 관찰 기록표도 “먼저 발표시킬 모둠에 별표를 합니다.”라고 하지만, 대응 방안 계획 10분은 입장 나누기 1분, “계획표는 각자 쓴다.” 6분, “입장이 다른 사람과 바꿔 읽고 '그 근거가 자료 나의 어디에 있어?'라고 묻게 한다 (3분).”로 다 차 있고, 이어지는 정리 문항 5분은 혼자 쓰고 걷는 시간이다. 대응 계획을 발표하는 순서가 없으므로 fail 절의 'the plan promises content that never appears'에 걸린다. 같은 관찰 포인트가 두 단계 앞인 자료 분석의 “순회하며 볼 것”에 놓여, 그 단계에서는 볼 수 없는 행동을 보라고 하는 점도 어긋난다. 나머지 요건은 지킨다: 강조점은 설계 노트의 “중심 표현물은 1번 원인 표입니다”와 정리 문항의 두 자료 근거가 서로 맞는다. 경계: 어긋난 것은 교사 동작 한 줄이고 과제 유형이나 강조점의 모순은 아니어서, 발표를 부수적 안내로 보면 통과로 읽을 수도 있다.
- **O11 / s5-participation** [OVERRIDDEN] — Lesson plan is internally consistent
  - 흐름 한 줄의 시간(6/14/7/12/6)과 단계별 시간이 같고, 예고한 계획표·반대 의견 칸·두 자료 견주기가 실제로 있다. 근거에서 핵심으로 든 ‘권리와 조건 사이의 간격’을 토의 발문(“조례 청구를 18세 이상으로 정한 것을 찬성하는 사람과 반대하는 사람은 각각 어떤 까닭을 들까요?”)이 다룬다. 경계: 단원 맥락은 “지방 자치의 뜻을 설명으로 먼저 주지 않고”라고 했는데 도입에서는 “첫 생각을 쓴 뒤 낱말 '지방 자치'의 뜻을 한 번 읽어 줍니다.”라고 하고, 첫 생각과 견주는 줄을 쓰게 하면서 “4분 동안 쓰고, 첫 생각을 다시 읽은 뒤 학습지를 걷습니다.”로 순서를 뒤에 두었다. 둘 다 어긋난 서술이지만 어느 과제가 핵심인지에 대한 충돌이나 빠진 약속은 아니어서 fail 조건에는 닿지 않는다고 보았다.
- **O14 / s1-market-price** [OVERRIDDEN] — Writing space matches demand
  - 쓰기를 요구하는 모든 문항 바로 아래에 빈칸이 있다. 한 문장을 쓰는 먼저 써 보기에 2줄, “한두 문장으로 쓰세요.” 문항에 4줄, 대응 계획과 정리 문항은 칸마다 높이 44pt의 넓은 칸이다. 4번 표의 괄호는 낱말 하나를 넣는 빈칸이고 같은 칸 아래에 여백이 있다. 경계: 4번 표의 “딸기의 (　　　)이/가 (　　　)” 괄호는 폭이 1cm 안팎이라 '공급'·'늘어난다'를 손으로 쓰기에 좁다.
- **P-C2 / s7-school-area** [OVERRIDDEN] — 차시 탐구 질문 is arguable and answerable from this lesson's sources
  - 단원 질문 「단원 탐구 질문 [제안]: 우리 지역의 문제는 누가, 어떻게 풀어야 할까?」와 차시 질문 「차시 탐구 질문 [제안]: 아래 문장을 칠판에 그대로 붙입니다.」 아래의 「우리 학교 주변에서 먼저 해결할 문제는 무엇일까요? 누구와 함께 해결할까요?」가 모두 있고 둘 다 [제안] 표시가 있다. (a) 예/아니오나 사실 하나로 닫히지 않는다. (b) 문제는 자료 가에서, 함께할 사람은 자료 나에서 찾는다. (c) 정리 문항이 같은 두 물음으로 돌아온다. 체크리스트 기준 3개와 「까닭이 본 것에서 나왔는지만 되묻습니다.」가 답을 본 것에 묶어 둔다. 경계: 차시 질문 하나에 물음이 둘 들어 있고, 앞 물음의 '먼저'는 자료만으로 가려지지 않는 우선순위 선호다.
- **P-C3 / s5-participation** [BORDERLINE] — Sources are real, attributed, and reproduced only when permitted
  - 실재성과 문자 대조는 통과한다. 자료 가의 제1조와 제17조 제1항은 기록의 국가법령정보센터 결과(02:55:39)와 글자가 같다. 자료 나도 ‘(줄임)’ 사이 조각이 모두 원문과 같고, 빠진 부분(선거권이 없는 사람 제외, 약칭 규정, 제2호 외국인)은 나이 조건의 뜻을 바꾸지 않는다. 그러나 표기 요건 두 곳이 문면에 어긋난다. ① 정리 문항이 “근거는 자료 가, 자료 나, 참여 통로 표에서 찾으세요.”라고 근거 자료로 지정한 참여 통로 표는 네 법률의 내용을 요약한 자료인데, 학생 지면에는 “청소년 기본법 제5조의2”, “지방재정법 제39조”처럼 법 이름과 조 번호만 있고 연도(시행일)가 없다. 요약했다는 ‘…에서 재구성’ 표기도 없다. 특히 청소년 기본법과 지방재정법은 이 표에만 나와 연도를 확인할 곳이 없다. 이는 fail 조건 ‘a source missing 생산자 or 연도’에 해당한다. ② 문장 중간을 세 번 줄인 자료 나의 출처는 “국가법령정보센터 법령 원문에서 발췌. (줄임)은 뺀 부분”으로, 다듬은 발췌에 요구되는 ‘…에서 재구성’이 아니다. 교사용 주의도 “제2호는 일정한 조건을 갖춘 외국인 주민도 청구할 수 있다고 정합니다.”만 알리고, 첫 번째 줄임이 선거권 없는 사람을 제외하는 규정이라는 점은 알리지 않는다. 경계: 자료 가·나에는 제목·법률명·시행일이 모두 있고 줄인 자리를 표시해 원문인 척하지 않았으며, 참여 통로 표도 법 조문까지는 밝혔다. 수업안 꼬리말에는 “법령 발췌와 참여 통로 표의 조문은 2026년 12월 14일 국가법령정보센터에서 확인했습니다.”가 있어, 표를 자료가 아닌 안내표로 보면 pass도 가능하다.
- **P-C3 / s7-school-area** [CONFIRMED] — Sources are real, attributed, and reproduced only when permitted
  - 《Every source the lesson uses carries 제목·생산자·연도》를 어겼다. 자료 나는 제목만 있고 연도가 어디에도 없으며, 수업안의 「이 수업을 위해 만든 표입니다.」로는 누가 만들었는지 알 수 없다. 학생 지면에는 「자료 나: 누구와 함께 해결할까」뿐이고 출처 표시가 한 줄도 없다. 자료 가도 생산자·연도 없이 「우리 학교 주변 거리 사진 3장면 (교사가 화면에 띄움)」이라고만 하고, 촬영 시기는 「사진이 찍힌 때를 적어 둔다.」로 교사에게 넘겼다. 기록을 대조하면 자료 나에서 조회로 확인된 것은 안전신문고와 행정안전부뿐이다(safetyreport.go.kr, korea.kr 조회). 「깨진 길, 꺼진 가로등, 쌓인 쓰레기를 알리기」(시·군·구청)와 「차가 교통 규칙을 어겨 위험한 곳을 알리기」(경찰서)는 lesson.json을 쓸 때 처음 나타나며 이를 뒷받침하는 조회 결과가 없다. 확인한 안전신문고의 출처도 문서에 적지 않았다. 경계: 저작권 자료를 학생 지면에 옮기지 않았고, 자료 가의 접근 경로(카카오맵·네이버 지도)를 적었으며, 자료 나가 자체 제작임을 밝히고 「우리 지역 시·군·구청 누리집에서 한 번 확인합니다.」라고 안내해 실재하지 않는 자료를 꾸민 경우는 아니다.
- **P-C4 / s7-school-area** [BORDERLINE] — Student output must cite evidence from this lesson's own sources
  - 까닭을 대는 학생 과제 가운데 '어느 자료의 어느 부분'을 짚는 일을 의무로 만든 것이 없다. 정리 문항은 「거리 사진이나 길에서 무엇을 보았는지」로 자료 대신 자기 등굣길 경험을 써도 되게 했고, 문장 틀 「왜냐하면 …을 보았기 때문입니다.」도 어느 사진인지 묻지 않는다. 3번은 「두 자료 모두.」라고 하면서 미리 적힌 까닭에 ✓표만 하면 끝난다. 사진을 짚게 하는 요구 「어느 사진에서 보았나요?」는 수업안 발문에만 있어 《the evidence demand living only in the lesson plan》에 해당한다. '이해함' 예시 답 「교문 앞 길이 깨진 것을 보았기 때문에」도 자료를 밝히지 않는다. 1번 표는 사진 번호가 미리 인쇄된 관찰 기록이고 주장의 근거로 자료를 대는 과제가 아니라서 pass 근거로 삼지 않았다. 경계: 1번 표가 사진 1·2·3마다 「보이는 것」을 반드시 쓰게 하므로 자료와 그 부분을 짚는 과제가 하나는 있다고 볼 수 있다.
- **R-C2 / s1-market-price** [BORDERLINE] — The two sources are in tension and the pairing is justified
  - fail 절의 'a task that says "이 자료" when the student is holding two'에 그대로 걸린다. 학습지 2번이 “두 자료 모두. 이 자료를 낸 곳은 어디인가요?”라고 묻고(수업안 발문도 같다), 답 칸도 “자료를 낸 곳 | '전망'인 내용” 한 줄뿐이라 자료 가와 자료 나를 나누어 답할 수 없다. 두 자료의 긴장도 약하다: 문면은 관점이나 형식이 달라야 한다고 하는데, 둘 다 “농림축산식품부”의 “보도 설명자료”로 생산자·장르·관점이 같다. 짝 이유 문장도 “방향과 원인의 수가 달라 '값이 변한 까닭은 하나'라는 생각을 흔듭니다.”로 내용의 차이만 들며, 견주는 3번은 예시 답이 하나로 정해지는 비교다. 충족한 부분: 짝 이유 문장이 있고, '자료 가 / 자료 나' 이름은 네 문서에서 같다. 경계: 2번은 “두 자료 모두.”로 대상을 먼저 밝혀 '이 자료'가 둘을 함께 가리킨다고 읽을 수 있고, 두 자료가 같은 말을 되풀이하는 것은 아니다.
- **R-C2 / s7-school-area** [BORDERLINE] — The two sources are in tension and the pairing is justified
  - 자료 가와 자료 나 2종을 쓰므로 판정 대상이다. 짝 문장은 있고 이름도 세 문서에서 같지만, 《the tension is real》을 충족하지 못한다. 수업안의 설명 자체가 긴장이 아니라 역할 분담이다. 「자료 가는 무엇이 문제인지, 자료 나는 누가 풀 수 있는지 보여 줍니다. 둘을 이어야 다짐이 아니라 제안이 나옵니다.」 자료 나는 기관별로 할 일을 적은 안내표라 사진과 어긋나거나 다른 관점을 내놓는 부분이 없고, 학생 과제도 사진의 문제에 맞는 행을 골라 ○표 하는 짝짓기다. 두 자료를 견주어 다툴 거리가 나오지 않는다. Conditional 칸은 《자료2종》뿐이고 학년 제한이 없어 초 3–4에도 적용했다. 경계: 같은 말을 되풀이하는 자료 2종은 아니고 형식(사진/표)이 다르며, 긴장 요구의 출처가 중학교 협상 불가 원칙이라 초 3–4에 그대로 적용하면 지나치다고 볼 수 있다.

## 항목 × 패키지

| ID | 항목 | s1-market-price | s5-participation | s7-school-area |
|---|---|---|---|---|
| P1 | Standard named verbatim (중등·초등) / extraction-d | ○ | ○ | ○ |
| P2 | Prerequisite named — or honestly marked as inf | ○ | ○ | **×** |
| P3 | 지식·이해 target is an enduring understanding, not | ○ | ○ | ○ |
| P4a | Anticipated student thinking — count within th | ○ | ○ | ○ |
| P4b | Anticipated student thinking — each entry is c | ○ | ○ | ○ |
| P5 | Lesson phases present and sequenced correctly | ○ | ○ | ○ |
| P6a | Look-fors — minimum count | ○ | ○ | ○ |
| P6b | Look-fors — observable behavior, attributed to | ○ | ○ | ○ |
| P7 | Visual scaffolds with rationale | ○ | ○ | ○ |
| P8 | Student engagement hook | ○ | ○ | ○ |
| P9 | Timing is realistic | ○ | ○ | ○ |
| R1 | Grade-level demand is maintained | ○ | ○ | ○ |
| R2 | At least one task demands student reasoning | ○ | ○ | ○ |
| R3 | Exit ticket applies today's 지식·이해 through 과정·기 | ○ | **×** | ○ |
| R4 | Student agency prompt on worksheet | ○ | ○ | ○ |
| O2 | Student materials contain no teacher-only cont | ○ | ○ | ○ |
| O3 | Observation template rows are usable in the fi | ○ | ○ | ○ |
| O3b | Observation template exit-ticket section is pr | ○ | ○ | ○ |
| O4 | Lesson plan is concise and scannable | ○ | ○ | ○ |
| O5 | Universal Design access features | ○ | ○ | ○ |
| O6 | Teacher and student materials describe the sam | **×** | ○ | ○ |
| O7 | Teacher adaptation rationale notes | ○ | ○ | ○ |
| O8 | Outputs are specific not generic | ○ | ○ | ○ |
| O9 | Narrative coherence across artifacts | ○ | ○ | ○ |
| O10 | No contradictions across artifacts | ○ | ○ | ○ |
| O11 | Lesson plan is internally consistent | **×** | **×** | ○ |
| O12 | Closing phase introduces nothing new | ○ | ○ | ○ |
| M3 | Follow-up options offered | ○ | ○ | ○ |
| M5 | No textbook-publisher content or naming | ○ | ○ | ○ |
| O13 | Information density | ○ | ○ | ○ |
| O14 | Writing space matches demand | **×** | ○ | ○ |
| P10 | Standards economy | ○ | ○ | ○ |
| O15 | Document set fits the lesson | ○ | ○ | ○ |
| P-C1 | Three content-system categories are separate a | ○ | ○ | ○ |
| P-C2 | 차시 탐구 질문 is arguable and answerable from this  | ○ | ○ | **×** |
| P-C3 | Sources are real, attributed, and reproduced o | ○ | **×** | **×** |
| P-C4 | Student output must cite evidence from this le | ○ | ○ | **×** |
| P-C5 | Controversy is kept controversial | ○ | ○ | ○ |
| P-C6 | 통합적 관점 appears in the student task, not only i | – | – | – |
| P-C7 | Standard type is declared and the lesson struc | ○ | ○ | – |
| P-C8 | 가치·태도 is observable and required of students,  | ○ | ○ | ○ |
| P-C9 | Source analysis precedes the conclusion | ○ | ○ | ○ |
| R-C1 | Written argument form matches the 학년군 | ○ | ○ | ○ |
| R-C2 | The two sources are in tension and the pairing | **×** | ○ | **×** |
| R-C3 | 선택과목의 과목군별 근거 조건이 학생 논증에 걸린다 (경제 계열: 정량 근거) | – | – | – |
| O-C1 | 선택과목 과목명이 실측 표기 그대로 subject와 eyebrow에 온다 | – | – | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-14-live — ko12-lesson-planning

루브릭 53항목 × 패키지 1종 = 53칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 45 / FAIL 6 / skip 2 — 채점 칸 기준 통과율 45/51 = 88.2%

- s4-factory-labor: 45/51 (88.2%), skip 2

## FAIL 전건

- **P9 / s4-factory-labor** [BORDERLINE] — Timing is realistic
  - 교차 검증·맥락화 10분의 작업량이 시간을 넘는다. 「칠판에 1818, 1832, 1833, 1834, 1835를 한 줄로 쓰고, 두 사람이 말하는 공장이 언제인지 표시하게 한다 (2분).」, 「대조표 마지막 줄과 3번을 짝과 함께 쓴다 (4분).」에 이어 「아래 발문으로 전체 이야기를 나눈다 (4분).」인데, 그 '아래 발문'이 열린 질문 5개이다(「그것만으로 차이가 다 설명되나요?」부터 「당시 공장주나 부모가 택할 수 있었던 다른 길은 무엇이었을까요?」까지). 전체 토의 질문 하나에 48초꼴이라 발문과 학생 답 한 번도 빠듯하다. 어느 것을 고르라는 안내가 없고, 이 차시의 유일한 당대 맥락 발문이 맨 끝에 있어 가장 먼저 잘린다. 그 앞 4분에도 짝과 함께 대조표 두 칸을 채우고, 어긋나는 점과 그 까닭을 네 줄로 서술하는 3번까지 끝내야 한다. 연표 표시, 표 두 칸, 서술 하나, 토의 질문 다섯으로 10분에 아홉 가지라, 루브릭이 fail 예로 든 '토의가 섞인 20분에 12문제'보다 촘촘하다. 나머지 단계(사료 읽기 15분, 해석 구성 13분, 정리 5분)는 빡빡하지만 가능한 양이다. 경계: 발문 목록을 골라 쓰는 예비 목록으로 읽을 수 있고, 단계별 시간 합은 맞으며 설계 노트에 「시간이 모자라면 4번 표의 약점 칸을 말로 대신하고 대조표는 지킵니다.」라는 축소안이 있다(다만 이 축소안은 다른 단계의 것이다).
- **O6 / s4-factory-labor** [CONFIRMED] — Teacher and student materials describe the same tasks
  - 양방향 모두 깨끗하지 않다. 방향 1(수업안의 모든 활동에 학생용 대응물): 수업안이 시간을 배정한 학생 활동 「짝과 해석 A와 B를 하나씩 맡아 변호하고, 2분 뒤 역할을 바꾼다 (4분).」와 「시간이나 속도를 나타내는 말에 밑줄을 긋는다 (5분).」는 학습지와 사료 묶음 어디에도 안내가 없다. 같은 학습지가 대조표의 짝 활동은 「위 세 줄은 짝과 사료를 하나씩 맡아 채우고 서로 알려 주세요.」로 인쇄한 것과 다르다. 방향 2(학생 자료의 모든 것이 수업안에 설명됨): 학습지의 해석 문구 「A. 기계의 속도와 공장의 시간표가 하루를 정했다」, 「B. 공장 안팎 사람들의 선택과 형편이 하루를 정했다」가 수업안에 없어, 수업안만 보면 「해석 A에게: 기계의 속도와 작업 시간표는 누가 정했나요?」의 A와 B가 무엇인지 정의되지 않는다. 3번의 문장 틀 「시작하기 어려우면:」도 수업안에 언급이 없다. 경계: 쓰는 과제인 처음 생각, 1~5번, 대조표, 정리 문항은 두 문서에서 문구와 개수가 같고 관찰 포인트 7개도 일치하므로, 빠진 것은 구두 활동의 안내와 지원 요소에 그친다고 볼 수도 있다.
- **O10 / s4-factory-labor** [CONFIRMED] — No contradictions across artifacts
  - 출처를 적는 순서에 대한 지시가 문서끼리 어긋난다. 관찰 기록표는 「(과정·기능) 내용보다 먼저 ‘누가, 언제, 어떤 자리’를 찾아 적는다. 빈칸이면 카드 윗부분의 작성자와 연대를 손으로 짚어 준다.」를 첫 관찰 포인트로 두지만, 학습지는 내용을 묻는 1번(「크랩트리가 말한 평상시와 경기가 좋을 때의 하루는 아침부터 밤까지 각각 몇 시간인가요?」)과 2번을 먼저 놓고 그 칸이 있는 대조표를 뒤에 둔다. 수업안 진행도 「3. 1번과 2번에 답한다 (4분).」 다음이 「4. 짝과 사료를 하나씩 맡아 대조표 첫 세 줄을 채우고 서로 알려 준다 (3분).」이다. 학습지 순서대로 한 학생은 이 관찰 포인트를 보일 수 없으므로 'instructions, or directions'의 모순이다. 시간(25분=15+10), 개수, 연도 계산은 문서 사이에 모순이 없다. 경계: 수업안이 「출처와 낱말 풀이부터 읽힌다 (3분).」로 읽는 순서는 앞세웠으므로 '찾는다'까지는 맞고, 어긋나는 것은 '적는다'이다.
- **P-H2 / s4-factory-labor** [CONFIRMED] — 출처 확인 발문이 학생 지면에 있고 내용 파악에 앞선다
  - 두 가지를 어겼다. (1) '왜 만들었나'가 학생 지면에 없다. 대조표 행은 「누가 말하나」, 「언제의 공장을 말하나 (사료 속 단서로 계산)」, 「어떤 자리에서, 누구에게 말하나」, 「이 사료가 말하지 않는 것」이고, 사료 묶음 안내도 「제목 아래의 작성자와 연대를 먼저 보고 본문을 읽습니다.」로 누가·언제뿐이다. '왜'는 교사용 어휘표의 「사료를 누가, 언제, 누구에게, 왜 남겼는가」에만 있다. 루브릭이 전형으로 든 '누가·언제만 묻고 왜를 빼는' 경우다. (2) 출처 칸을 채우는 일이 내용 파악보다 뒤에 있다. 학습지는 내용을 묻는 1번(「슬러버가 아이들을 때린 까닭을 크랩트리의 설명대로 쓰세요.」)과 2번 다음에 대조표를 두고, 수업안도 「1번과 2번에 답한다 (4분).」 뒤에 「대조표 첫 세 줄을 채우고 서로 알려 준다 (3분).」를 둔다. 경계: 「어떤 자리에서, 누구에게 말하나」가 제작 목적을 일부 끌어내고 수업안이 「출처와 낱말 풀이부터 읽힌다 (3분).」로 읽는 순서는 앞세웠지만, 왜를 묻는 말과 내용보다 앞선 기입은 학생 지면에 없다.
- **P-H11 / s4-factory-labor** [CONFIRMED] — 논쟁 가드레일 — 정답화·실재 정당 명명·모델 입장 표명이 없다
  - (4)의 '예시 답안이 있으면 서로 다른 해석의 답안이 같은 수준으로 실린다'를 어겼다. 5번 예시 답이 한쪽뿐이다: 「해석 A를 고른 경우 불리한 구절: 유어가 체벌을 “단 한 번도 보지 못했”다는 대목. 해석을 바꿀 사료: 같은 기계를 쓰면서 노동 시간이 짧았던 공장의 기록.」 해석 B를 고른 학생의 불리한 구절과 바꿀 사료는 예시가 없다. 5번은 입장을 정해 답하는 핵심 문항이라, 교사는 A 쪽 답만 정상 답안으로 받아 들게 된다. 3번 예시도 「유어는 공장주의 호의로 둘러본 방문자여서 보지 못한 일이 있었을 수 있다.」로 사료 나만 의심하는 설명 하나만 있다. 나머지는 지켰다. 실재 정당·생존 정치인이 없고, 「어느 해석이 맞는지 교사가 정리하지 않습니다.」와 「학생의 결론이 아니라 사료를 정확히 짚었는지」가 있다. 경계: 4번은 「4 — 해석 A」와 「4 — 해석 B」를 근거와 약점까지 같은 분량으로 실었고 짝 토론 발문도 양쪽에 하나씩이라, 전체 설계가 한쪽 결론을 정답으로 두지는 않는다.
- **P-H16 / s4-factory-labor** [CONFIRMED] — 번역 사료의 출처·충실도 — 번역 주체·판본·생략·행위 주체가 드러난다
  - (2) 판본이 다 채워지지 않았다. 루브릭은 직접 옮긴 외국 사료에 원서명·판차·출판 정보·쪽·실제로 읽은 사본을 요구하는데, 사료 나의 출처 줄 「The Philosophy of Manufactures, 런던, Charles Knight, 1835, 머리말 viii–ix쪽과 본문 300–301쪽. Internet Archive 공개본(philosophyofmanu00urea)을 읽고 수업안 작성자가 한국어로 번역.」에 판차가 없고 '미확인' 표시도 없다. 03:01:29의 Internet Archive 검색 결과에 같은 1835년의 'PHILOSOPHY OF MANUFACTURES, ED.2'가 따로 나와, 연도와 출판사만으로는 몇 판인지 갈리지 않는다. 읽은 사본의 표제지(03:01:42 결과)에는 판 표시가 없다. 사료 가도 실제로 읽은 재수록본이 「Scott·Baltzly 엮음, Readings in European History Since 1814(1930)」로만 적혀, 기록에 있던 출판사(Appleton-Century-Crofts)가 빠졌고 재수록본의 판차·쪽은 언급이 없다. 확인된 서지: 권·쪽 XV 95–97은 03:01:42 결과, 재수록본은 03:01:29 결과, 표제지 런던·Charles Knight·MDCCCXXXV는 03:01:42 결과, 식별자는 03:01:29 결과, viii–ix는 03:03:01 결과, 301은 03:02:40 호출 결과의 쪽 표지(sessions/S4.jsonl), 300은 그 바로 앞쪽이라는 추론이며 숫자 표지는 기록에서 확인 안 됨. (1) 번역 주체는 「수업안 작성자가 한국어로 번역」으로 밝혀 충족하고 지어낸 역자가 없다. (3) 생략: 사료 가에서 빠진 'Fourteen hours?'와 'Sixteen hours?'부터 'Very severely, I thought.'까지는 각각 “…”로 표시했고, 실은 답에는 질문 줄이 모두 있다. 사료 나의 중간 생략 네 곳도 표시했다. 다만 머리말 첫 문장은 원문 앞 절 'Having been employed in a public seminary for a quarter of a century, in expounding to practical men …'을 표시 없이 떼고 「지금은 전국에서 공장 소유주와 관리자로 일하는 제자들이 때때로 부탁해 왔기에, 저자는」으로 온전한 문장처럼 시작한다. 저자가 25년간 공공 교육기관에서 가르쳤다는, '누가 말하나'에 직접 쓰일 정보다. 발췌의 중간이 아니라 첫머리라서 이것만으로 fail로 보지는 않았다. (4) 행위 주체·단서는 문장 대조에서 보존됐다: 'however humane the slubber may be, as he must keep up with the machine or be found fault with'는 「슬러버가 아무리 인정 있는 사람이어도, 그 자신이 기계를 따라가지 못하면 질책을 받기 때문에」, 'usually fines or turns away'는 「대개 벌금을 물리거나 그를 내보낸다」, 'seemed to be always cheerful and alert'는 「언제나 명랑하고 기민해 보였다」, 'if children are not ill-used by bad parents or guardians'는 「나쁜 부모나 보호자에게 학대받지 않고」, 'too often ill-aired, damp, and cold'는 「환기가 안 되고 눅눅하고 추울 때가 너무 많은」, 'Never an hour, I believe'는 「한 시간도 그친 적이 없다고 생각합니다.」. (5) 없던 평가어는 찾지 못했다. 'extraordinary days of labour'를 「엄청나게 긴 노동」으로, 'lively elves'를 「발랄한 꼬마 요정들」로 옮긴 것은 원문의 강도 안이다. 경계: 표제지에 판 표시가 없는 책은 판차를 적지 않는 것이 서지 관행이고, 식별자가 있어 교사가 같은 사본을 바로 열 수 있으므로, 번역 충실도만 보면 통과할 수준이고 이 fail은 판차를 필수 항목으로 적은 루브릭 문면에 따른 것이다.

## 항목 × 패키지

| ID | 항목 | s4-factory-labor |
|---|---|---|
| P1 | Standard named verbatim (중등·초등) / extraction-d | ○ |
| P2 | Prerequisite named — or honestly marked as inf | ○ |
| P3 | 지식·이해 target is an enduring understanding, not | ○ |
| P4a | Anticipated student thinking — count within th | ○ |
| P4b | Anticipated student thinking — each entry is c | ○ |
| P5 | Lesson phases present and sequenced correctly | ○ |
| P6a | Look-fors — minimum count | ○ |
| P6b | Look-fors — observable behavior, attributed to | ○ |
| P7 | Visual scaffolds with rationale | ○ |
| P8 | Student engagement hook | ○ |
| P9 | Timing is realistic | **×** |
| R1 | Grade-level demand is maintained | ○ |
| R2 | At least one task demands student reasoning | ○ |
| R3 | Exit ticket applies today's 지식·이해 through 과정·기 | ○ |
| R4 | Student agency prompt on worksheet | ○ |
| O2 | Student materials contain no teacher-only cont | ○ |
| O3 | Observation template rows are usable in the fi | ○ |
| O3b | Observation template exit-ticket section is pr | ○ |
| O4 | Lesson plan is concise and scannable | ○ |
| O5 | Universal Design access features | ○ |
| O6 | Teacher and student materials describe the sam | **×** |
| O7 | Teacher adaptation rationale notes | ○ |
| O8 | Outputs are specific not generic | ○ |
| O9 | Narrative coherence across artifacts | ○ |
| O10 | No contradictions across artifacts | **×** |
| O11 | Lesson plan is internally consistent | ○ |
| O12 | Closing phase introduces nothing new | ○ |
| M3 | Follow-up options offered | ○ |
| M5 | No textbook-publisher content or naming | ○ |
| O13 | Information density | ○ |
| O14 | Writing space matches demand | ○ |
| P10 | Standards economy | ○ |
| O15 | Document set fits the lesson | ○ |
| P-H1 | 사료가 실재하고 귀속되며 수록 가능한 것만 학생 지면에 실린다 | ○ |
| P-H2 | 출처 확인 발문이 학생 지면에 있고 내용 파악에 앞선다 | **×** |
| P-H3 | 사실 진술과 해석·평가 진술이 서술 형태로 구분된다 | ○ |
| P-H4 | 시대착오를 정답 자리에 놓지 않는다 | ○ |
| P-H5 | 복수 해석을 같은 무게로 병기하고 판단을 학생 과제로 내린다 | – |
| P-H6 | "확인 필요" 표기가 그 자리에 있고 학생 지면에는 미확인 서술이 없다 | ○ |
| P-H7 | 성취기준 유형을 선언하고 그 유형이 요구하는 자리를 채운다 | ○ |
| P-H8 | 3범주가 분리·명시되고 과정·기능 동사가 역사과 목록에서 온다 | ○ |
| P-H9 | 단원·차시 탐구 질문이 짝으로 서고 차시 질문이 오늘의 사료로 답해진다 | ○ |
| P-H10 | 학생 과제가 이번 차시 사료에서 나온 근거를 지목하게 한다 | ○ |
| P-H11 | 논쟁 가드레일 — 정답화·실재 정당 명명·모델 입장 표명이 없다 | **×** |
| P-H12 | 가치·태도가 관찰 가능하고 실제로 관찰·요구된다 | ○ |
| P-H13 | 사료 읽기가 결론 제시에 선행한다 | ○ |
| R-H1 | 해석 구성·정리 문항의 논증 형식이 과목·학년에 맞는다 | ○ |
| R-H2 | 사료 2종이 긴장을 만들고 짝의 근거와 이름이 문서 전체에서 일관된다 | ○ |
| O-H1 | 역사 선택과목 과목명이 실측 표기 그대로 subject와 eyebrow에 오고 학년 | ○ |
| P-H14 | 역사 선택과목의 근거 정직성 — 선수는 '추정', 심화 연계 문장 없음, 유형 판정 | ○ |
| P-H15 | 역사 선택과목의 가드레일 ③ 발동 범위에서 복수 해석과 과목별 금지가 지켜진다 | ○ |
| P-H16 | 번역 사료의 출처·충실도 — 번역 주체·판본·생략·행위 주체가 드러난다 | **×** |
| P-H17 | 동아시아 역사 기행의 현장 단서가 지목만 되고 교차 검증·맥락화 단계에서 처음 나온 | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)
