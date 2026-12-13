<!--
SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
SPDX-License-Identifier: Apache-2.0
-->

# 파일럿 ground truth — 중학교 3학년 역사 `[9역13-03]`

이 문서는 이 파일럿의 **판정 근거 자료(ground truth)** 다. 값은 전부 아래 클론의 데이터
파일에서 그대로 옮겼다 — 재타이핑·재구성·훈련 지식 추정 없음. MCP 서버 코드는 실행하지
않았다(v0.1 controller Ruling 1 승계: 데이터 파일 직접 판독).

| 항목 | 값 |
|---|---|
| 성취기준 | `[9역13-03]` |
| 데이터 저장소 | `raphysicst-create/korean-secondary-learning-map-mcp` |
| 클론 HEAD | `964bfaef6e02781359288a6c1f55240bfb9c439d` |
| 표준 레코드 | `.superpowers/sdd/2026-08-29-social-port/external/secondary/data/kr/curriculum-standards.json` |
| 원문 파일 | `.superpowers/sdd/2026-08-29-social-port/external/secondary/data/kr/standard-texts.json` |
| 학습 주제 파일 | `.superpowers/sdd/2026-08-29-social-port/external/secondary/data/kr/topics.json` |
| 선수관계 파일 | `.superpowers/sdd/2026-08-29-social-port/external/secondary/data/kr/dependencies.json` |

## 1. 성취기준 원문 (byte-verbatim)

```
한국의 민주화 과정에서 나타난 성과와 과제를 탐구한다.
```

이 문자열이 `lesson.json`·`differentiation.json`의 `shared.standard_text`와 바이트 단위로
같아야 한다. 어절 사이 공백까지 그대로 둔다 — 정규화하지 않는다.

## 2. 레코드 전문 (`get_standard` + `get_topic` + `get_prerequisites` 병합 재현)

```json
{
  "key": "kr-2022-middle-역사:[9역13-03]",
  "code": "[9역13-03]",
  "schoolLevel": "middle",
  "gradeBand": "7-9",
  "subjectKorean": "역사",
  "domainKorean": "근⋅현대 사회로의 전환",
  "summary": "한국의 민주화 과정에서 나타난 성과와 과제를 탐구하기",
  "summaryKind": "mechanical-derivative",
  "sourceRefs": ["kr-nec-2024-3-annex7"],
  "sourceLocator": {
    "attachmentNo": "10003993",
    "code": "[9역13-03]",
    "pdfPage": 91,
    "printedPage": null,
    "section": "역사 > 근⋅현대 사회로의 전환",
    "sha256": "7383ec75add6dae0d1c2138ecfe36dc2c762ab980a96db4aafccface33979e06",
    "sourceId": "kr-nec-2024-3-annex7"
  },
  "deck6Id": "kr.standard.2022.middle.aba8da7f7f776df15358",
  "officialText": "한국의 민주화 과정에서 나타난 성과와 과제를 탐구한다.",
  "officialTextLocator": "pattern-match",
  "linkedTopics": [
    {
      "id": "kr.topic.2022.middle.551fd86ed6a29228e1bf",
      "titleKorean": "역사 — 한국의 민주화 과정에서 나타난 성과와 과제를 탐구하기",
      "facetKey": "core",
      "types": ["conceptual"]
    },
    {
      "id": "kr.topic.2022.middle.5d3cb75848d0a484aa98",
      "titleKorean": "역사 — 한국의 민주화 과정에서 나타난 성과와 과제를 탐구하기 — 자료·맥락 해석과 관점 비교",
      "facetKey": "source-context",
      "types": ["representational"]
    },
    {
      "id": "kr.topic.2022.middle.1d7de09b8b02b5eff97d",
      "titleKorean": "역사 — 한국의 민주화 과정에서 나타난 성과와 과제를 탐구하기 — 근거 기반 판단과 사회적 적용",
      "facetKey": "evidence-judgment",
      "types": ["meta"]
    }
  ],
  "prerequisiteEdges": []
}
```

## 3. 이 파일럿에서의 사용 규칙

- **선수 관계 기록이 없다** — `prerequisiteEdges` 0건. 중학교 역사 전체에서 edge는 1건뿐이며
  그것은 `[9역09-03]`이다(survey-v2 §4). 수업안·차별화 수업안의 선수 학습 줄에 "추정"을 단다.
- **심화 연계 문장을 쓰지 않는다.** 역사에서 나가는 실측 전이 2건 가운데 한국사1 전이의 근거는
  '근대 국가 수립' 주제(`[9역13-01]`), 세계사 전이의 근거는 '문명 형성' 주제(`[9역02-01]`)다
  (survey-v2 §5, 학습맵 `get_transitions` 재확인) — 민주화를 다루는 이 차시에 그 edge를 끌어다 쓰지 않는다.
- 중학교 역사는 표준 1건당 topic 3건(`core` / `source-context` / `evidence-judgment`)이 붙는
  3.00배 패턴이다(survey-v2 §2-1).
- `shared.subject`는 과목명 그대로 **`역사`**, `shared.grade`는 `Grade 9 · 중학교 3학년`.
- 영역명(`domainKorean`)은 **근⋅현대 사회로의 전환** — 가운뎃점은 U+22C5이며 원문 표기 그대로
  옮긴다. 이 영역은 역사 서술 가드레일 ③(복수 해석 병기)의 발동 영역 여덟 곳 중 하나다.

## 4. 수록 사료의 출처 (파일럿 저작 근거)

성취기준과 달리 사료는 학습맵 데이터에 없다. 이 파일럿이 학생 지면에 수록한 사료 2종은
법제처 국가법령정보의 법령 원문(연혁 법령 포함)을 법령 조회 도구(korean-law-mcp)로 열람해
조문을 문자 그대로 옮긴 것이다(열람일 2026-11-30). 아래 문자열이 `lesson.json`·
`differentiation.json`의 `source_a`·`source_b` 발췌와 같아야 한다(굵은 표시 `**…**`와 조
제목 표기는 지면용으로 덧붙인 것).

| 사료 | 열람한 판 | 조회 식별자 | 원문 |
|---|---|---|---|
| 사료 가 앞 문장 — 「대한민국헌법」 제39조 제1항 | 1980. 10. 27. 전부개정·시행(헌법 제9호) | MST 53088 | `대통령은 대통령선거인단에서 무기명투표로 선거한다.` |
| 사료 가 뒤 문장 — 「대한민국헌법」 제67조 제1항 | 1987. 10. 29. 공포, 1988. 2. 25. 시행(현행) | 법령ID 001444, MST 61603 | `대통령은 국민의 보통ㆍ평등ㆍ직접ㆍ비밀선거에 의하여 선출한다.` |
| 사료 나 — 「5·18민주화운동등에관한특별법」 제1조(목적) | 1995. 12. 21. 제정·시행(법률 제5029호) | 법령ID 001159, MST 3390 | `이 법은 1979년 12월 12일과 1980년 5월 18일을 전후하여 발생한 헌정질서파괴범죄행위에 대한 공소시효정지등에 관한 사항등을 규정함으로써 국가기강을 바로잡고 민주화를 정착시키며 민족정기를 함양함을 목적으로 한다.` |

- 사료 가 뒤 문장의 가운뎃점은 원문 표기 `ㆍ`(U+318D)를 그대로 둔다. 사료 나는 제정 당시
  문면이다 — 현행 조문은 2021년 개정으로 문구가 다르므로(예: "헌정질서 파괴범죄와 반인도적
  범죄") 현행본으로 바꿔 싣지 않는다. 법 이름도 제정 당시 표기(붙여 쓴 형태)를 따른다.
- 교사용 배경으로만 쓴 「대한민국헌법」 제1조(현행)도 같은 경로로 열람했다 — 학생 지면에는 없다.

## 5. 설계 판단 (2026-11-30 재작성)

이전 판은 1919년 임시 헌장과 투표율 통계를 사료로 써서 성취기준의 핵심 사건을 다루지 않았고,
해석 A·B가 성취기준의 두 반쪽(성과 대 과제)이었다. `references/history.md`의 "③은 성취기준의
내용을 비켜 가는 이유가 아니다" 규칙에 맞춰 다시 썼다.

- **사실 층**: 4·19 혁명, 5·18 민주화 운동, 6월 민주 항쟁의 발생과 성격은 사실로 서술하고 학생
  지면 연표에 표시 없이 싣는다(가드레일 ③의 하한선, ④의 핵심 사건 단서). 연표의 헌법 개정일과
  법 제정일은 위 표의 열람 값이다. 세 사건의 연도(1960·1980·1987)는 법령 조회로 확인한 값이
  아니라 교과 공통 지식으로 실었다.
- **해석 층**: "1987년의 헌법 개정이 결정적 전환이다"(사료 가를 앞세움) 대 "1987년은 출발점이고
  그 뒤에도 이어진 과정이다"(사료 나를 앞세움). 성과와 과제는 두 해석이 각각 사료에서 끌어오는
  근거이며, 정리 문항이 '이룬 것 하나와 남긴 과제 하나'를 사료에서 찾게 한다.
- **문서 구성**: 수록 사료가 2종이므로 사료 카드는 `source_packet`(사료 묶음)에 싣고 학습지에는 연표만
  둔다(`references/history.md` '산출 문서'). 2026-12-13 이전 판은 학습지에 카드를 직접 실었다.
- **한계**: 사료가 둘 다 법조문이라 그 일을 겪은 사람들의 목소리가 없다. 당시의 선언문·증언·사진은
  이번 작업에서 원문을 확인하지 못해 싣지 않았고, 수업안 설계 노트에서 교사가 소장처에서 확인한
  자료를 직접 띄우도록 안내했다. 이 판은 실채점을 거치지 않았다 — `evals/runs`의 이 파일럿
  기록은 이전 판에 대한 것이다.
