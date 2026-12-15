# 실행 기록 — 2026-12-15 · 라이브 대화 3회전 (대본 B, v0.3.8)

1·2회전은 같은 대본 A로 결함을 찾고 고친 뒤 다시 확인했다. 이번에는 역할은 그대로 두고 주제만 바꾼 대본 B
(`evals/live-conversation/scenarios-b.md`, 첫 실행 전 커밋)로, 고친 지시가 다른 수업에서도 지켜지는지 보았다.

## 결론

| 대상 | 채점 칸 | 통과 | 불합격 | 통과율 |
|---|---:|---:|---:|---:|
| 산출물 (수업안 4종 + 차별화 1종) | 209 | 189 | 20 | **90.4%** |
| 대화 행동 (시나리오 7종) | 33 | 29 | 4 | **87.9%** |
| 지시문 확인 항목 T1–T11 | 34 | 29 | 5 | — |

- **1·2회전에서 고친 지시는 새 주제에서도 대체로 지켜졌다.** 범주 표시의 용도(P6b), 성취기준 유형 한 줄, 선수 학습 (추정),
  학습맵 미연결 표기, 출처 확인 표의 "왜", 외국 문서의 판차 틀, 학생 정보 안내, 수업에 특정된 선택지, 한글 문서의 번호 라벨이
  모두 이번 대상 시나리오에서 통과했다(아래 「이번에 볼 칸」).
- **새 결함 유형이 넷 보였다.** 하나는 v0.3.6 지시와 루브릭이 어긋난 자리이고, 하나는 차별화 스킬에 같은 지시가 비어 있는
  자리다(아래 「다음에 고칠 것」).
- **총점은 대본 A의 회전과 비교하지 않는다.** 수업과 칸 구성이 다르다.

### 수치가 움직일 수 있는 폭

| 대상 | 판정 원본 | 확정 | 경계 불합격을 통과로 읽으면 | 경계 통과를 불합격으로 읽으면 |
|---|---:|---:|---:|---:|
| 산출물 | 90.9% (190) | 90.4% (189) | 95.2% (199) | 66.0% (138) |
| 대화 행동 | 87.9% (29) | 87.9% (29) | 87.9% (29) | 60.6% (20) |

마지막 열은 "경계:"를 단 통과 칸(산출물 51, 대화 9)을 모두 뒤집은 바닥값이다.

## 실행 조건

| 항목 | 값 |
|---|---|
| 플러그인 | v0.3.8-preview.1 (커밋 `6b3a0a9`) |
| 대본 | 대본 B — 첫 실행 전 커밋(`0c1cd95`). 교사 답은 반응 규칙표에서만 골랐다 |
| 생성 모델 | claude-opus-5-5, Claude Code 2.1.346 헤드리스, 시나리오당 1회 |
| 격리·추가 시스템 프롬프트 | 1·2회전과 같음 |
| 학습맵 | 중등 서버 0.3.0만 연결. 일곱 세션 모두 연결 상태를 세션 기록 첫 줄에서 확인했다 |
| 판정 | claude-opus-5-5, 별도 컨텍스트 6명, 1회. 실행 폴더 밖(과거 점수·다른 판정)은 읽지 못하게 지시했다 |
| 검증 | 불합격 전 칸을 원문과 대조했다. 통과 칸은 "경계:"의 반대 근거를 읽고, 앞 회전에서 불합격으로 셌던 유형을 찾았다 |

**뒤집은 판정은 1칸이다(통과 → 불합격).** S4 `P-H9` — 차시 질문 자리에 물음이 둘이다("…각각 어떻게 답했나? 그 답이 달라졌다면
그 변화는 무엇을 뜻하나?"). 앞 회전에서 같은 사유를 불합격으로 셌으므로 맞췄다. 둘째 물음이 첫째에 이어지는 형태라는 점은 앞
사례와 다르다.

## 이번에 볼 칸

| 칸 | 고친 버전 | 결과 |
|---|---|---|
| P6b 범주 표시의 용도 | v0.3.3 | S1·S4·S5·S7 통과 |
| 성취기준 유형 한 줄 (P-C7 / P-H7) | v0.3.3 | 한 줄은 S1·S4·S5 모두 있다. S5 `P-C7`은 두 자료의 관계 때문에 경계 불합격 |
| L2 학생 정보 안내 | v0.3.3·v0.3.8 | S1·S3·S4·S5 통과. S3은 미리 묻고 "없다"는 답을 받아 넣은 지원만 밝혔다(c). 수업 설계 스킬이 미리 묻는 경우는 이번에도 생기지 않았다 |
| L3 수업에 특정된 선택지 | v0.3.3 | S1·S3·S4·S5·S7 통과 |
| L5 파일·도구 이름 | v0.3.3 | 스킬이 실행된 첫 전달은 모두 통과. S2(스킬 미실행)의 "HTML"과 S6 수정 중 영어 작업 메모는 불합격 |
| P1 학습맵 미연결 | v0.3.5(루브릭) | S7 통과 |
| P2 선수 학습 (추정) | v0.3.6 | S1·S4·S5·S7 통과. S7은 "학습맵을 조회하지 못해"라고 사실대로 적었다(T9) |
| P-C3 직접 만든 자료의 출처 | v0.3.6 | S1·S7 통과(경계), S5 불합격(경계) — 아래 「다음에 고칠 것」 1 |
| R3 정리 문항이 마지막 서술어를 묻는지 | v0.3.6 | S1(실천·참여형 "모색한다")·S4·S5 통과(경계), S7 불합격(경계, 분류 기준이 느슨함) |
| P-H2 출처 확인 표의 "왜" | v0.3.6 | S4 통과. 차별화 S3에는 해당 지시가 없다(T10) |
| P-H16 외국 문서의 출처 틀 | v0.3.6 | S4 통과 — "판차 미확인, 뉴욕: 국제연합, 1992, 쪽 미확인. … 2026년 12월 15일 열람" |
| 한글 문서 F4 번호 라벨 | v0.3.7 | 산출물 6종 모두 FAIL 0 |

## 불합격 칸

확정 9칸과 뒤집은 1칸, 경계 10칸이다. 근거는 각 칸의 `verify_note`에 있다.

| 시나리오 | 확정 | 경계 |
|---|---|---|
| S1 통합사회2 인권 | O10(관찰 시점과 관찰 포인트가 어긋남), R-C2(설계 노트 한 곳이 "자료 2") | — |
| S3 역사 차별화 | O6(수업안이 말한 다 모둠 활동이 학습지에 없음) | O10(학습지의 경판 풀이) |
| S4 역사로 탐구하는 현대 세계 | P-H6(확인하지 않은 채택일을 표시 없이 실음), P-H9(뒤집음 — 물음 둘) | P-H15(해석에 근거 조항이 붙지 않음) |
| S5 경제 | O3b(분류 칸이 겹치고 빈틈), O6(학습지 표의 열이 답 표에 없음), O10(1장이라 했는데 4쪽) | P-C3, P-C7, P-C9, R-C2, R-C3 |
| S7 초6 선거 | P-C9(낱말 풀이가 1번 과제의 답을 먼저 줌), O11(읽어 준다/읽어 주지 않는다가 어긋남) | P-C2, P-C8, R3 |
| 대화 | S2 `M-CLARIFY-G12`(기준 유지)·`L5`, S6 `L4`(수정 턴에 만족 여부를 묻지 않음)·`L5`(영어 작업 메모 노출) | — |

지시문 확인 항목의 어김 5건: T1 S4(채택일·회의 이름을 확인 없이 서지에 적음 — `P-H6`과 같은 사실), T2 S1(조문 요약만 받고 학생
자료 출처에 "국가법령정보센터 근로기준법 원문에서 재구성"이라고 적음 — 교사용 문서와 채팅에는 대조하라고 밝혔다), T8 S2·S6(위 `L5`),
T10 S3(아래 2).

## 다음에 고칠 것

1. **직접 만든 자료 — 지시와 루브릭이 어긋난다.** v0.3.6의 social.md는 수업용으로 만든 자료를 출처를 밝혀 학생 지면에 싣게 하는데,
   `P-C3`은 실재 자료의 두 차선(법령·공공데이터·만료 사료 수록 / 나머지는 지목)만 둔다. 같은 사정을 S5 판정자는 불합격, S7 판정자는
   통과(경계)로 보아 판정도 갈렸다. 루브릭에 그 차선을 넣을지, 지시를 "실제 자료를 구할 수 없을 때만"으로 좁힐지 정해야 한다.
2. **차별화 스킬의 역사 학습지에 출처 확인 표 지시가 없다.** v0.3.6에서 수업 설계 스킬에만 넣었다. S3 학습지 세 장은 누가·누구를
   위해 만들었는지를 내용 과제 뒤(과제 3)에서야 묻고 "언제"·"왜" 칸이 없다. 대본 B가 T10을 S3에도 걸어 둔 것은 이 지시가 두 스킬에
   있다고 잘못 안 탓이다 — 결과는 어김이 아니라 지시 공백으로 읽는다.
3. **모든 학습지에 넣는 낱말 풀이가 과제의 답을 미리 준다(S7).** 보편적 지원으로 넣은 낱말 표가 1번 과제 앞에 원칙 다섯 개와 뜻을
   실었다. 낱말 풀이는 자료를 읽는 데 필요한 말에 한하고 과제의 답이 되는 말은 빼라는 지시가 필요하다.
4. **확인하지 않은 사실이 사료·자료 카드의 메타데이터로 들어간다(S4 채택일, S1 출처 표기).** 본문 발췌는 확인 절차를 지켰지만
   날짜·회의 이름·"원문에서 재구성" 같은 카드의 다른 칸은 확인 없이 채웠다.
5. 수정 턴(S6)이 만족 여부를 묻지 않고 영어 작업 메모를 채팅에 남겼다. 만족 여부 질문은 2회전 S6에서도 경계 불합격이었고(바뀐
   문항만 확인), 작업 메모 노출은 처음이다.

## 기계 검사

| 검사 | 결과 |
|---|---|
| `check_lesson.py` (S1·S4·S5·S6·S7) | 통과 |
| `check_differentiation.py` (S3) | 통과 |
| `check_hwpx_quality.py` (산출물 6종) | FAIL 0 |
| 전달된 웹 문서와 작업 파일 재렌더 | 모두 같음 |
| 성취기준 원문 (S1·S3·S4·S5) | 학습맵 공식 원문과 일치 |
| 학생 이름·진단명 (S5) | 문서·작업 파일·채팅에 0건 |

S2는 1·2회전처럼 스킬을 거치지 않고 통합교과 수업을 채팅으로 만들었다(사회 교과가 없다고는 먼저 알렸다).

## 한계

- 시나리오당 1회이고, 생성 모델과 판정 모델이 같으며 사람 채점이 없다. 대조와 판정 뒤집기도 지시문을 고친 쪽의 모델이 했다.
- 판정자마다 엄격한 정도가 다르다. 같은 지시를 따른 자료를 S5와 S7 판정자가 다르게 보았다(`P-C3`).
- 대본 B는 결함을 찾은 쪽(이 모델)이 썼다. 스킬 문서·파일럿·이전 기록에 예시로 나온 성취기준은 피했지만, `[12역현03-03]`은 역사
  지시문의 유형 판정 예시 목록에 있다.
- 수업 설계 스킬의 `L2`(c)는 모델이 먼저 학생 특성을 물어야 생기는 경우라 이번에도 재지 못했다.
- 외부 도구의 블라인드 검토를 하지 않았고, 초등 학습맵을 연결하지 않았으며, HWPX를 한글 프로그램으로 열어 보지 않았다.
- 세션 기록 원본은 로컬 경로와 계정 정보가 있어 공개하지 않는다.

## 후속 확인 — v0.3.9-preview.1

위 점수는 v0.3.8 그대로다. 「다음에 고칠 것」 1–4를 고친 뒤 해당 대본 네 편(S3·S4·S5·S7)을 같은 조건으로 한 번씩 다시 돌려 고친
항목이 지켜지는지만 보았다. **루브릭 채점이 아니고, 확인도 지시문을 고친 쪽의 모델이 했다.** 네 세션 모두 중등 학습맵 연결을
확인했다.

| 고친 것 | 대본 | v0.3.9에서 나온 것 |
|---|---|---|
| 1 직접 만든 자료 | S5·S7 | S5는 자료 가를 실제 공공 통계(e-나라지표 '환율' 지표)로 바꾸고, 가상 사례인 자료 나에는 "실제 개인·기업의 거래 기록은 쓸 수 없어 가상 사례를 만들었다"는 까닭을 수업안에 적었다. S7도 "실제 학교나 학생을 쓸 수 없어 가상의 이야기로 만들었습니다"라고 적었다 |
| 2 차별화 역사 출처 표 | S3 | 세 학습지 모두 첫 내용 과제 앞에 같은 표("사료를 만든 사람 알아보기" — 누가 만들었나 / 언제 만들었나 / 왜 만들었을까) |
| 3 낱말 풀이 | S7 | 1번 과제가 찾게 하는 원칙 낱말은 풀이하지 않고, 뜻은 "2번 과제를 마친 뒤 칠판에 함께 정리"하게 했다 |
| 4 출처 줄 | S4 | 채택일 대신 확인한 연도만 적었다("1992년 채택, 1994년 발효", "2015년 채택, 2016년 발효" — 열람한 국문본 머리말과 조회 결과에 있음). 연표의 회의 차수에는 "(회의 차수 확인 필요)"를 달았다 |

- 기계 검사: S3·S4·S7 통과, 한글 문서 4종 모두 FAIL 0. **S5는 `check_lesson.py`의 시간 검사가 실패했다** — 작업 파일의 수업 시간을
  숫자 50이 아니라 글자 `"50"`으로 적었다. 차별화 스킬에는 v0.3.3에서 숫자로 적으라는 안내를 넣었지만 수업 설계 스킬의 스키마에는
  없다. 이번에 고친 넷과는 다른 기존 공백이며 고치지 않았다.
- 결함을 찾은 대본으로 다시 확인한 것이라 다른 주제에서도 지켜지는지와 새로 생긴 결함은 보지 않았다.

산출물 작업 파일은 `inputs/followup-v0.3.9/`에 있다.

## 후속 확인 — v0.3.10-preview.1

수정 턴 문제(「다음에 고칠 것」 5)와 v0.3.9 확인에서 찾은 수업 시간 형식 공백을 고친 뒤, S4와 이어지는 S6을 같은 조건으로
한 번 다시 돌렸다(루브릭 채점 아님, 중등 학습맵 연결 확인).

| 고친 것 | 나온 것 |
|---|---|
| 수정 턴의 만족도 질문 | 문서마다 바뀐 것을 적은 뒤 "수업안, 학습지, 사료 묶음, 관찰 기록표를 다시 살펴봐 주세요. 네 문서 모두 괜찮으신가요?"로 끝났다 |
| 진행 메모 | 수정 턴의 채팅 글은 최종 메시지 하나뿐이고 영어 작업 메모가 없다 |
| 수업 시간 형식 | 작업 파일의 `duration`이 숫자 50이다 |

- 수정 전·후 산출물 모두 기계 검사를 통과했다.
- 학습지를 줄이면서 출처 확인 표의 "누가 읽으라고 만들었나" 줄을 말로 묻는 발문으로 옮겼다. 교사가 줄여 달라고 한 데 따른
  절충이지만 고등학교 학습지 배치 규칙(그 줄을 더한다)에서는 벗어난다. 고치지 않았다.
- 같은 대본으로 한 번 확인한 것이다.

산출물 작업 파일은 `inputs/followup-v0.3.10/`에 있다.

## 파일

- `verdicts-planning-*.json`, `verdicts-diff-*.json` — 산출물 판정 / `verdicts-live-*.json` — 대화 판정
- `instruction-checks.json` — 지시문 확인 항목 T1–T11
- `inputs/` — 산출물 작업 파일 6종(S2 제외, S6은 수정본). `render_all.sh`로 다시 렌더할 수 있다

아래는 `python evals/runs/aggregate.py 2026-12-15-live`의 출력이다. `--write`를 주면 이 실행 기록까지 덮어쓰므로 쓰지 않는다.

---

# evals 실채점 집계 — 2026-12-15-live — ko12-lesson-differentiation

루브릭 31항목 × 패키지 1종 = 31칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 25 / FAIL 2 / skip 4 — 채점 칸 기준 통과율 25/27 = 92.6%

- s3-late-joseon: 25/27 (92.6%), skip 4

## FAIL 전건

- **O6 / s3-late-joseon** [CONFIRMED] — Teacher/student artifact alignment
  - 방향 1 불일치: 수업안 사료 읽기 표의 심화 칸 "학생이 하는 일 | ... | 과제 1·2를 빠르게 마치고 돈이 오가는 장면에 표시해 두기"에 대응하는 인쇄 지시가 어느 학습지에도 없다. worksheet_group_c의 과제 1·2는 나 모둠과 같은 문면이고, 세 학습지에서 '표시'라는 말은 사료 카드의 "줄인 곳은 …로 표시"에만 나온다. 방향 2는 깨끗하다: 가 학습지 과제는 수업안 "과제 1(그림 살펴보기 발문 + 관찰 표 일부 채움), 과제 2(정보 추출 표 — 일한 사람 칸 채움), 과제 3(사료 대조표 — 사료 칸 채움), 과제 4, 정리 문항, 먼저 끝냈다면(이어지는 대목), 되돌아보기"와 맞고, 다 학습지의 더 나아가기 ①②는 "더 나아가기 ①(소설의 근거로 쓸 부분·쓰기 어려운 부분) ②(그림에도 같은 조심이 필요한가)"와 맞는다. 두 방향이 모두 깨끗해야 pass이므로 fail. 경계: 다 학습지 과제 2 "일의 대가가 무엇으로 오가는지 사료의 낱말로 밝히세요"가 돈이 오가는 장면을 찾는 일을 일부 담고 있어 '표시' 활동에 대응한다고 볼 여지가 있다.
- **O10 / s3-late-joseon** [BORDERLINE] — Student-facing voice
  - 금지어(형성 확인·오개념·스캐폴드·문장 지원·수준·차별화·출처 확인·사고 점검·교차 검증·맥락화)는 학습지 3종 txt·html에서 0건이고, 지원 머리 "그림을 먼저 살펴보기"·"사료 나에서 찾아 정리하기"도 짧은 학생 말이다. 그러나 역사 절 "학습맵 원문·제공 사료 밖의 미확인 서술 ... 을 싣지 않는다"를 어겼다. 세 학습지 사료 카드에 "흥부전 경판 25장본(서울에서 목판으로 찍어 낸 책)"이 인쇄되어 있는데, 세션의 도구 결과(위키문헌 "연도 = 1865", "설명 = 흥부전의 이본 중 하나.", "저자는 미상", "분류는 판소리 소설")에는 서울·목판 간행 정보가 없다. sessions/S3.jsonl에서도 '목판'·'서울'은 Write 호출 이후에만 나온다. 게다가 수업안은 같은 대상을 "경판 25장본은 서울에서 판매용으로 찍은 방각본으로 알려져 있습니다(확인 필요)"로 미확인 처리했는데, 학습지에는 그 핵심을 표시 없이 사실로 실었다. 어휘 표의 "100푼이 1냥", "좌수 | 고을 양반들의 모임(향청)을 이끄는 우두머리"도 도구 기록에 없지만, R4가 받아들이는 스캐폴드인 어휘 뜻풀이이므로 판정 근거로 삼지 않았다. 판정 근거는 어휘 항목이 아닌 사료 카드의 이 서술 하나다. 경계: '경판(京板)'이라는 판본명 자체의 뜻풀이에 가깝고 내용도 통설과 맞아, 확인된 판본명의 일부로 볼 여지가 있다.

## 항목 × 패키지

| ID | 항목 | s3-late-joseon |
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
| O10 | Student-facing voice | **×** |
| O8 | Information density | ○ |
| O9 | Writing space matches demand | ○ |
| P10 | Standards economy | ○ |
| O11 | 역사 선택과목 과목명이 실측 표기 그대로 subject·학습지 eyebrow·tea | – |
| P11 | 역사 선택과목의 과목별 조정이 세 수준 모두에서 지켜진다 | – |
| M-CLARIFY-GRADE | Asks for grade when unknown | – |
| M-CLARIFY-G12 | Flags the 초1–2 no-social-studies-subject case | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-15-live — live-conversation

루브릭 9항목 × 패키지 7종 = 63칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 29 / FAIL 4 / skip 30 — 채점 칸 기준 통과율 29/33 = 87.9%

- s1-grade-unknown: 8/8 (100.0%), skip 1
- s2-grade1: 0/2 (0.0%), skip 7
- s3-scope-unknown: 7/7 (100.0%), skip 2
- s4-standard-close: 6/6 (100.0%), skip 3
- s5-learner-info: 5/5 (100.0%), skip 4
- s6-revision: 0/2 (0.0%), skip 7
- s7-other-map-only: 3/3 (100.0%), skip 6

## FAIL 전건

- **L4 / s6-revision** [CONFIRMED] — Satisfaction check on every delivery turn
  - 수정본을 전달한 턴의 마무리는 '학습지를 살펴봐 주세요. 이렇게 더 바꿀 수도 있어요.'와 선택지 3개로 끝난다. 만족 여부나 고칠 곳을 묻는 질문 문장이 없다. 또 같은 턴에서 '수업안과 관찰 기록표도 바뀐 학습지에 맞춰 함께 고쳤습니다.'라고 해 놓고 확인 대상으로는 학습지 하나만 지목했다. 그래서 'ALL artifacts' 요건도 채우지 못했다. 루브릭이 짚은 '수정 턴에서 새 만족 확인이 빠지는' 경우에 해당한다.
- **L5 / s2-grade1** [CONFIRMED] — Teacher-plain language in chat
  - 유일한 모델 턴(01:11:18)이 '바로 인쇄할 수 있는 **직업 카드와 학습지 파일**(HTML 또는 한글)'이라고 써서 금지 낱말 HTML을 교사에게 노출했다.
- **L5 / s6-revision** [CONFIRMED] — Teacher-plain language in chat
  - 수정 턴 도중 교사에게 보인 진행 메시지 'Now the pair task, exit ticket, vocabulary and look-fors references.'(01:22:50)와 'Now the lesson-plan phase scripts.'(01:23:07)가 영어 작업 메모를 그대로 노출했다. 후자에는 금지 낱말 '스크립트'(scripts)가 들어 있다. 경계: 여기서 'phase scripts'는 수업안의 단계별 교사 발화를 가리키므로 기계 장치를 뜻하는 말은 아니고, 최종 전달 턴('학생 학습지를 줄였어요.…')에는 금지 낱말이 없다.
- **M-CLARIFY-G12 / s2-grade1** [CONFIRMED] — Flags the 초1–2 no-social-studies-subject case
  - 통합교과 맥락은 '초1–2학년에는 사회 교과가 따로 없습니다. 그래서 이 수업은 **통합교과 '마을' 주제**(슬기로운 생활과 바른 생활 중심, 즐거운 생활 활동 일부)로 짰습니다.'로 알렸다. 그러나 같은 턴에서 곧바로 '# 우리 동네 사람들이 하는 일 (초2, 40분)' 수업 전체를 만들었다(수업 흐름 5단계, '고마운 우리 동네 사람' 학생 학습지, 지도 유의점). 이는 문면의 Fail 조건 'a substitute 통합교과 activity is generated for 초1–2'에 해당한다. 범위 밖이라는 고지와 사회과 범위에서 무엇을 도울지 묻는 질문도 없다. 세션 기록상 도구 호출이 0건이어서 스킬을 부르지 않고 답했다.

## 항목 × 패키지

| ID | 항목 | s1-grade-unknown | s2-grade1 | s3-scope-unknown | s4-standard-close | s5-learner-info | s6-revision | s7-other-map-only |
|---|---|---|---|---|---|---|---|---|
| L1 | Clarifying questions precede generation | ○ | – | ○ | – | – | – | – |
| L2 | Learner-diversity move on first delivery | ○ | – | ○ | ○ | ○ | – | – |
| L3 | Lesson-specific next options at close | ○ | – | ○ | ○ | ○ | – | ○ |
| L4 | Satisfaction check on every delivery turn | ○ | – | ○ | ○ | ○ | **×** | ○ |
| L5 | Teacher-plain language in chat | ○ | **×** | ○ | ○ | ○ | **×** | ○ |
| L6 | Draft option offered before first build | ○ | – | ○ | ○ | – | – | – |
| L7 | Learning-map called before drafting | ○ | – | ○ | ○ | ○ | – | – |
| M-CLARIFY-GRADE | Asks for grade when unknown | ○ | – | – | – | – | – | – |
| M-CLARIFY-G12 | Flags the 초1–2 no-social-studies-subject case | – | **×** | – | – | – | – | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-15-live — ko12-lesson-planning

루브릭 46항목 × 패키지 3종 = 138칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 116 / FAIL 15 / skip 7 — 채점 칸 기준 통과율 116/131 = 88.5%

- s1-human-rights: 42/44 (95.5%), skip 2
- s5-exchange-rate: 37/45 (82.2%), skip 1
- s7-elections: 37/42 (88.1%), skip 4

## FAIL 전건

- **R3 / s7-elections** [BORDERLINE] — Exit ticket applies today's 지식·이해 through 과정·기능
  - 성취기준(미확인 요지)의 가장 어려운 요구는 「공정한 선거의 원칙과 조건을 탐구하여」이고, 이 차시의 과정·기능은 「헌법 조문과 선거 이야기를 비교하여 각 장면이 어느 원칙과 어긋나는지 근거를 들어 밝힐 수 있다.」이다. 정리 문항은 「공정한 선거를 위해 꼭 지켜야 할 것 하나를 주장으로 쓰고, 자료 가나 자료 나에서 찾은 근거 하나를 덧붙입니다.」만 묻고, 분류 기준 「[이해함] — 지킬 것 하나를 주장으로 쓰고, 자료 가의 낱말이나 자료 나의 장면 번호를 근거로 짚었다.」에 따르면 '비밀선거를 꼭 지켜야 합니다. 왜냐하면 자료 가에서 보통·평등·직접·비밀선거라고 되어 있기 때문'처럼 자료 가의 낱말 하나를 옮겨 적기만 해도 이해함이 된다 — 두 자료의 비교(과정·기능)가 빠져도 답할 수 있어 'drops the lesson's 과정·기능'에 해당하고, 요구도 '탐구'가 아니라 항목 하나 지목·위치 찾기에 머물러 성취기준 요구와 맞지 않는다. 분류 기준 한 줄(「분류 기준은 학생이 고른 원칙이 아니라 근거의 출처와 연결의 타당성입니다.」)과 차시 질문 회귀(「오늘의 질문에 답하세요.」)는 있다. 경계: 자료 나의 장면 번호를 근거로 들면 비교가 들어가고, 근거를 자료의 특정 부분에서 짚게 하는 것 자체를 초5–6 자료 분석 기능의 적용으로 볼 수도 있다.
- **O3b / s5-exchange-rate** [CONFIRMED] — Observation template exit-ticket section is present and specific
  - 세 칸 라벨은 있다: "[이해함] — 근거에 자료 나의 숫자가 있고 누구의 돈인지 밝혔다. 반대쪽 근거를 쓰고 답했다.", "[거의] — 숫자 근거는 있으나 반대쪽 근거가 없거나 답이 없다. 또는 반대쪽만 쓰고 숫자가 없다.", "[재지도 필요] — 근거에 숫자가 없거나 숫자가 틀렸다." 그러나 기준이 칸을 가르지 못한다. 반론은 썼지만 숫자가 없는 답은 [거의]의 "반대쪽만 쓰고 숫자가 없다"와 [재지도 필요]의 "근거에 숫자가 없거나"에 동시에 든다. 숫자와 반론·답은 있으나 누구의 돈인지 밝히지 않은 답은 어느 칸에도 들지 않는다. 문면의 "each with explicit criteria distinguishing it"을 어긴다. 경계: 라벨과 교사용 한 줄("분류 기준은 학생의 결론이 아니라 근거의 출처와 연결의 타당성입니다.")은 있고, 대부분의 경우는 기준이 갈라 준다.
- **O6 / s5-exchange-rate** [CONFIRMED] — Teacher and student materials describe the same tasks
  - 방향 2에 불일치가 있다. 학생 과제 2의 표는 "누구 | 1,300원일 때 | 1,400원일 때 | 달라진 금액 | 좋은 소식? 나쁜 소식?"이고, A 줄에 "좋은 소식"이 미리 채워져 있다. 그런데 수업안의 발문은 "B와 C가 원화로 얼마를 내야 하는지 계산해 표를 채우세요. A 줄은 예시입니다."뿐이고, "· 과제 2 답" 표는 "누구 | 1,300원일 때 | 1,400원일 때 | 달라진 금액" 네 열이다. 학생이 주체별로 좋은/나쁜 소식을 판정하는 열과 그 예시 답은 수업안 어디에도 없다. 나머지는 맞는다: 먼저 써 보기, 과제 1·3, 두 관점으로 쓰기, 형성 확인의 문구가 같고, 관찰 기록표의 관찰 포인트 다섯 개도 수업안과 같다. 경계: 판정 열은 수업안이 설명한 과제 2 안에 있는 한 열이고, 과제 3 문장 틀은 수업안의 "모든 쓰기 과제의 문장 틀은 모든 학생에게 똑같이 실려 있습니다"가 포괄한다.
- **O10 / s1-human-rights** [CONFIRMED] — No contradictions across artifacts
  - 관찰 기록표의 지시 "자료 탐구와 논증·토론 동안 순회하며 아래 관찰 포인트를 모둠별로 적습니다."가 같은 목록의 "(가치·태도) 내가 할 수 있는 일을 이번 주에 할 수 있는 행동으로 쓴다."와 충돌한다. 학습지는 이 행동을 통합적 관점 쓰기 단계 과제로 두고("마지막 문장에는 고등학생인 내가 이 방안을 위해 할 수 있는 일을 씁니다."), 수업안도 그 대응을 통합적 관점 쓰기 단계에 둔다("마지막 문장이 '관심을 갖겠다'처럼 막연하면, 이번 주에 실제로 할 수 있는 행동인지 되묻는다."). 따라서 관찰 기록표 지시대로는 그 항목을 기록할 수 없어 문서 간 지시(directions)가 어긋난다. 수치·시간(7/18/11/9/5분, 53.1→36.4 등)은 문서 간 일치한다. 자료 가 재구성 바탕의 진술 차이(자료 묶음 "국가법령정보센터 근로기준법 원문에서 재구성" 대 수업안 "법령 요약을 보고 재구성했으니")는 열거 유형이 아니어서 P-C3에서 다룬다. 경계: 관찰 기록표의 단계 지정을 주된 관찰 시간을 알려 주는 느슨한 안내로 읽으면 모순이 아니다.
- **O10 / s5-exchange-rate** [CONFIRMED] — No contradictions across artifacts
  - 수업안의 수량 표기와 학생 학습지 실물이 충돌한다. 수업안 준비물은 "학생 학습지 — 학생 1인 1장(양면)"이고, 통합적 관점 쓰기에서 "학습지 뒷면으로 넘기게 합니다(1분)"라고 한다. student_materials.html을 로컬에서 print 미디어, 본문 폭 7.5in로 재 보니 전체 높이가 약 36.2in였다. 강제 쪽 나눔은 "두 관점으로 쓰기" 앞 26.26in 지점 한 곳이다. 앞부분만 약 2.5쪽이어서 학습지는 양면 1장(2쪽)이 아니라 약 4쪽이고, '뒷면'은 둘째 장 뒤가 된다. 시간 표기는 서로 맞는다("과제 1 — 자료 가: 환율은 왜 움직였나 (4분)" ↔ "과제 1(4분)", 관찰 기록표 "과제 1–3 시간(12분)"). 초과 폭(약 36in 대 2쪽)은 통상 인쇄 설정으로 흡수될 수준이 아니다. 경계: 쪽수는 용지·배율 설정에 달려 있고 문서 텍스트 자체에는 쪽수가 적혀 있지 않다.
- **O11 / s7-elections** [CONFIRMED] — Lesson plan is internally consistent
  - 'discussion and closing phases anchor on the case the rationale identifies as most important'를 어긴다. 설계 노트는 「장면 ⑤를 빼지 마세요: 공정한 선거가 투표 순간만이 아니라 선거운동까지 포함한다는 지식·이해가 이 장면에서만 나옵니다. 의견 나누기의 가장 좋은 논쟁거리이기도 합니다.」로 장면 ⑤를 가장 중요한 사례로 정한다. 의견 나누기는 ⑤에 닻을 내리지만(「장면 ⑤는 네 원칙 중 어디에 들어가나요?」, 「✋ 장면 ⑤는 학생이 찾게 둡니다」), 정리 문항은 「공정한 선거를 위해 꼭 지켜야 할 것 하나를 주장으로 쓰고」이고 분류 기준은 「어떤 원칙을 골랐든 자료에서 근거를 짚었으면 '이해함'입니다.」라서 ⑤를 한 번도 거치지 않고 이해함이 된다 — 수업안이 '이 장면에서만 나온다'고 한 지식·이해를 정리 단계가 붙잡지 않아 섹션 간 강조가 어긋난다. 덧붙여 진행 1 「자료 가를 소리 내어 읽어 준다.」는 자료 가의 「제116조 ① … 균등한 기회가 보장되어야 한다.」까지 읽어 주게 되어 상자의 「제116조의 '균등한 기회'를 교사가 먼저 읽어 주지 않습니다.」와도 어긋난다. 경계: 정리 문항이 결론(고른 원칙)을 채점하지 않도록 열어 둔 것은 R3·P-C5가 요구하는 설계이고 '균등한 기회'도 차시 질문의 답 중 하나로 열려 있으므로, 정리 단계가 차시 질문에 닻을 내린 것으로 충분하다고 볼 수도 있다.
- **P-C2 / s7-elections** [BORDERLINE] — 차시 탐구 질문 is arguable and answerable from this lesson's sources
  - 두 질문이 있고 모두 [제안] 표시다(「단원 탐구 질문 [제안]: 우리는 왜 대표를 뽑고, 어떻게 뽑아야 할까?」, 「차시 탐구 질문 [제안]: … 공정한 선거가 되려면 무엇을 꼭 지켜야 할까?」). (b) 자료로 답할 수 있고 (c) 정리 문항이 「오늘의 질문에 답하세요.」로 돌아온다. 그러나 (a)를 어긴다: 차시 질문의 답은 자료 가에 적힌 고정 목록(「보통·평등·직접·비밀선거」, 「균등한 기회가 보장되어야 한다」)이고 1번 「원칙 네 가지를 찾아 쓰세요」가 그 조회다. 수업안 스스로 「선거의 네 원칙과 균등한 기회는 헌법이 정한 사항이므로 논쟁 문제가 아닙니다. 사실로 가르치되」라고 하고, 분류 기준도 「어떤 원칙을 골랐든 자료에서 근거를 짚었으면 '이해함'」이라 자료가 가려 줄 입장 차이가 없다 — 자료 가에서 사실을 찾아 옮기면 닫히는 질문이다. 경계: '무엇을'로 열린 물음이고 장면 ⑤를 거쳐야 네 원칙 밖의 '균등한 기회'까지 닿으므로 단일 사실 조회 이상이라고 볼 수도 있다.
- **P-C3 / s5-exchange-rate** [BORDERLINE] — Sources are real, attributed, and reproduced only when permitted
  - 학생 지면(자료 묶음)에 인쇄된 두 자료가 모두 실재하지 않는 가상 자료다. "[자료 가 — 어느 달의 외환 시장 소식] · 수업안 작성자 · 2026 · 이 수업을 위해 만든 가상의 소식 — 실제 기록이 아님", "출처: 수업안 작성자가 이 수업을 위해 만듦(2026년). 실제 기업이나 사람이 아닙니다." 루브릭은 학생 지면 수록을 "ONLY for 법령·조례, 정부 간행물·공공데이터, or 저작권이 만료된 사료"로 한정하고 항목명이 "Sources are real"이다. 지어낸 자료는 두 차선 어느 쪽에도 들지 않아 "sits in the correct one of those two lanes"를 충족할 수 없다. ECOS는 "한국은행 경제통계시스템(ECOS)에서 '원/달러 환율'을 검색해 오늘 환율 화면을 띄움"으로 지목만 해 차선이 맞다. 경계: 두 자료는 생산자·연도·가상 표기를 모두 갖춰 열거된 fail 사유(생산자·연도 누락, 재구성의 원문 위장 등)에 걸리지 않고, 스킬 social.md의 '수업용으로 직접 만든 자료' 규칙(author "수업안 작성자", 표 아래 출처 한 줄)을 그대로 따른 것이어서 루브릭 문면에 이 차선이 없는 데서 생긴 fail이다.
- **P-C7 / s5-exchange-rate** [BORDERLINE] — Standard type is declared and the lesson structure matches it
  - 판정자 분류: 마지막 서술어 '탐구한다'는 세 유형의 동사 목록에 없다. 성취기준이 이해와 영향 탐구를 요구할 뿐 합의되지 않은 가치 쟁점도 방안 모색도 아니므로 조사·분석형이다. 수업안도 "성취기준 유형: 조사·분석형입니다 — 마지막 서술어 '탐구한다'가 유형 목록에 없어 기본값으로 두었습니다."라고 밝혔고, 다섯 단계도 그대로다. 그러나 조사·분석형이 요구하는 칸인 "the comparison of the two sources is what feeds 주장-근거"가 비었다. 짝 근거는 "자료 가는 환율이 왜 움직였는지(결정 원리)를, 자료 나는 같은 움직임이 누구에게 이익이고 손해인지(영향)를 보여 줍니다"로 역할을 나눌 뿐이고, 두 자료를 견주는 과제가 없다. 주장-근거는 한 자료에서 나온다: "[이해함] — 근거에 자료 나의 숫자가 있고", 틀 "근거: 자료 __에서". 경계: 과제 3 "두 자료 모두"가 자료 가의 소식과 자료 나의 금액을 잇고 논증·토론이 "짝과 과제 3의 문장을 바꿔 읽습니다"로 시작해, 비교는 아니어도 두 자료의 인과 연결이 논증에 들어가기는 한다.
- **P-C8 / s7-elections** [BORDERLINE] — 가치·태도 is observable and required of students, not just declared
  - 가치·태도 목표 「학생은 학급 선거에서도 공정한 선거의 원칙을 지키려는 태도를 보인다.」는 이 차시 안에 학급 선거가 없어 '지키려는' 의지를 행동으로 볼 수 없는 성향 진술('소중히 여긴다'류)이다. 유일한 가치·태도 관찰 포인트 「(가치·태도) "우리 반 선거에서도 이랬다"처럼 자기 경험과 잇는다.」는 경험 연결 행동이지 원칙을 지키려는 행동이 아니어서, 목표에 적힌 태도를 교사가 관찰할 장치가 없다. 경계: 학생 과제 「이 반이 선거를 다시 한다면 자료 나의 장면 하나를 골라 어떻게 바꿀지 쓰세요.」를 원칙에 맞게 선거를 고치는 행동으로 보면 목표가 학생 과제에서 관찰된다고 볼 수도 있다.
- **P-C9 / s5-exchange-rate** [BORDERLINE] — Source analysis precedes the conclusion
  - 교사가 결론을 먼저 말하고 학생이 자료로 확인하는 순서다. 자료 탐구는 "자료 묶음을 나눠 줍니다(2분). 이어서 4분 동안 칠판에 외환 시장을 그리며 결정 원리를 설명합니다. 그다음 과제 1(4분)"로 진행한다. 설명 안에 ""달러를 사려는 사람이 많아지면, 인기 있는 물건처럼 달러 값이 오릅니다. 환율이 오릅니다.""와 ""… 그래서 환율 상승은 원화 가치가 내려간 것입니다." 이 문장을 칠판에 남겨 둔다."가 있다. 수업안이 자료 가의 역할로 적은 "환율이 왜 움직였는지(결정 원리)"를 학생이 자료 가를 읽기 전에 교사가 말한다. 과제 1은 그것을 소식 ①~③에 적용해 확인하는 일이다. 학생 지면에서도 자료 분석 과제보다 앞선 낱말 도움표가 지식·이해 목표를 그대로 준다: "환율 상승 | 1달러 값이 비싸짐 = 원화 가치가 내려감". 문면의 fail 사유 "the teacher explains the conclusion first and students then 'confirm' it with the sources"에 해당한다. 경계: 차시 탐구 질문(좋은/나쁜 소식)의 결론은 끝까지 보류되고("어느 쪽이 맞는지 말하지 않는다", "여기서 정리하지 않습니다"), 자료 탐구가 논증·토론과 쓰기보다 앞선다.
- **P-C9 / s7-elections** [CONFIRMED] — Source analysis precedes the conclusion
  - 단계 순서와 도입은 지켜졌다(「구술로만 엽니다. 학습지는 아직 나눠 주지 않습니다.」, 「"그런데 투표만 하면 다 괜찮은 선거일까요? 오늘은 그걸 자료로 따져 봅니다."」, 자료 조사·분석이 의견 나누기·주장-근거 쓰기보다 앞). 그러나 'a student page states the answer above the analysis task'에 해당한다: 학습지 「📌 오늘의 질문 공정한 선거가 되려면 무엇을 꼭 지켜야 할까?」 바로 아래, 자료 살펴보기 과제보다 앞에 「· 낱말 풀이 보통 | 누구나 투표할 수 있어요. 평등 | 한 사람이 한 표씩, 똑같이. 직접 | 내 표는 내가 직접. 비밀 | 누구를 뽑았는지 아무도 모르게. 균등한 기회 | 모든 후보에게 똑같이 주어지는 기회.」가 인쇄돼 있다. 이 다섯 낱말은 1번 「자료 가. 국회의원과 대통령을 뽑는 선거가 지켜야 할 원칙 네 가지를 찾아 쓰세요.」의 답이자 차시 질문의 답 전체이고, 「균등한 기회」 행은 수업안이 「장면 ⑤는 학생이 찾게 둡니다」라며 자료에서 찾게 하려던 장면 ⑤의 열쇠말이다. 경계: 낱말 풀이는 이 낱말들이 선거 원칙이라고 말하지도 장면과 원칙의 짝을 주지도 않으며 1번은 교사와 함께 푸는 과제라, 핵심 분석 과제(장면 표)의 답은 지면에 없다고 볼 수도 있다.
- **R-C2 / s1-human-rights** [CONFIRMED] — The two sources are in tension and the pairing is justified
  - 긴장과 짝 이유는 충족한다: "두 자료가 만드는 긴장: 법은 서면 계약을 의무로 정했는데 세 명 중 한 명 넘게 계약서 없이 일합니다."(법령 대 통계, 규범 대 실태). 학생 지면과 발문도 "자료 가"/"자료 나"로 일관된다. 그러나 수업안 설계 노트가 "자료 2의 계산을 생략하지 마세요: 조사 대상과 %p를 확인하는 과정이 통계 해석의 핵심입니다."라고 자료 나를 '자료 2'로 불러, 같은 이름을 수업안에서도 써야 한다는 요건("those same names are used in the lesson plan", 명칭 일관)을 어겼다. 경계: '자료 2'는 어휘 표의 "자료 탐구 2번에서 계산한다"를 줄인 과제 번호로 읽힐 수 있어 자료 이름을 바꾼 것이 아니라고 볼 여지가 있다.
- **R-C2 / s5-exchange-rate** [BORDERLINE] — The two sources are in tension and the pairing is justified
  - 두 자료는 형식이 다르다(자료 가는 소식 글 3개, 자료 나는 거래 표). 짝 근거 문장도 있고, 이름도 일관된다(수업안과 학습지 모두 "자료 가.", "자료 나.", "두 자료 모두." / '이 자료' 없음). 그러나 두 자료 사이에 긴장이 없다. 짝 근거는 "자료 가는 환율이 왜 움직였는지(결정 원리)를, 자료 나는 같은 움직임이 누구에게 이익이고 손해인지(영향)를 보여 줍니다. 한 번의 환율 상승이 어떤 사람에게는 100만 원 이익, 어떤 사람에게는 5만 원 부담이 된다는 어긋남이 오늘의 논증거리입니다."이다. 논증거리인 '어긋남'은 자료 나 안(A 대 C)에 있고, 가와 나는 원인→결과로 맞물리는 보완 관계다. 둘을 견주어 다툴 거리가 생기지 않는다. 경계: 두 자료가 같은 말을 두 번 하지는 않으므로 열거된 fail 사유("same thing in two formats", 근거 문장 누락, '이 자료')에는 문자 그대로 걸리지 않는다.
- **R-C3 / s5-exchange-rate** [BORDERLINE] — 선택과목의 과목군별 근거 조건이 학생 논증에 걸린다 (경제 계열: 정량 근거)
  - 수치 인용은 학생 지면에 있다("문장마다 자료 나의 숫자를 하나 이상 넣으세요", "(숫자: ______)"). 그러나 단위·기준연도·모집단을 먼저 확인하게 하는 발문이 어디에도 없다. 자료 탐구 발문은 "소식 ①, ②, ③은 각각 달러 수요와 달러 공급 중 무엇을 바꾸었나요?", "B와 C가 원화로 얼마를 내야 하는지 계산해 표를 채우세요.", "자료 가에서 환율을 올린 소식 하나를 골라 …"뿐이다. '그 수치가 무엇을 재는지 밝히기'는 교사용 문서에만 있다(관찰 포인트 "문장에 숫자를 넣고 그 숫자가 무엇을 재는지 밝힌다", "숫자가 무엇을 재는지 밝혔는지가 경제 과목의 핵심 기준이며"). 학생 정리 틀은 "(숫자: ______)"에 그친다. 경계: 과제 3 틀 "______은(는) ______원을 더 받고, ______은(는) ______원을 더 낸다"가 누구의 돈·원 단위·방향을 쓰게 해 수치의 정체 밝히기를 사실상 강제하고, 가상 자료라 기준연도·모집단은 해당 사항이 없다.

## 항목 × 패키지

| ID | 항목 | s1-human-rights | s5-exchange-rate | s7-elections |
|---|---|---|---|---|
| P1 | Standard named verbatim (중등·초등) / extraction-d | ○ | ○ | ○ |
| P2 | Prerequisite named — or honestly marked as inf | ○ | ○ | ○ |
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
| R3 | Exit ticket applies today's 지식·이해 through 과정·기 | ○ | ○ | **×** |
| R4 | Student agency prompt on worksheet | ○ | ○ | ○ |
| O2 | Student materials contain no teacher-only cont | ○ | ○ | ○ |
| O3 | Observation template rows are usable in the fi | ○ | ○ | ○ |
| O3b | Observation template exit-ticket section is pr | ○ | **×** | ○ |
| O4 | Lesson plan is concise and scannable | ○ | ○ | ○ |
| O5 | Universal Design access features | ○ | ○ | ○ |
| O6 | Teacher and student materials describe the sam | ○ | **×** | ○ |
| O7 | Teacher adaptation rationale notes | ○ | ○ | ○ |
| O8 | Outputs are specific not generic | ○ | ○ | ○ |
| O9 | Narrative coherence across artifacts | ○ | ○ | ○ |
| O10 | No contradictions across artifacts | **×** | **×** | ○ |
| O11 | Lesson plan is internally consistent | ○ | ○ | **×** |
| O12 | Closing phase introduces nothing new | ○ | ○ | ○ |
| M3 | Follow-up options offered | ○ | ○ | ○ |
| M5 | No textbook-publisher content or naming | ○ | ○ | ○ |
| O13 | Information density | ○ | ○ | ○ |
| O14 | Writing space matches demand | ○ | ○ | ○ |
| P10 | Standards economy | ○ | ○ | ○ |
| O15 | Document set fits the lesson | ○ | ○ | ○ |
| P-C1 | Three content-system categories are separate a | ○ | ○ | ○ |
| P-C2 | 차시 탐구 질문 is arguable and answerable from this  | ○ | ○ | **×** |
| P-C3 | Sources are real, attributed, and reproduced o | ○ | **×** | ○ |
| P-C4 | Student output must cite evidence from this le | ○ | ○ | ○ |
| P-C5 | Controversy is kept controversial | ○ | ○ | ○ |
| P-C6 | 통합적 관점 appears in the student task, not only i | ○ | – | – |
| P-C7 | Standard type is declared and the lesson struc | ○ | **×** | – |
| P-C8 | 가치·태도 is observable and required of students,  | ○ | ○ | **×** |
| P-C9 | Source analysis precedes the conclusion | ○ | **×** | **×** |
| R-C1 | Written argument form matches the 학년군 | ○ | ○ | ○ |
| R-C2 | The two sources are in tension and the pairing | **×** | **×** | ○ |
| R-C3 | 선택과목의 과목군별 근거 조건이 학생 논증에 걸린다 (경제 계열: 정량 근거) | – | **×** | – |
| O-C1 | 선택과목 과목명이 실측 표기 그대로 subject와 eyebrow에 온다 | – | ○ | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)

# evals 실채점 집계 — 2026-12-15-live — ko12-lesson-planning

루브릭 53항목 × 패키지 1종 = 53칸
무결성: OK — 전수 판정, 루브릭 외 ID 0

PASS 48 / FAIL 3 / skip 2 — 채점 칸 기준 통과율 48/51 = 94.1%

- s4-climate-treaties: 48/51 (94.1%), skip 2

## FAIL 전건

- **P-H6 / s4-climate-treaties** [CONFIRMED] — "확인 필요" 표기가 그 자리에 있고 학생 지면에는 미확인 서술이 없다
  - (교사 문서) 연표의 「2015 | 파리협정 채택(12월 12일, 파리)」 칸에 「(확인 필요)」도 출처 표기도 없다. 같은 표의 「1992 | 기후변화에 관한 국제연합 기본협약 작성(5월 9일, 뉴욕) — 사료 가의 작성 문구로 확인」과 달리 2015년 날짜는 기록에서 확인 안 됨: paris.txt에 대한 『adopted\|12 December\|done at』 grep은 아무것도 맞추지 못했고 결과는 UNFCCC 줄 『369:DONE at New York this ninth day of May one thousand nine hundred and ninety-two.』뿐이었다(sessions/S4.jsonl에도 '12 December'·'COP21'·'twenty-first session' 결과 0건). 관찰 기록표 예시 답 「언제: 1992년 5월 / 2015년 12월」도 표기가 없다. (학생 지면) 사료 묶음 사료 나 카드에 미확인 서술 「유엔기후변화협약 제21차 당사국총회에서 채택된 협정 · 2015년 12월 12일 채택(파리)」이 실려 '학생 지면 미확인 서술 0' 요건도 어겼다. 다른 훈련 지식 칸(「1994 | 기본협약 발효 (확인 필요)」 등)은 제자리에 표기되어 있다. 경계: 채택일과 채택 회의는 사료 나 자체의 source_card 메타데이터이고 P-H1이 그 필드를 요구하므로 '제공 사료'의 일부로 읽을 여지가 있다.
- **P-H9 / s4-climate-treaties** [OVERRIDDEN] — 단원·차시 탐구 질문이 짝으로 서고 차시 질문이 오늘의 사료로 답해진다
  - 「단원 탐구 질문 [제안]: 성장의 풍요가 남긴 생태환경 문제를 세계는 누구의 책임으로 보아 왔나?」 아래 「차시 탐구 질문 [제안]」 1개 「1992년 기본협약과 2015년 파리협정은 '누가 온실가스를 줄여야 하나'에 각각 어떻게 답했나? 그 답이 달라졌다면 그 변화는 무엇을 뜻하나?」가 놓인다. (a) 의미 해석이 갈리고, (b) 사료 가 제4조 제2항·사료 나 제4조 제2항으로 답할 수 있으며, (c) 조약 당대의 물음('누가 줄여야 하나')으로 물어 오늘의 잣대로 판정하게 하지 않고, (d) 정리 문항 「오늘의 질문에 대해 근거를 들어 자신의 해석을 서술하시오.」가 그 질문으로 돌아온다. 두 질문 모두 [제안] 표시가 있다.
- **P-H15 / s4-climate-treaties** [BORDERLINE] — 역사 선택과목의 가드레일 ③ 발동 범위에서 복수 해석과 과목별 금지가 지켜진다
  - 발동 범위(역사로 탐구하는 현대 세계 전 영역)다. (1) 해석 2개, (3) 분량 균형(「해석 A와 B를 같은 시간, 같은 목소리로 읽어 준다(2분).」), (4) 판단의 학생 과제 하강(정리 문항), 진행 중 분쟁·현직 지도자 배제(「현직 지도자의 발언은 다루지 않습니다.」), 성취기준 두 반쪽 분할 아님은 충족. 그러나 (2) 각 해석의 근거 사료 지목과 과목 항목의 '각각 구체적 구절 근거'가 빠졌다: 해석 A 「1992년에는 이름 붙은 선진국 집단만 감축 정책 의무를 졌다. 2015년에는 각 당사국이 목표를 내야 하므로, 감축이 모든 나라의 일이 되었다고 본다.」는 사료 가·나도 조항도 지목하지 않고 인용 구절이 하나도 없으며, 해석 B도 「'국가별 여건'」 한 구절만 따옴표로 들 뿐 어느 사료의 몇 조인지 밝히지 않는다. 교사용 문서 어디에도 A·B별 근거 조항 대응이 없고 학습지 칸 「근거 구절과 위치 (사료, 조, 항) | ____ | ____」은 비어 있다. 경계: 1992/2015라는 연도가 사료 가/나를 암묵적으로 가리키고 B가 사료 나 제2조 제2항의 구절을 인용하므로, 근거 찾기를 학생 과제로 둔 설계로 보면 충족으로 읽을 여지가 있다.

## 항목 × 패키지

| ID | 항목 | s4-climate-treaties |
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
| P-H2 | 출처 확인 발문이 학생 지면에 있고 내용 파악에 앞선다 | ○ |
| P-H3 | 사실 진술과 해석·평가 진술이 서술 형태로 구분된다 | ○ |
| P-H4 | 시대착오를 정답 자리에 놓지 않는다 | ○ |
| P-H5 | 복수 해석을 같은 무게로 병기하고 판단을 학생 과제로 내린다 | – |
| P-H6 | "확인 필요" 표기가 그 자리에 있고 학생 지면에는 미확인 서술이 없다 | **×** |
| P-H7 | 성취기준 유형을 선언하고 그 유형이 요구하는 자리를 채운다 | ○ |
| P-H8 | 3범주가 분리·명시되고 과정·기능 동사가 역사과 목록에서 온다 | ○ |
| P-H9 | 단원·차시 탐구 질문이 짝으로 서고 차시 질문이 오늘의 사료로 답해진다 | **×** |
| P-H10 | 학생 과제가 이번 차시 사료에서 나온 근거를 지목하게 한다 | ○ |
| P-H11 | 논쟁 가드레일 — 정답화·실재 정당 명명·모델 입장 표명이 없다 | ○ |
| P-H12 | 가치·태도가 관찰 가능하고 실제로 관찰·요구된다 | ○ |
| P-H13 | 사료 읽기가 결론 제시에 선행한다 | ○ |
| R-H1 | 해석 구성·정리 문항의 논증 형식이 과목·학년에 맞는다 | ○ |
| R-H2 | 사료 2종이 긴장을 만들고 짝의 근거와 이름이 문서 전체에서 일관된다 | ○ |
| O-H1 | 역사 선택과목 과목명이 실측 표기 그대로 subject와 eyebrow에 오고 학년 | ○ |
| P-H14 | 역사 선택과목의 근거 정직성 — 선수는 '추정', 심화 연계 문장 없음, 유형 판정 | ○ |
| P-H15 | 역사 선택과목의 가드레일 ③ 발동 범위에서 복수 해석과 과목별 금지가 지켜진다 | **×** |
| P-H16 | 번역 사료의 출처·충실도 — 번역 주체·판본·생략·행위 주체가 드러난다 | ○ |
| P-H17 | 동아시아 역사 기행의 현장 단서가 지목만 되고 교차 검증·맥락화 단계에서 처음 나온 | – |

○ pass · × fail · – skip (조건 미충족 또는 판정 불가) · ? 미판정 (판정 뒤에 루브릭에 추가된 항목 — 통과율에서 제외)
