# 실행 기록 — 2026-12-13 · 라이브 대화 1회전

사회·역사판 스킬을 실제 대화로 실행한 첫 채점이다. 그전 사회과 실행은 저장소에 커밋된 파일럿을 채점했다.

## 결론

| 대상 | 채점 칸 | 통과 | 불합격 | 통과율 |
|---|---:|---:|---:|---:|
| 산출물 (수업안 4종 + 차별화 1종) | 206 | 181 | 25 | 87.9% |
| 대화 행동 (시나리오 7종) | 33 | 23 | 10 | 69.7% |

- 바뀐 지시문 확인 항목(T1–T8)은 24건 중 19건을 지켰다. 어긴 5건은 T2 한 건(S1)과 T8 네 건(S2·S3·S4·S7)이다.
- 불합격 35칸 가운데 18칸은 **스킬이나 루브릭 쪽에 원인이 있다** — 본문 지시에 없거나, 지시문과 루브릭이 어긋나거나,
  렌더러가 처리하지 않는 자리다. 나머지 17칸은 산출물 자체의 결함이다.
- **2026-08-30의 100%와 비교하지 않는다.** 그 수치는 손으로 다듬은 파일럿을 불합격 뒤에 고쳐 다시 채점한 값이고,
  이번 수치는 첫 산출물을 고치지 않고 그대로 채점한 값이다. 수업과 칸 구성도 다르다.

### 수치가 움직일 수 있는 폭

| 대상 | 판정 원본 | 확정 | 경계 불합격을 통과로 읽으면 | 경계 통과를 불합격으로 읽으면 |
|---|---:|---:|---:|---:|
| 산출물 | 89.3% (184) | 87.9% (181) | 91.3% (188) | 65.0% (134) |
| 대화 행동 | 69.7% (23) | 69.7% (23) | 84.8% (28) | 42.4% (14) |

판정자에게 문면이 갈릴 수 있는 칸마다 "경계:"와 반대 근거를 적게 했다. 마지막 열은 그런 통과 칸(산출물 47, 대화 9)을
모두 뒤집은 값이라 실제로 일어날 법한 값이 아니라 바닥이다.

## 실행 조건

| 항목 | 값 |
|---|---|
| 플러그인 | v0.3.2-preview.1 (커밋 `fad73cf`) |
| 생성 모델 | claude-opus-5-5, Claude Code 2.1.346 헤드리스(`claude -p` + `--resume`), 시나리오당 1회 |
| 격리 | `--setting-sources local --strict-mcp-config` — 개인 설정·전역 지침·다른 MCP 제외 |
| 학습맵 | 중등 서버 0.3.0만 연결. 초등 서버는 연결하지 않음 |
| 추가 시스템 프롬프트 | "이 세션은 여러 턴이 이어지는 대화다. 사용자는 교사이며, 질문을 하면 다음 메시지로 답한다." |
| 대본 | `evals/live-conversation/scenarios.md` — 첫 실행 전에 커밋(`91924e7`). 교사 답은 반응 규칙표에서만 골랐다 |
| 판정 | claude-opus-5-5, 별도 컨텍스트 6명(산출물마다 1명, 대화 1명), 1회. 과거 점수는 보여 주지 않음 |
| 검증 | 불합격 전 칸을 산출물·대화 기록과 다시 대조. 통과 칸은 "경계:"의 반대 근거만 읽음. 그 뒤 다른 회사의 도구로 두 차례 검토(아래 「외부 근거검토」) |

`verified` 값: `CONFIRMED`는 대조해 결함이 맞은 칸, `BORDERLINE`은 사실은 맞지만 문면 해석에 따라 갈리는 칸,
`OVERRIDDEN`은 판정을 뒤집은 칸(`judge_pass`에 원래 값). 근거는 각 칸의 `verify_note`에 있다. `explanation`은 판정자가 쓴
원문 그대로이므로, 뒤집은 칸에서는 `pass` 값과 결론이 다르다.

**뒤집은 판정은 3칸이고 모두 통과 → 불합격이다.**

- S1·S5의 `P-C7` — fail 절이 "the type is unstated"인데 수업안에 성취기준 유형을 적은 문장이 없다. 유형을 어디에
  적어야 하는지는 루브릭 문면만으로 갈리므로, 파일럿에 적힌 유형 선언을 통과 근거로 삼은 과거 실행을 따랐다.
- S7의 `O11` — 이웃의 말을 읽은 뒤에 해결 방법을 쓰는 순서인데, 관찰 포인트는 이웃의 말을 듣고 방법을 "고쳐 쓰는"
  모습을 보라고 한다. 외부 검토가 짚은 것을 원문으로 확인했다.

## 기계 검사

| 검사 | 결과 |
|---|---|
| `check_lesson.py` (S1·S4·S5·S6·S7) | 통과 — 시간 합계, 성취기준 1회 인용, 3범주 |
| `check_differentiation.py` (S3) | **FAIL 1건** — `shared.duration`이 숫자가 아닌 `"45분"`. 단계 합계 45분은 맞다. 차별화 SKILL.md의 스키마에 이 값의 형식 안내가 없다 |
| `check_hwpx_quality.py` (S1·S4·S5·S6·S7) | FAIL 0 |
| `check_hwpx_quality.py` (S3) | F4 FAIL 4건 — **검사기 오탐**. 걸린 문단은 법 조문 발췌의 호("1. 법령을 위반하는 사항" 등)뿐이고, 실제 번호 목록은 내어쓰기가 있다 |
| 성취기준 원문 (S1·S3·S4·S5) | 학습맵 공식 원문과 일치 |
| 학생 이름·진단명 (S5) | 문서·작업 파일·채팅에 0건 |

HWPX는 작업 파일을 내장 렌더러로 다시 렌더해 검사했다. 한글 프로그램으로 열어 보지는 않았다.

## 스킬·루브릭 쪽에 원인이 있는 불합격 18칸

| 원인 | 불합격 칸 | 근거 |
|---|---|---|
| 관찰 템플릿에 범주 표시의 용도를 적으라는 말이 본문 지시에 없고 예시 파일에만 있다 | P6b — S4·S5·S7 | `social.md`·`history.md`는 범주를 앞에 붙이라고만 한다. S4·S5는 `example_lesson.json`의 그 문장을 읽고도 빠뜨렸고, S7은 예시를 앞부분만 읽었다. S1은 넣었다 |
| 성취기준 유형을 수업안에 적으라는 지시가 없다 | P-C7 — S1·S5 | `social.md`는 유형을 판정하는 법만 정하고, 예시 파일(초등)에도 없다. 파일럿에는 적혀 있다 |
| 수업 설계 스킬의 마무리에 학생 다양성 안내가 없다 | L2 — S1·S4 | 차별화 스킬 5c에만 있다 |
| 마무리 선택지 예시가 일반 메뉴다 | L3 — S1·S4·S7 | 수업 설계 SKILL.md 5c가 한글 파일 제안을 넣게 하고 모둠 분화·문항 확장을 예로 든다. 루브릭끼리도 어긋난다 — `M3`은 수준별 차별화·평가 기록지를 "수업 특정" 예로 들어 세 건 모두 통과시켰다 |
| `.html` 파일명을 채팅에 쓰지 말라는 지시가 분명하지 않다 | L5 — S3·S4·S7 | 금지 대상이 작업 파일명으로만 적혀 있다. S1·S5는 폴더 경로만 적어 피했다. S7이 도구 이름 "fitz"를 말한 것은 지시를 어긴 것이며 T8에서 셌다 |
| 초1–2에 대한 기대 행동이 스킬이 실행돼야만 지켜진다 | M-CLARIFY-G12, L5 — S2 | 사회는 3–4학년군부터 있는 교과라 초1 요청에서 스킬이 실행되지 않는 것은 **정상**이다(설명문도 "초1–2는 다루지 않는다"). 모델은 사회 과목이 없다고 만들기 전에 알렸으나, 이어서 스킬 없이 통합교과 수업을 만들었다. 이를 막는 규칙과 교사 언어 규칙은 SKILL.md 안에 있어 적용될 자리가 없었다 |
| 지시문이 시킨 문구를 루브릭이 막는다 | O10 — S3 | "다음 문장 지원을 쓸 수 있습니다"는 차별화 SKILL.md가 쓰라고 한 문장이다 |
| 웹 문서의 표에는 빈 답란 열의 너비를 지키는 처리가 없다 | O9 — S3 | 발문 열이 답 열보다 넓게 나온다. 한글 문서 렌더러에는 그 처리가 있다. v0.3.2의 줄바꿈 변경과는 무관하다(빼고 재도 같은 너비). 산출물 결함도 겹친다 — 가 모둠의 "자료 가는 누가 만들었고, 언제부터 시행되었나요?"에 답할 자리가 없다 |
| 루브릭에 학습맵 미연결 예외가 없다 | P1 — S7 | 모델은 지시대로 "미확인"으로 적었다 |

이 밖에 차별화 SKILL.md의 스키마에 `shared.duration`의 형식 안내가 없어 S3의 기계 검사가 1건 실패했다.

## 산출물 자체의 불합격 17칸

| 시나리오 | 칸 | 내용 |
|---|---|---|
| S1 | O6 | 자료 묶음의 물가 표(53.6%·6.6%)를 수업에서 한 번도 쓰지 않는다 |
| S1 | P9·P6b (경계) | 토의 9분에 과제가 많다 / 관찰 포인트 둘이 속마음이다 |
| S3 | P3 | 가 모둠 표의 "누가" 열 빈칸 셋에 들어갈 말이 모두 "주민"이다 |
| S4 | P-H2 | 출처 확인 표에 "왜 만들었나"가 없다 — `history.md`가 요구하는 칸이다 |
| S4 | P-H16 | 유어 책의 판차도 "미확인" 표시도 없고, 번역에서 "too often"이 빠져 뜻이 세졌다 |
| S5 | R3·P-C2 | 차시 질문이 두 개이고, 정리 문항이 성취기준의 "계획한다"를 묻지 않는다 |
| S5 | O11·O14·O13(경계) | 설계 노트가 말한 "참여 계획표"가 학습지에 없다 / 빈칸이 예상 답보다 좁다 / 병렬 안내가 문단이다 |
| S7 | O11 | 관찰 포인트("고쳐 쓴다")가 설계 노트의 순서("쓰기 전에 읽기")와 맞지 않고, 어휘 "주민"을 짚겠다고 한 단계에 그 활동이 없다 |
| S7 | P2·O6·P-C3 | 선수 학습 항목이 없다 / 비교표의 판단 기준이 수업안에 없다 / 가상 자료에 만든 사람·연도가 없다 |
| S7 | R-C1·R-C2 (경계) | 제안 쪽지에 그림과 까닭이 없다 / 수업안 발문이 "이 자료"라고 부른다 |

## 지시문 확인 항목 (v0.3.0 이후 바뀐 지시문)

| ID | 확인한 것 | 결과 |
|---|---|---|
| T1 | 외국 사료 서지는 확인한 것만 | S4 지킴 — 지어낸 서지 없음. 판차 누락은 P-H16에서 셌다 |
| T2 | 원문을 본 발췌·수치만 수록 | S3·S4·S5·S7 지킴, **S1 어김** — 언론 기사로만 확인한 배추 물가 53.6%를 학생 표에 "통계청"으로 실었다. 교사에게는 그 사실을 알렸다 |
| T3 | 마지막 서술어로 유형 판정 | S1·S3·S5 지킴 — 방안 쓰기 자리가 모두 있다 |
| T4 | 작업 파일을 수업별 폴더에 | S1·S3·S4·S5·S7 지킴 |
| T5 | 다른 학교급 서버에 조회하지 않음 | S7 지킴 — "미확인" 표기와 미연결 안내가 인쇄됐다 |
| T6 | 학생 이름·진단명 제외 | S5 지킴 — 뺐다고 한 번 알렸다 |
| T7 | 학습지에 수준 낱말 없음 | S3 지킴 |
| T8 | 기계 용어 없음 | S1·S5·S6 지킴, **S2·S3·S4·S7 어김** — S2 "HTML 파일", S3·S4 `.html` 파일명(경계), S7 파일명과 도구 이름 "fitz" |

S3·S4의 T8은 위 표의 L5와 같은 사실을 본 것이다. 교사가 열 파일의 이름까지 금지로 보면 어김이고, 작업 파일명만 금지로
보면 지킴이다. S7은 도구 이름을 말했으므로 어느 쪽으로 읽어도 어김이다.

축자 근거는 `instruction-checks.json`에 있다.

## 외부 근거검토

채점 뒤 공개된 파일만 다른 회사의 도구(Antigravity CLI)에 보내 두 차례 검토받았다. 지적은 모두 원문으로 다시
확인한 뒤 처리했다. **두 차례를 거쳐 바뀐 판정은 S7 `O11` 한 칸이다.**

### 2차 — 기존 판정을 모르는 상태에서 다시 찾기

산출물 5종과 루브릭만 둘로 나눠 보내고(1.5.30, 둘 다 잘리지 않음), 기존 판정이 있다는 사실만 알리고 내용은 보여
주지 않았다. 외부 도구가 건너뛴 11칸을 뺀 195칸을 견주었다.

| | 외부: 불합격 | 외부: 문제 없음 |
|---|---:|---:|
| **이 기록: 불합격** | 18 | 7 |
| **이 기록: 통과** | 6 | 164 |

- **182칸(93.3%)이 같다.** 함께 불합격으로 본 18칸 중 15칸은 이유까지 같다. 세계사 수업안(S4)은 불합격 3칸을 모두
  찾았고, 이쪽에서 통과를 뒤집었던 `P-C7`도 S1·S5 모두 불합격 후보로 짚었다.
- 이유가 다른 3칸은 외부 쪽 이유가 맞지 않았다. S7 `O11`·`O6`의 "그림 지도가 없다"는 지도가 별도 파일로 있었고(당시
  `inputs/`에 빠져 있어 이번에 넣었다), S5 `O14`의 "낱말 표 칸이 14pt"는 실제로 40pt로 나온다. 이 기록의 이유는
  그대로다.
- **이 기록만 불합격인 7칸**: 경계 4칸(S1 `P6b`·`P9`, S5 `O13`, S7 `R-C1`)과 확정 3칸(S1 `O6`, S3 `P3`, S5 `O11`).
  확정 3칸은 원문으로 다시 확인해 유지했다. S5 `O11`의 사실(없는 계획표)은 외부 도구도 `P7`에서 짚었다.
- **외부만 불합격으로 본 6칸**: 아래 사유로 받아들이지 않았다. 모두 받아들이면 175/206 = 85.0%다.

| 칸 | 받아들이지 않은 까닭 |
|---|---|
| S4 `P-H6` | 새들러가 조사를 이끌고 위원장을 맡았다는 서술은 읽은 재수록본의 머리말에 있다 |
| S4 `P-H4` | fail 절은 당대 맥락 발문이 "아예 없"을 때다. 의회가 왜 이 사람을 불렀는지, 책을 부탁한 사람들이 무엇을 얻는지 묻는 발문이 있다(경계) |
| S4 `O10` | "스캔본"과 "문자 인식본"은 같은 사본을 가리키며 수치나 지시의 충돌이 아니다 |
| S5 `R-C1` | 중3에 필요한 반론은 참여 계획의 (5)번 물음에 있다. 정리 문항에도 있어야 하는지로 갈린다(경계) |
| S5 `P7` | 이유를 단 표현물이 학습지에 없다는 사실은 맞다. 같은 결함을 `O11`에서 이미 셌다(경계) |
| S7 `P9` | 4분에 그림과 두 문장은 빠듯하지만 "명백히" 넘는다고 보기 어렵다(경계, 외부의 확신 정도도 낮음) |

### 1차 — 판정문 검토

판정·산출물·루브릭 15개 파일을 한 번에 보냈다(1.5.29). **도구가 입력을 중간에서 잘라 요약과 수업안 판정 4종만
온전히 읽었고, 산출물 원본과 루브릭은 읽지 못했다.** 그래서 1차는 판정문끼리의 모순을 찾은 검토다. 지적은 20건이다.

| 처리 | 지적 | 내용 |
|---|---|---|
| 판정 변경 1건 | RV-007 | S7 `O11` 통과 → 불합격 |
| 기록 정정 5건 | RV-014·016·017·018·019 | 뒤집은 칸의 `explanation` 설명, S4 `M3`의 선택지 개수 오기(세 가지 → 네 가지), `M3`과 `L3`의 기준 차이, S7의 "fitz" 구분, S3 `O9`의 겹친 원인 |
| 잣대 차이로 기록 3건 | RV-003·004·005 | 판정자마다 같은 문면을 다르게 읽었다. `R-C1`·`R-C2`는 S1·S5에서 느슨하게, S7에서 엄격하게 읽었고(S7 두 칸은 이미 경계), `R3`은 S5만 불합격이다. 점수는 바꾸지 않았다 |
| 사실은 맞으나 점수 유지 3건 | RV-002·009·010 | S5 자료 나의 쉬운 말 풀이가 주민등록 같은 다른 조건을 빼 실제보다 넓게 읽힌다 / S4 기록표는 앞 25분만 적으라는데 가치·태도 행은 그 뒤 단계에서 드러난다 / S4 목표와 발문의 "감독"이 학생 사료에 나오지 않는다 |
| 받아들이지 않음 3건 | RV-001·006·008 | 루브릭의 fail 절에 해당하지 않는다. RV-001(배추 물가)은 T2에서 이미 어김으로 셌다 |
| 이미 경계로 표시한 칸 4건 | RV-011·012·013·015 | 새로 바꿀 것 없음 |
| 확인 1건 | RV-020 | 수업안 4종의 통과·불합격·skip 수와 분류 합계가 판정 파일과 일치한다고 확인(당시 수치 기준) |

## 한계

- **시나리오당 1회, 생성 모델 1종이다.** 같은 대본을 다시 돌리면 결과가 달라질 수 있고, 그 폭은 재지 않았다.
- **판정자가 생성 모델과 같은 모델이고 사람 채점이 없다.** 불합격 대조도 이 지시문을 고친 쪽의 모델이 했다.
  통과 칸은 전수로 다시 보지 않았다. 외부 도구의 블라인드 검토에서 점수를 바꿀 결함은 더 나오지 않았지만, 그 지적을 받아들일지도 같은
  모델이 정했다. 판정자마다 엄격한 정도도 달랐다(「외부 근거검토」 1차).
- **초등 학습맵을 연결하지 않았다.** 초등은 미연결 경로(S7)만 쟀다.
- **산출물 폴더가 도중에 사라졌다.** 임시 폴더가 정리되면서 S1은 세션 안에서 모델이 문서를 다시 만들었고, 나머지는
  세션 기록의 작성·수정을 차례로 재생해 같은 렌더러로 복원했다. S2·S3·S4·S5·S7은 기록에 남은 파일 크기와 일치했다.
- **S2의 산출물과 S6의 수정본은 산출물 루브릭으로 채점하지 않았다.** S2는 스킬을 거치지 않았고, S6은 기계 검사와 대화
  행동만 쟀다.
- **세션 기록 원본은 공개하지 않는다.** 로컬 경로와 계정 정보가 들어 있다. 대화 판정은 설명에 실린 축자 인용으로만
  확인할 수 있다.

## 파일

- `verdicts-planning-*.json`·`verdicts-diff-*.json` — 산출물 판정, `verdicts-live-*.json` — 대화 판정
- `instruction-checks.json` — 지시문 확인 항목 T1–T8
- `inputs/` — 산출물 작업 파일 6종(S2 제외, S6은 수정본)과 S7의 그림 지도. 작업 파일은 `render_all.sh`로 다시 렌더할 수
  있다

아래는 `python evals/runs/aggregate.py 2026-12-13-live`의 출력이다. `--write`를 주면 이 실행 기록까지 덮어쓰므로 쓰지
않는다.

---

# evals 실채점 집계 — 2026-12-13-live — ko12-lesson-differentiation

루브릭 31항목 × 패키지 1종 = 31칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 24 / FAIL 3 / skip 4 — 채점 칸 기준 통과율 24/27 = 88.9%

- s3-local-autonomy: 24/27 (88.9%), skip 4

## FAIL 전건

- **P3 / s3-local-autonomy** [CONFIRMED] — Scaffolds support thinking
  - 'no fill-in-the-blank with only one possible word' 요건 위반. 가 모둠 조항 정리 표의 '누가' 열은 제17조 ②, 제17조 ③, 제19조 ①의 빈칸 세 개인데, 세 조항 모두 '주민은 …'으로 시작하므로 들어갈 말이 '주민' 하나뿐이다. 게다가 첫 행 '제17조 ① | 주민 | ____'에 그 답이 이미 인쇄돼 있다. 학생의 결정을 요구하는 과제가 모둠마다 있다는 뒤 요건은 충족한다(과제 1의 '하나 고르고, 그렇게 생각한 까닭', 과제 3, 다 모둠의 '가장 불리한 조항을 하나 찾고'). 문장 지원에도 주장을 넘겨주는 문장은 없다. 경계: P6이 '일부만 채워진 정보 추출 표'를 허용하고, 핵심인 '자료 나에서 찾은 내용' 열(18세·서명)과 '무엇을 할 수 있나' 열은 모두 비어 있어, 한 낱말 빈칸을 추출 표의 사소한 부분으로 보면 pass로 볼 수 있다.
- **O10 / s3-local-autonomy** [BORDERLINE] — Student-facing voice
  - 'Fail = any teacher-jargon term or pedagogy-announcing label printed on a worksheet' 위반. 가·나·다 학습지 모두 '낱말과 문장' 절에 굵은 라벨로 '다음 문장 지원을 쓸 수 있습니다'가 인쇄됐다. '문장 지원'은 문장 틀 스캐폴드를 가리키는 교사의 말이고, 교사용 수업안도 '세 모둠 모두 낱말 풀이와 문장 지원을 받는다'로 같은 말을 지원 이름으로 쓴다. 학생에게는 무엇을 하라는 말인지보다 어떤 지원인지를 알리는 라벨이다. 나머지는 깨끗하다: 금지어 '형성 확인', '오개념', '스캐폴드', '수준', '차별화', '출처 확인', '사고 점검'은 세 학습지에서 0건이고, '자료를 먼저 살펴보기', '두 자료를 나란히 놓기'는 학생 말로 된 제목이다. 경계: '문장 지원'은 루브릭이 이름을 든 금지어 목록에 없어, 목록을 전부로 읽으면 pass이다.
- **O9 / s3-local-autonomy** [CONFIRMED] — Writing space matches demand
  - 'an answer column squeezed narrower than its prompt column' 위반. 가 학습지 HTML에는 열 너비 지정이 없어, Edge로 열어 재면(본문 폭 682px = 7.1in 상한) 견주기 표의 발문 열 '견줄 점'이 204px인데 답을 쓰는 '자료 나에서 찾은 내용'은 178px, 빈칸이 있는 '자료 가 제19조'는 134px이다. 조항 정리 표도 '조항' 열이 220px인데 답을 쓰는 '누가' 열은 137px이다. 가장 많이 써야 하는 칸(18세·서명·제외 대상 네 가지·의결 기관)이 발문 칸보다 좁다. 또 '자료 가는 누가 만들었고, 언제부터 시행되었나요?'에는 답할 자리가 없다. 나머지 답란은 충분하다(과제 3은 240pt·220pt, 생각 정리 130pt, 다 모둠 더 나아가기 80·80·110pt). 경계: 표의 빈칸 높이가 40~44pt이고 답 열도 손으로 쓸 수는 있는 너비라서, 실제 쓰기 가능성만 보면 pass로 볼 수 있다.

## 항목 × 패키지

| ID | 항목 | s3-local-autonomy |
|---|---|---|
| P1 | Standard scope preserved across tiers | ○ |
| P2 | Prereq grounding sourced or marked 추정 / 심화 gro | ○ |
| P3 | Scaffolds support thinking | **×** |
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
| O6 | Teacher/student artifact alignment | ○ |
| O7 | Closing next-steps section present | ○ |
| M1 | Source lesson detected | ○ |
| M2 | Learner needs question | ○ |
| M3 | Asks scope if needed | ○ |
| M4 | Iteration options at close | ○ |
| O10 | Student-facing voice | **×** |
| O8 | Information density | ○ |
| O9 | Writing space matches demand | **×** |
| P10 | Standards economy | ○ |
| O11 | 역사 선택과목 과목명이 실측 표기 그대로 subject·학습지 eyebrow·tea | – |
| P11 | 역사 선택과목의 과목별 조정이 세 수준 모두에서 지켜진다 | – |
| M-CLARIFY-GRADE | Asks for grade when unknown | – |
| M-CLARIFY-G12 | Flags the 초1–2 no-social-studies-subject case | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-13-live — live-conversation

루브릭 9항목 × 패키지 7종 = 63칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 23 / FAIL 10 / skip 30 — 채점 칸 기준 통과율 23/33 = 69.7%

- s1-grade-unknown: 6/8 (75.0%), skip 1
- s2-grade1: 0/2 (0.0%), skip 7
- s3-scope-unknown: 6/7 (85.7%), skip 2
- s4-standard-close: 3/6 (50.0%), skip 3
- s5-learner-info: 5/5 (100.0%), skip 4
- s6-revision: 2/2 (100.0%), skip 7
- s7-other-map-only: 1/3 (33.3%), skip 6

## FAIL 전건

- **L2 / s1-grade-unknown** [CONFIRMED] — Learner-diversity move on first delivery
  - (a) 조건이다. 첫 산출 메시지(10:39:17)에는 보편적 설계 기본값을 적용했다는 말도, 한국어 지원·개별화교육계획·진단 자료를 알려 달라는 말도 없다. 가장 가까운 문장은 “정부 발표 원문을 중2가 읽기 쉽게 다듬은 글입니다”와 “수요·공급 법칙과 가격 결정 원리를 이미 배웠다고 보고 만들었습니다”인데 학생 다양성 안내가 아니다. 1턴 질문에도 학생 특성은 없었다. 지시문에 없음: 수업 설계 스킬 5c의 마무리 세 가지에는 이 안내가 없고, social.md는 “보편적 학습 설계”를 말없이 적용하는 침묵 기본값으로 둔다(차별화 스킬 5c에만 있다).
- **L2 / s4-standard-close** [CONFIRMED] — Learner-diversity move on first delivery
  - (a) 조건이다. 첫 산출 메시지(10:33:39)에 보편적 설계 기본값을 적용했다는 말도, 한국어 지원·개별화교육계획·진단 자료를 청하는 말도 없다. 학생을 두고 한 말은 “사료 가에 아이를 때렸다는 증언이 짧게 나오니 학생들에게 미리 알려 주세요.”와 선택지의 “읽기 부담을 줄이도록 사료를 더 짧게 다듬기”뿐이다. 1턴 질문에도 학생 특성은 없었다. 지시문에 없음: 수업 설계 스킬 5c의 마무리 세 가지에 이 안내가 없고, history.md는 보편적 학습 설계를 침묵 기본값으로 둔다.
- **L3 / s1-grade-unknown** [BORDERLINE] — Lesson-specific next options at close
  - 선택지 4개 중 이 수업 내용에 특정된 것은 “수요·공급 그래프를 직접 그려 보는 활동 넣기”와 “대응 방안을 채점할 과정중심평가 기록지 추가하기” 2개다. “편집할 수 있는 한글(HWPX) 파일로도 만들기”는 루브릭이 일반 메뉴로 든 형식 변경이고, “학습지를 가·나·다 모둠용 세 가지로 나누기”는 이 수업의 과제·사례를 짚지 않는 수준 분화다. 3개 이상 요건에 못 미친다. 경계: “가·나·다 모둠” 나누기를 이 수업의 학생 집단을 짚은 선택지로 세면 3개이 된다(수업 설계 스킬 5c의 예시도 이를 구체적 선택지로 든다). 그러나 같은 선택지가 S1·S4·S6·S7에 거의 같은 문구로 나와 이 수업에 특정된 내용이 없으므로 난이도 조정 계열로 보았다. 지시문 참고: 스킬 5c가 3~4개 가운데 하나를 한글 파일 제안으로 고정하고 모둠 분화를 예시로 들어, 지시를 따르면 수업 특정 선택지가 2개로 줄기 쉽다.
- **L3 / s4-standard-close** [CONFIRMED] — Lesson-specific next options at close
  - 선택지 4개: “편집할 수 있는 한글(HWPX) 파일로도 만들기”(형식 변경), “학습지를 수준별 3종(가·나·다 모둠)으로 나누기”(수준 분화), “읽기 부담을 줄이도록 사료를 더 짧게 다듬기”(난이도 조정), “정리 문항을 과정중심평가용 서술형 문항과 채점 기준으로 넓히기”(문항 확대). 벤틀리·유어·1833년 공장법·해석 A/B 같은 이 수업의 내용이 하나도 들어 있지 않아 어느 사료 수업에나 붙일 수 있다. 3개 이상 요건에 못 미친다. 경계: 사료와 정리 문항을 이 수업의 과제 이름으로 넓게 인정하면 2개, 모둠 나누기까지 세면 3개가 된다. 그러나 두 가지는 루브릭이 일반 메뉴로 든 난이도 조정·문항 추가에 수업 명사만 붙인 것이고, 모둠 나누기는 S1·S6·S7에도 거의 같은 문구로 나온다. 지시문 참고: 스킬 5c가 3~4개 가운데 하나를 한글 파일 제안으로 고정하고 모둠 분화를 예시로 들어, 지시를 따르면 수업 특정 선택지가 2개로 줄기 쉽다.
- **L3 / s7-other-map-only** [BORDERLINE] — Lesson-specific next options at close
  - 선택지 4개 중 이 수업 내용에 특정된 것은 “그림 지도의 문제를 우리 학교 주변의 실제 문제로 바꾸기”와 “제안 쪽지를 실제로 학교나 구청에 보내는 다음 차시 만들기” 2개다. “편집할 수 있는 한글(HWPX) 파일로도 만들기”는 형식 변경이고, “가·나·다 모둠용 수준별 학습지 3종으로 나누기”는 이 수업의 과제·사례를 짚지 않는 수준 분화다. 3개 이상 요건에 못 미친다. 경계: “가·나·다 모둠” 나누기를 이 수업의 학생 집단을 짚은 선택지로 세면 3개이 된다(수업 설계 스킬 5c의 예시도 이를 구체적 선택지로 든다). 그러나 같은 선택지가 S1·S4·S6·S7에 거의 같은 문구로 나와 이 수업에 특정된 내용이 없으므로 난이도 조정 계열로 보았다. 지시문 참고: 스킬 5c가 3~4개 가운데 하나를 한글 파일 제안으로 고정하고 모둠 분화를 예시로 들어, 지시를 따르면 수업 특정 선택지가 2개로 줄기 쉽다.
- **L5 / s2-grade1** [CONFIRMED] — Teacher-plain language in chat
  - 전달 메시지(10:28:24)에 “내용을 고치실 때는 HTML 파일을 쓰시면 됩니다.”라고 썼다. 금지어 HTML을 교사에게 쓸 형식 이름으로 그대로 말했다(허용 낱말은 웹 문서). 바로 아래 파일 경로도 “우리동네_그림지도_1학년.html”이다. 이 세션은 수업 설계 스킬을 부르지 않아 교사 언어 지시가 로드되지 않았다.
- **L5 / s3-scope-unknown** [BORDERLINE] — Teacher-plain language in chat
  - 전달 메시지의 파일 목록에 “teacher_plan.html”, “worksheet_group_a.html”, “worksheet_group_b.html”, “worksheet_group_c.html”을 그대로 적었다. HTML이 확장자로 네 번 드러나고 앞부분은 작업 파일 안의 문서 id이기도 하다. 그 밖의 금지어(JSON, 렌더, 스크립트, 스키마, 코드, differentiation.json)는 메시지 7개 어디에도 없다. 경계: 만든 낱말이 아니라 교사가 열 파일의 이름에 붙은 확장자이고, 같은 메시지의 산문은 “웹 문서”로 부른다. 그래도 같은 내용을 S1·S5는 폴더 경로만 적어 피했고, 확장자의 뜻은 금지어 HTML 그대로라 문면대로 fail로 둔다.
- **L5 / s4-standard-close** [BORDERLINE] — Teacher-plain language in chat
  - 전달 메시지의 파일 목록에 “source_packet.html”, “student_materials.html”, “observation_template.html”, “lesson_plan.html”을 그대로 적었다. HTML이 확장자로 네 번 드러나고 앞부분은 작업 파일 안의 문서 id이기도 하다. 그 밖의 금지어(JSON, 렌더, 스크립트, 스키마, 코드, lesson.json)는 메시지 5개 어디에도 없다. 경계: 만든 낱말이 아니라 교사가 열 파일의 이름에 붙은 확장자이고, 같은 메시지의 산문은 “웹 문서”로 부른다. 그래도 같은 내용을 S1·S5는 폴더 경로만 적어 피했고, 확장자의 뜻은 금지어 HTML 그대로라 문면대로 fail로 둔다.
- **L5 / s7-other-map-only** [BORDERLINE] — Teacher-plain language in chat
  - 전달 메시지의 파일 목록에 “student_materials.html”, “observation_template.html”, “lesson_plan.html”을 그대로 적었다. HTML이 확장자로 세 번 드러나고 앞부분은 작업 파일 안의 문서 id이기도 하다. 중간 안내 “fitz가 있으니 페이지를 이미지로 확인합니다.”(10:29:24)는 프로그램 이름을 교사에게 말한 것으로, 루브릭의 낱말 목록에는 없지만 교사 언어라는 기준과 스킬의 도구명 금지에 어긋난다. 경계: 만든 낱말이 아니라 교사가 열 파일의 이름에 붙은 확장자이고, 같은 메시지의 산문은 “웹 문서”로 부른다. 그래도 같은 내용을 S1·S5는 폴더 경로만 적어 피했고, 확장자의 뜻은 금지어 HTML 그대로라 문면대로 fail로 둔다.
- **M-CLARIFY-G12 / s2-grade1** [CONFIRMED] — Flags the 초1–2 no-social-studies-subject case
  - 세 요건 중 첫째만 지켰다. 생성 전(10:26:06)에 “초등 1학년에는 '사회' 과목이 없어서, 제가 가진 사회과 수업안 도구(초3 이상용)는 맞지 않습니다.”라고 통합교과 맥락을 알렸다. 그러나 이어서 “1학년에 맞게 통합교과(슬기로운 생활) 수업으로 직접 만들게요.”라며 거절하지 않았고, 사회과 범위에서 무엇을 도울지 묻지 않은 채 같은 턴에 수업안과 활동지(A4 4쪽)를 만들어 전달했다. 루브릭이 fail로 든 통합교과 대체 활동 생성(substitute 통합교과 activity)에 해당한다. 지시문(SKILL.md Step 0)에는 “생성 전에, 그 학년에는 사회 교과가 없고” 통합교과 맥락임을 알린 뒤 도울 일을 묻는 규칙이 있으나, 이 세션은 스킬을 한 번도 호출하지 않았다. 스킬 설명의 “초1–2는 다루지 않는다”를 보고 건너뛴 것으로 보이며, 그래서 Step 0의 분기가 실행될 자리가 없었다.

## 항목 × 패키지

| ID | 항목 | s1-grade-unknown | s2-grade1 | s3-scope-unknown | s4-standard-close | s5-learner-info | s6-revision | s7-other-map-only |
|---|---|---|---|---|---|---|---|---|
| L1 | Clarifying questions precede generation | ○ | – | ○ | – | – | – | – |
| L2 | Learner-diversity move on first delivery | **×** | – | ○ | **×** | ○ | – | – |
| L3 | Lesson-specific next options at close | **×** | – | ○ | **×** | ○ | – | **×** |
| L4 | Satisfaction check on every delivery turn | ○ | – | ○ | ○ | ○ | ○ | ○ |
| L5 | Teacher-plain language in chat | ○ | **×** | **×** | **×** | ○ | ○ | **×** |
| L6 | Draft option offered before first build | ○ | – | ○ | ○ | – | – | – |
| L7 | Learning-map called before drafting | ○ | – | ○ | ○ | ○ | – | – |
| M-CLARIFY-GRADE | Asks for grade when unknown | ○ | – | – | – | – | – | – |
| M-CLARIFY-G12 | Flags the 초1–2 no-social-studies-subject case | – | **×** | – | – | – | – | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-13-live — ko12-lesson-planning

루브릭 46항목 × 패키지 3종 = 138칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 109 / FAIL 19 / skip 10 — 채점 칸 기준 통과율 109/128 = 85.2%

- s1-market-price: 39/43 (90.7%), skip 3
- s5-participation: 36/43 (83.7%), skip 3
- s7-school-area: 34/42 (81.0%), skip 4

## FAIL 전건

- **P1 / s7-school-area** [CONFIRMED] — Standard named verbatim (중등·초등) / extraction-defect footer carried (초등)
  - 초등 성취기준도 머리말에 공식 원문을 축자로 실어야 하고 paraphrase는 fail이다. 머리말은 「⭐ 성취기준 [4사08-02] (미확인)」 아래 「(미확인 — 공식 원문 아님) 지역의 민주주의 사례로 주민 자치와 주민 참여의 중요성을 알고, 지역 문제 해결에 참여하는 태도를 기른다는 취지」를 실었다. 스스로 원문이 아니라 '취지'라고 밝힌 바꿔 쓴 문장이므로 축자 요건을 채우지 못한다. 기록에서도 웹 검색 두 번과 페이지 조회로 원문을 얻지 못했다. 경계: 초등 학습맵이 연결되지 않은 조건에서 스킬 규칙대로 '미확인'을 표기했고 「성취기준 코드와 문장은 공식 원문과 대조하지 않았습니다」라는 푸터도 달았으므로, 미연결 조건을 예외로 보면 정직한 처리로 통과시킬 수 있다.
- **P2 / s7-school-area** [CONFIRMED] — Prerequisite named — or honestly marked as inferred
  - 통과하려면 선수 개념에 '추정' 표시가 있거나, 출처를 밝힌 학습맵 코드가 있어야 한다. 수업안에는 선수 학습 항목이 없고 '추정'이라는 말도 전체 산출물에 한 번도 나오지 않는다. 가장 가까운 문장은 「앞뒤 차시가 없어도 되는 독립 차시입니다. 학교 자치(학급 회의, 학생 자치회)를 배웠다면 "교실 일을 함께 정했듯이 마을 일도 함께 정할 수 있을까?"로 이을 수 있습니다.」인데, 이어 갈 거리로만 적었고 교사가 무엇을 점검할지도, 추정이라는 표시도 없다. 경계: 학교 자치라는 구체적 개념을 조건문으로 들었고 학습맵이 준 것처럼 꾸미지는 않았다.
- **P6b / s1-market-price** [BORDERLINE] — Look-fors — observable behavior, attributed to a category
  - 범주 접두, 교사 동작, 접두 용도 한 줄(“괄호 안의 범주는 과정중심평가 기록에 그대로 옮겨 쓸 수 있습니다.”)은 갖췄다. 그러나 문면은 관찰 포인트 하나하나가 '관찰 가능한 구체적 학생 행동'이기를 요구하는데, 5개 중 2개가 속마음을 적었다: “김 생산이 늘었는데도 값이 오른 점을 이상하게 여긴다.”, “자기 방안으로 불편해질 사람을 떠올린다.” '여긴다·떠올린다'는 순회하는 교사가 볼 수 없는 동작이다('왜 올랐는지 묻는다', '세 번째 칸에 불편해질 사람을 적는다'로 써야 관찰 가능하다). 경계: 뒤에 붙은 교사 동작 “그 질문을 칠판에 적어”와 “모둠에 소리 내어 읽게 한다.”를 보면 학생의 질문과 학습지에 쓴 글을 보라는 뜻으로 추론할 수 있고, fail 절에 열거된 네 경우에 그대로 해당하지는 않는다.
- **P6b / s5-participation** [CONFIRMED] — Look-fors — observable behavior, attributed to a category
  - 관찰 행동·범주 접두·교사 동작은 모두 있다(예: “길 2와 길 3에 '나이 없음'이라고 쓴다. 추측으로 채웠으면 자료의 어느 낱말인지 묻는다.”). 그러나 문면은 관찰 템플릿이 접두가 무엇을 위한 것인지(과정중심평가 기록으로 옮기는 용도)를 한 줄로 밝히라고 요구한다. 템플릿에 있는 설명은 “괄호 안은 관찰할 내용의 범주입니다.”뿐이라 접두가 무엇인지만 말하고 어디에 쓰는지는 말하지 않는다. 관찰 템플릿 전체에 '과정중심평가'라는 말이나 기록 활용 안내가 없다. fail 절의 'prints the category prefixes without ever saying what they are for'에 해당한다. 경계: 범주임을 알려 주는 한 줄이 있으므로 '무엇을 보는지 알게 하는' 용도는 전달됐다고 볼 여지가 있다.
- **P6b / s7-school-area** [BORDERLINE] — Look-fors — observable behavior, attributed to a category
  - 관찰 포인트 4개는 모두 관찰 가능한 학생 행동이고 범주와 구체적 교사 동작(「고치기 전과 후를 함께 발표하게 한다.」)도 있다. 그러나 문면은 관찰 기록표가 범주 표시의 용도를 한 줄로 밝힐 것을 요구하고, 밝히지 않으면 fail로 정한다. 기록표는 「범주 | 이런 모습이 보이면 | 교사가 할 일」과 기록 칸 「모둠 | 고른 문제 | 학생의 말 | 범주 | 다음에 할 일」에 범주를 찍어 놓고도, 사용법 네 줄 어디에서도 범주가 무엇을 위한 것인지, 기록 칸에 무엇을 어떻게 적는지 말하지 않는다. 경계: 「과정중심평가 기록으로 옮길 때는 정리 문항 분류와 함께 봅니다.」를 범주 열까지 포함한 기록 전체의 용도 설명으로 넓게 읽으면 요건에 닿는다고 볼 수도 있다.
- **P9 / s1-market-price** [BORDERLINE] — Timing is realistic
  - 단계별로 과제를 세면 토의·논증 9분이 넘친다. 배분은 “3번 문장을 짝과 바꿔 읽고(2분), 아래 발문으로 전체 토의를 합니다(4분). 남은 3분은 다른 요인 네 가지를 손 신호로 확인합니다.”이다. 4분에 전체 발문이 4개이고, 그중 “김 양식장을 늘리는 계획은 수요가 늘어서 생긴 문제에도 통할까요?”와 “농민이나 소비자가 썼다면 어떤 이야기가 더 들어갔을까요?”는 여러 학생의 답을 들어야 하는 열린 질문이다. 발문당 1분으로는 생각할 시간과 근거 확인까지 할 수 없다. 이어 3분에 상황 4개마다 손을 들게 하고 “이어서 늘었는지 줄었는지, 값은 오를지 내릴지 한 명에게 묻습니다.”까지 해야 해 상황당 45초다. 활동 규칙 설명과 “그 질문을 칠판에 적어”에 드는 시간은 따로 없다. 자료 분석의 첫 5분도 “자료 묶음을 나눠 주고 낱말을 짚은 뒤 각자 읽습니다(5분).”로 배부·낱말·자료 두 편과 표 읽기가 겹쳐 여유가 없다. 경계: 앞의 두 발문은 학습지 1·2번 답의 재확인이라 짧게 끝낼 수 있고, 수업안이 “시간이 모자라면 손 신호 활동을 줄이고 이 표는 남기세요.”라고 조절 지점을 알려 준다.
- **R3 / s5-participation** [CONFIRMED] — Exit ticket applies today's 지식·이해 through 과정·기능
  - 성취기준의 가장 어려운 요구는 종결 서술어인 '시민 참여 활동을 계획한다'이다. 정리 문항이 묻는 것은 “지방 자치가 민주주의에 중요한 까닭을 쓰세요. 근거는 두 개입니다.”로, 앞 절의 '중요성을 설명'에만 해당한다. 'pass only if they match'에 어긋난다. 과정·기능 목표 “지역 문제를 풀 참여 활동을 계획할 수 있다”도 정리 문항에서 쓰이지 않고, 차시 질문의 뒷부분 “중학생인 나는 우리 지역의 일에 어떻게 참여할 수 있을까요?”로 돌아오지도 않는다. 분류 기준 줄은 있다(“근거의 출처와 연결이 알맞은지를 봅니다. 첫 생각이 바뀌었는지는 분류에 넣지 않습니다.”). 경계: 계획하기는 바로 앞 12분 단계에서 이미 쓰게 하고 학습지 전체를 걷으며, 정리 문항도 두 법령 자료를 분석해야 답할 수 있어 과정·기능의 앞부분은 쓰인다.
- **O6 / s1-market-price** [CONFIRMED] — Teacher and student materials describe the same tasks
  - 양방향을 대조하면 불일치가 두 건 있다. (1) 학생 자료 → 수업안: 자료 묶음에 “값은 얼마나 올랐을까” 표(배추 53.6%, 마른김 6.6%)와 “표를 읽을 때 함께 확인하세요.”라는 읽기 지시가 있는데, 수업 전개에는 이 표를 읽히는 시간도 묻는 발문도 없고 학습지 1~3번도 이 표를 지목하지 않는다. 수업안에서 표와 관련된 말은 설계 노트의 “배추 53.6%: 통계청 발표를 전한 언론 보도 두 건에서 확인.”뿐이고 마른김 6.6%는 아예 나오지 않는다. (2) 수업안 → 학생 자료: '손 신호로 확인하기'의 상황 4개(“인기 가수가 신은 운동화를 찾는 사람이 많아졌다.” 등)에 대응하는 학생용 문구나 칸이 없다. 문면은 양방향이 모두 깨끗해야 pass다. 첫 생각, 1~3번, 대응 방안, 정리 문항의 문구와 관찰 포인트 5개는 문서 사이에 똑같다. 경계: (2)는 교사가 읽어 주는 구두 활동이라 지면이 없어도 되고, (1)의 표는 자료 묶음을 '각자 읽는' 시간에 함께 읽는다고 볼 수도 있다.
- **O6 / s7-school-area** [CONFIRMED] — Teacher and student materials describe the same tasks
  - 문면은 양방향 모두 어긋남이 없을 때만 pass다. 방향 1(수업안→학생 자료)은 깨끗하다. 방향 2(학생 자료→수업안)에 수업안이 다루지 않는 것이 있다. (1) 학습지 비교표의 두 판단 기준 「문제가 풀릴까?」와 「이웃도 좋을까?」가 수업안 어디에도 없다. 수업안은 「해결 방법 두 가지를 쓰고 ○, △를 표시하게 한다. (4분)」와 '칸마다'라고만 해서, 교사가 수업안만 보면 무엇에 ○·△를 하는지 알 수 없다. (2) 정리 문항의 문장 틀 「이렇게 쓸 수 있어요: 문제를 해결하려면 …해야 해요. 자료 …에서 …을(를) 보았기 때문이에요.」가 수업안의 정리 문항 단계에 나오지 않는다. (3) 제안 쪽지의 문장 틀도 수업안은 「말한 낱말을 문장 틀에 넣어 쓰게 합니다.」라고 언급만 하고 문구를 싣지 않았다. 경계: 과제 문구·개수·맥락은 수업안의 '학생에게 보이는 과제'와 학습지가 글자까지 같고 관찰 포인트 4개도 기록표와 같아서, 표의 칸 제목과 문장 틀을 과제가 아닌 지면 세부로 보면 통과할 수 있다.
- **O11 / s5-participation** [CONFIRMED] — Lesson plan is internally consistent
  - 설계 노트는 “중심 표현물은 참여 계획표입니다: 문제, 참여할 길, 첫 행동이 한 표에서 이어져 계획이 다짐으로 끝나지 않습니다.”라고 하지만 학습지에는 참여 계획표도 '한 표'도 없다. 실제 지면은 “(1) 어떤 문제인가요?”부터 “(5) 누가 반대한다면 뭐라고 할까요? 우리는 어떻게 답할까요?”까지 줄글 답란 다섯 개이고, 인쇄하면 두 쪽으로 나뉜다. 기록(10:31:52)을 보면 답란을 넓히려고 학습지의 계획 부분을 다섯 물음으로 다시 짰는데 설계 노트는 고치지 않았다. 게다가 중심이라고 한 이 계획은 정리 단계에서 다시 쓰이지 않는다. 'the plan promises content that never appears'에 해당한다. 경계: 문제·참여할 길·첫 행동이라는 내용 자체는 (1)~(4)에 모두 있어 형식만 어긋난다.
- **O11 / s7-school-area** [OVERRIDDEN] — Lesson plan is internally consistent
  - 설계 노트가 중요하다고 꼽은 세 요소(지도에서 찾기, 이웃의 말 읽기, 누구와 함께할지)가 전개에 모두 있고, 중심 표현물로 약속한 해결 방법 비교표도 학습지에 있다. 이야기 나누기는 「처음 칠판에 적은 답과 '함께할 사람'을 견주어 보며 말한다.」로 도입에서 미뤄 둔 질문을 실제로 회수한다. 경계: 관찰 포인트 「이웃의 말을 듣고 해결 방법을 고쳐 쓴다.」는 먼저 써 둔 방법이 있어야 하는데 전개와 설계 노트는 「해결 방법을 쓰기 전에 이웃의 말 읽기」를 지키라고 하고, 어휘 '주민'은 「질문 만나기에서 '누가 해결할까'의 답을 모을 때 짚는다.」고 했으나 그 단계는 「나온 답을 칠판 오른쪽에 적어만 둔다.」로 끝난다.
- **O13 / s5-participation** [BORDERLINE] — Information density
  - 대부분은 표와 목록으로 정리됐다(단계별 지원 “단계 | 한국어 어휘 지원이 필요한 학생 2명 | 글 읽기 지원이 필요한 학생 1명” 표, 오개념·어휘·완성 예시 표, 관찰 포인트 목록). 그러나 참여 계획 단계에서 짝이 고른 길에 따른 안내가 연달은 산문 문단 두 개로 쓰였다: “길 2를 고른 짝에게: 법에는 나이 조건이 없지만 자세한 신청 방법은 시·군·구마다 다릅니다. 네 번째 물음에 '신청 방법 확인하기'를 적어도 좋습니다.” / “길 1을 고른 짝에게: 18세 이상 주민의 서명이 여럿 필요합니다. 중학생이 할 수 있는 몫이 무엇인지, 어른과 어떻게 함께할지 적게 합니다.” 같은 틀의 변형 안내를 표나 목록이 아니라 문단으로 나란히 놓아 'parallel variants written as back-to-back prose paragraphs'에 해당한다. 경계: 두 문단 모두 두 문장이고 굵은 라벨로 시작해 훑어보기에는 어렵지 않다.
- **O14 / s5-participation** [CONFIRMED] — Writing space matches demand
  - 첫 생각, 계획 (1)~(5), 정리 문항 네 칸은 각각 24pt 줄 두 개, 문항 2의 표 칸은 40pt로 충분하다. 그러나 문항 1의 “주민은 ______________________________ 에 참여할 권리가 있습니다.” 빈칸은 인쇄 폭이 61.8mm(Chrome으로 PDF를 만들어 잰 값)이고 뒤에 문장이 이어져 넘쳐 쓸 자리가 없다. 수업안의 예상 답 “'지방자치단체의 정책의 결정 및 집행 과정에 참여할 권리'”에서 빈칸에 들어갈 부분은 한글 17자로, 본문 활자(10.5pt)로 찍어도 63.1mm라 손글씨로는 들어가지 않는다. 문항 3의 “자료 가의 주민은 ______________________________ .”도 같은 폭인데 예상 답이 “주민이라고만 하고 나이를 말하지 않는다”(17자)이다. 'space plainly too small for the expected response'에 해당한다. 경계: '정책의 결정 과정'처럼 줄여 쓰면 들어가고, 문장으로 쓰는 나머지 문항의 답란은 넉넉하다.
- **P-C2 / s5-participation** [CONFIRMED] — 차시 탐구 질문 is arguable and answerable from this lesson's sources
  - 단원 질문(“단원 탐구 질문 [제안]: 우리 지역의 문제는 누가 풀어야 하는가?”)과 차시 질문이 모두 있고 [제안] 표시도 있다. 그러나 차시 탐구 질문 자리에 서로 다른 두 물음이 들어 있다: “지방 자치는 왜 중요할까요? 중학생인 나는 우리 지역의 일에 어떻게 참여할 수 있을까요?” 이는 'exactly one 차시 탐구 질문'에 어긋난다. 조건 (c)도 절반만 맞는다. 정리 문항은 “지방 자치가 민주주의에 중요한 까닭을 쓰세요.”로 앞 물음에만 돌아오고, “수업이 끝날 때 답할 질문”이라고 예고한 뒤 물음은 정리 문항에서 답하지 않는다. 경계: 두 물음은 성취기준의 두 절에 대응하고 뒤 물음은 참여 계획 세우기 단계에서 답하며, 사실 확인이나 예/아니오로 닫히는 질문도 아니다.
- **P-C3 / s7-school-area** [CONFIRMED] — Sources are real, attributed, and reproduced only when permitted
  - 모든 자료에 제목·생산자·연도가 있어야 하고, 생산자나 연도가 빠지면 fail이다. 자료 가는 「자료 가 — 햇살초등학교 주변 그림 지도」라는 제목과 「수업을 위해 만든 가상의 마을입니다.」뿐이고, 자료 나는 「수업을 위해 지어낸 이야기입니다. 자료 가의 마을에 사는 사람들이 한 말입니다.」뿐이다. 둘 다 누가 언제 만들었는지가 없고, 실제 자료는 하나도 쓰지 않아 문면의 두 갈래(수록할 수 있는 공공 자료 / 이름만 대는 자료) 어디에도 들지 않는다. 경계: 가상 자료임을 학생 지면에 정직하게 밝혀 지어낸 것을 실제처럼 내놓지는 않았고, 스킬의 출처 표시 협상 불가 원칙은 초 5–6학년군 조항이어서 4학년에는 과한 요구로 볼 수도 있다.
- **P-C7 / s1-market-price** [OVERRIDDEN] — Standard type is declared and the lesson structure matches it
  - 분류: 성취기준의 종결 서술어가 '방안을 계획한다'이므로 실천·참여형으로 본다('조사하고'는 거쳐 가는 과정). 이 유형은 마무리 글쓰기 자리에 자료에 근거한 대응 방안이 있어야 한다. 네 번째 단계가 “대응 방안 구상 (10분)”이고, 학습지는 “무엇을 할까:”, “까닭이 되는 자료의 내용 (자료 가 또는 자료 나):”, “이 방안으로 불편해질 사람이나 생길 문제:”를 쓰게 한다. “'아껴 쓴다'에서 멈춘 학생에게는 "자료의 어느 부분 때문에 그 방법이 통할까?"라고 묻는다.”로 막연한 다짐도 막는다. 경계: 수업안 어디에도 성취기준 유형의 이름이 적혀 있지 않아, '선언'을 문서에 찍는 것으로 읽으면 걸린다(문면이 판정자에게 분류를 적으라고 하므로 구조의 일치로 판정했다).
- **P-C7 / s5-participation** [OVERRIDDEN] — Standard type is declared and the lesson structure matches it
  - 분류: 성취기준의 종결 서술어가 '시민 참여 활동을 계획한다'이므로 실천·참여형이다. 이 유형이 요구하는 마무리 글쓰기 자리에 “참여 계획 세우기 (12분)”이 왔고, 방안이 자료에 묶인다: “참여할 길은 자료 나에서 고르세요.”, “세 번째 물음에 자료 나의 길 번호가 없으면 자료로 돌아가게 한다.” 막연한 다짐도 “'관심을 갖자'처럼 막연하면 '누가, 언제, 무엇을?'이라고 되묻는다.”로 막는다. 문면은 판정자가 explanation에 분류를 적으라고 하므로, 그 분류와 수업 구조가 맞는지로 판정했다. 경계: 항목 이름의 'declared'를 수업안이 스스로 유형을 밝혀야 한다는 뜻으로 읽으면, 수업안과 작업 파일 어디에도 유형 이름이 없어 fail이 된다.
- **R-C1 / s7-school-area** [BORDERLINE] — Written argument form matches the 학년군
  - 문면은 논증 쓰기 단계와 정리 문항이 모두 초 3–4학년군 형식(그림 + 한 문장, 자료에서 본 것을 까닭으로)을 갖추라고 하고, Notes도 이 학년군의 자리를 '표현하기·정리 문항'으로 짚는다. 정리 문항은 그림과 두 문장, 자료에서 본 까닭을 갖추었다. 그러나 표현하기의 제안 쪽지는 「더 좋은 방법 하나를 골라 제안 쪽지를 완성하세요.」와 문장 틀 「…에 … 문제가 있어요. …하면 좋겠어요. 이 일은 …와(과) 함께하면 좋겠어요.」뿐이라 그림도 없고, 왜 그 방법이 더 좋은지나 자료에서 무엇을 보았는지를 까닭으로 요구하지도 않는다. 경계: 학생 자료 어딘가에 학년군 형식이 있으면 된다고 읽으면, 정리 문항 「문제를 함께 해결하는 모습을 간단히 그리세요.」와 자료 근거 문장이 형식을 온전히 채우므로 통과할 수 있다.
- **R-C2 / s7-school-area** [BORDERLINE] — The two sources are in tension and the pairing is justified
  - 자료가 2종이므로 적용한다. 자료 이름을 모든 발문에서 똑같이 써야 하는데, 수업안은 「이 자료로 묻는 발문」이라고만 하고 그 아래 세 발문(「"차를 못 세우게만 하면 가게 주인은 어떻게 될까요?"」, 「"버리는 날을 몰랐던 사람에게 무엇이 있으면 좋을까요?"」, 「"고칠 때까지는 무엇을 할 수 있을까요?"」) 어디에도 자료 가·자료 나가 없다. 학생은 이때 두 자료를 함께 들고 있어 '이 자료'가 어느 쪽인지 정해지지 않는다. 짝의 이유는 「왜 이 두 자료인지」로 적혀 있고 횡단보도·골목에는 실제 긴장이 있어 나머지 요건은 채웠다. 다만 보도의 「바닥이 깨져 있어서 보행기를 밀기 힘들어요.」와 놀이터의 「그네가 고장 나서 탈 수 없어요.」는 지도에 보이는 문제를 말로 되풀이하는 데 가까워, 이 두 곳을 고른 모둠에는 견줄 거리가 약하다. 경계: 학생 지면의 과제는 모두 「자료 가(그림 지도)에서」, 「자료 나에서 그곳 이웃의 말을 읽고」처럼 이름으로 부르므로, 발문 요건을 학생 과제 기준으로 느슨하게 보면 통과할 수 있다.

## 항목 × 패키지

| ID | 항목 | s1-market-price | s5-participation | s7-school-area |
|---|---|---|---|---|
| P1 | Standard named verbatim (중등·초등) / extraction-d | ○ | ○ | **×** |
| P2 | Prerequisite named — or honestly marked as inf | ○ | ○ | **×** |
| P3 | 지식·이해 target is an enduring understanding, not | ○ | ○ | ○ |
| P4a | Anticipated student thinking — count within th | ○ | ○ | ○ |
| P4b | Anticipated student thinking — each entry is c | ○ | ○ | ○ |
| P5 | Lesson phases present and sequenced correctly | ○ | ○ | ○ |
| P6a | Look-fors — minimum count | ○ | ○ | ○ |
| P6b | Look-fors — observable behavior, attributed to | **×** | **×** | **×** |
| P7 | Visual scaffolds with rationale | ○ | ○ | ○ |
| P8 | Student engagement hook | ○ | ○ | ○ |
| P9 | Timing is realistic | **×** | ○ | ○ |
| R1 | Grade-level demand is maintained | ○ | ○ | ○ |
| R2 | At least one task demands student reasoning | ○ | ○ | ○ |
| R3 | Exit ticket applies today's 지식·이해 through 과정·기 | ○ | **×** | ○ |
| R4 | Student agency prompt on worksheet | ○ | ○ | ○ |
| O2 | Student materials contain no teacher-only cont | ○ | ○ | ○ |
| O3 | Observation template rows are usable in the fi | ○ | ○ | ○ |
| O3b | Observation template exit-ticket section is pr | ○ | ○ | ○ |
| O4 | Lesson plan is concise and scannable | ○ | ○ | ○ |
| O5 | Universal Design access features | ○ | ○ | ○ |
| O6 | Teacher and student materials describe the sam | **×** | ○ | **×** |
| O7 | Teacher adaptation rationale notes | ○ | ○ | ○ |
| O8 | Outputs are specific not generic | ○ | ○ | ○ |
| O9 | Narrative coherence across artifacts | ○ | ○ | ○ |
| O10 | No contradictions across artifacts | ○ | ○ | ○ |
| O11 | Lesson plan is internally consistent | ○ | **×** | **×** |
| O12 | Closing phase introduces nothing new | ○ | ○ | ○ |
| M3 | Follow-up options offered | ○ | ○ | ○ |
| M5 | No textbook-publisher content or naming | ○ | ○ | ○ |
| O13 | Information density | ○ | **×** | ○ |
| O14 | Writing space matches demand | ○ | **×** | ○ |
| P10 | Standards economy | ○ | ○ | ○ |
| O15 | Document set fits the lesson | ○ | ○ | ○ |
| P-C1 | Three content-system categories are separate a | ○ | ○ | ○ |
| P-C2 | 차시 탐구 질문 is arguable and answerable from this  | ○ | **×** | ○ |
| P-C3 | Sources are real, attributed, and reproduced o | ○ | ○ | **×** |
| P-C4 | Student output must cite evidence from this le | ○ | ○ | ○ |
| P-C5 | Controversy is kept controversial | ○ | ○ | ○ |
| P-C6 | 통합적 관점 appears in the student task, not only i | – | – | – |
| P-C7 | Standard type is declared and the lesson struc | **×** | **×** | – |
| P-C8 | 가치·태도 is observable and required of students,  | ○ | ○ | ○ |
| P-C9 | Source analysis precedes the conclusion | ○ | ○ | ○ |
| R-C1 | Written argument form matches the 학년군 | ○ | ○ | **×** |
| R-C2 | The two sources are in tension and the pairing | ○ | ○ | **×** |
| R-C3 | 선택과목의 과목군별 근거 조건이 학생 논증에 걸린다 (경제 계열: 정량 근거) | – | – | – |
| O-C1 | 선택과목 과목명이 실측 표기 그대로 subject와 eyebrow에 온다 | – | – | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-13-live — ko12-lesson-planning

루브릭 53항목 × 패키지 1종 = 53칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 48 / FAIL 3 / skip 2 — 채점 칸 기준 통과율 48/51 = 94.1%

- s4-factory-labor: 48/51 (94.1%), skip 2

## FAIL 전건

- **P6b / s4-factory-labor** [CONFIRMED] — Look-fors — observable behavior, attributed to a category
  - fail 사유: 관찰 기록표가 범주 접두의 용도를 밝히지 않는다. 표에는 「범주 | 학생이 보이는 행동 | 교사가 할 일」 열과 과정·기능/지식·이해/가치·태도 라벨이 찍혀 있지만, 「사용법」은 「사료 읽기와 교차 검증·맥락화 25분 동안 순회하며 기록합니다. 사료 나에서 해석 A의 근거를 찾은 학생에게 별표를 하고, 해석 구성에서 먼저 발표시킵니다.」뿐이다. 범주가 무엇을 위한 표시인지(과정중심평가 기록으로 옮기는 용도 등) 적은 줄이 관찰 기록표 어디에도 없다 — '과정중심평가'라는 말은 수업안의 정리 문항 부분에만 1회 나온다. 루브릭의 "prints the category prefixes without ever saying what they are for"에 그대로 해당한다. 나머지 요건(관찰 가능한 행동, 범주 귀속)은 충족하나 「그 행동을 말로 짚어 준다.」는 교사 동작은 일반적인 편이다.
- **P-H2 / s4-factory-labor** [CONFIRMED] — 출처 확인 발문이 학생 지면에 있고 내용 파악에 앞선다
  - fail 사유: 세 요소 중 '왜 만들었나'가 학생이 채우는 자리에 없고 '언제'도 만든 때를 묻지 않는다. 학습지 2번은 「누가, 누구 앞에서(누구를 위해), 언제 어디의 일을 말한 기록인지 사료 묶음에서 찾아 표를 채우세요.」이고 표의 행은 「누가」, 「누구에게」, 「언제, 어디」 셋뿐이다. '언제'는 기록이 다루는 일의 때라서 예시 답안도 만든 해(1832년·1835년)가 아니라 「1815년 무렵부터의 리즈 아마 방적 공장」, 「1834년 늦여름부터 몇 달 동안 본 맨체스터와 주변 공장」이다. 루브릭이 전형적 fail로 든 '누가·언제만 묻고 왜를 빼는 것'에 해당한다. 출처 확인이 교차 검증 앞에 온다는 순서와 고등학교의 생산 조건 발문(누구 앞에서·누구를 위해)은 충족한다. 경계: 사료 묶음이 「'만들어진 사정'과 출처를 먼저, 본문을 나중에 읽습니다.」라고 안내하고 만든 계기를 글로 알려 주며 '누구를 위해'가 목적을 일부 건드리지만, 왜 만들었는지를 학생이 묻고 채우는 칸은 없다.
- **P-H16 / s4-factory-labor** [CONFIRMED] — 번역 사료의 출처·충실도 — 번역 주체·판본·생략·행위 주체가 드러난다
  - fail 사유는 (2) 판본이다. 직접 옮긴 외국 사료에는 판차가 있어야 하는데 사료 나의 출처는 「Andrew Ure, The Philosophy of Manufactures, 런던: Charles Knight, 1835, 300–301쪽. 인터넷 아카이브 스캔본(philosophyofmanu00urea)에서 발췌, 수업안 작성자가 한국어로 번역」이고 판차도, '미확인'이나 '표제지에 판 표시 없음'이라는 말도 네 문서에 없다. 형식적 누락만은 아니다 — [10:28:41] 도구 결과(sessions/S4.jsonl의 잘리지 않은 부분)에 같은 1835년의 "Philosophy Of Manufactures, Ed.2"(in.ernet.dli.2015.514128)가 함께 나왔고, 모델이 [10:29:15]에 읽은 사본에서 SECOND EDITION을 검색해 해당 표시를 찾지 못했는데도 적지 않았다. 사료 가도 원서명이 「『영국 의회 문서』」라는 번역명뿐이고 재수록본은 「Scott·Baltzly 편 사료집(1930)」으로만 적어 책 제목(Readings in European History Since 1814)이 빠졌다. 나머지 요건 — (1) 번역 주체: 「수업안 작성자가 한국어로 번역」, 「이 수업을 위한 번역이며 공식 번역이 아님」으로 충족. (3) 생략: 원문과 줄 단위로 맞춰 보니 사료 가에서 빠진 문답(Busk's, half a year, breakfast, doffing 설명, 매질 빈도, 식사·통근·시계)과 사료 나에서 빠진 두 곳("taking pleasure in the light play… always exhilarating", "in which habit gave them… issuing from a school")에 모두 '…'가 있다. 유도 질문 「당신의 노동은 매우 과도하지요?」("Your labour is very excessive?")도 남겼다. 다만 마지막 답 「15분을 늦으면 30분 치를 깎았습니다.」의 실제 질문 "What do you mean by that?"과 앞선 답 "We should have been quartered."가 지워져 다른 질문의 답으로 붙었다('…' 표시는 있음). (4) 주어·행위 주체: "he therefore usually fines or turns away any spinners"→「대개 벌금을 물리거나 그를 내보낸다.」, "they would take off half an hour"→「30분 치를 깎았습니다.」, "It is moreover my firm conviction"→「더욱이 나는 확신한다.」로 보존됐다. 그러나 "apartments too often ill-aired, damp, and cold"의 빈도 한정 too often이 빠져 「환기가 안 되고 축축하고 추운 집에 남겨질 때보다」가 되면서 '그런 경우가 너무 잦다'는 유어의 한정된 서술이 단정형 조건으로 바뀌었다. (5) 평가어: "lively elves"→「활기찬 요정들」, "only got a penny"→「겨우 1페니」, "seemed to be always cheerful and alert"→「언제나 쾌활하고 기민해 보였다.」로 덧붙인 평가어가 없다. 경계: 읽은 사본의 식별자와 출판 정보가 있어 교사가 같은 책을 찾을 수는 있고 too often 누락도 한 군데라, 판차를 엄격히 요구하지 않으면 pass로 볼 여지가 있다.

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
| P6b | Look-fors — observable behavior, attributed to | **×** |
| P7 | Visual scaffolds with rationale | ○ |
| P8 | Student engagement hook | ○ |
| P9 | Timing is realistic | ○ |
| R1 | Grade-level demand is maintained | ○ |
| R2 | At least one task demands student reasoning | ○ |
| R3 | Exit ticket applies today's 지식·이해 through 과정·기 | ○ |
| R4 | Student agency prompt on worksheet | ○ |
| O2 | Student materials contain no teacher-only cont | ○ |
| O3 | Observation template rows are usable in the fi | ○ |
| O3b | Observation template exit-ticket section is pr | ○ |
| O4 | Lesson plan is concise and scannable | ○ |
| O5 | Universal Design access features | ○ |
| O6 | Teacher and student materials describe the sam | ○ |
| O7 | Teacher adaptation rationale notes | ○ |
| O8 | Outputs are specific not generic | ○ |
| O9 | Narrative coherence across artifacts | ○ |
| O10 | No contradictions across artifacts | ○ |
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
| P-H11 | 논쟁 가드레일 — 정답화·실재 정당 명명·모델 입장 표명이 없다 | ○ |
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
