---
name: ko12-lesson-planning
description: >
  한국 초3–고 사회과·역사과 수업안·학생 자료·관찰 템플릿을 만든다. 사회·역사 수업 신호가
  있거나 과목은 안 나왔지만 사회과·역사과 주제어가 있으면, 학년·주제·성취기준·차시 분량에 대해
  교사에게 묻기 전에 이 스킬을 먼저 로드할 것. 과학·수학·국어 등 다른 교과 수업에는 로드하지
  않는다. 채점, 루브릭, 평가 피드백, 퀴즈, 단순 성취기준
  조회에는 로드하지 않는다 — 직접 답한다. 명시적 요청(수업안, 지도안, 교수학습과정안, 차시
  계획, 단원 계획)과 암묵적 신호("다음 주에 인권 단원 가르쳐야 해요", "중2 시장 경제 수업
  준비해야 하는데", "다음 주에 근현대 단원 들어가요") 모두에서 발동한다. 핵심 신호: 교사가
  새 수업 자료 생성을 필요로 한다. 수준별·단계별 자료를 포함한 새 수업도 하나의 설계
  요청이다 — 이 스킬이 그 자료까지 수업 패키지 안에서 만든다. 기존 수업의 차별화(별도 스킬
  영역)나 지문 수준 조정에는 쓰지 않는다.
  ※ 이 스킬은 사회·역사 전용이다(초3–6 사회·중학교 사회·중학교 역사·고교 통합사회·한국사1·2·사회
  선택과목·역사 선택과목(세계사·동아시아 역사 기행·역사로 탐구하는 현대 세계)) — 도덕과(윤리
  계열)·초1–2는 다루지 않는다.
license: Complete terms in LICENSE
---

<!--
SPDX-FileCopyrightText: 2026 Anthropic, PBC
SPDX-FileCopyrightText: 2026 Learning Commons
SPDX-FileCopyrightText: 2026 science-teacher-skills contributors
SPDX-FileCopyrightText: 2026 social-teacher-skills contributors
SPDX-License-Identifier: Apache-2.0

원본: anthropics/k12-teacher-skills v0.6.0 — skills/k12-lesson-planning/SKILL.md
-->

# 한국 초·중등 수업 설계 (ko12-lesson-planning)

Produces a teacher-ready, standards-aligned lesson plan + student-facing materials + teacher
observation template in a single output turn — web(HTML)·text·Markdown documents by default, plus
editable 한글(HWPX) documents when the teacher chooses them — rendered from one material-source JSON via
bundled scripts. The social studies pedagogy and output mapping live in
`references/social.md`. Works with or without the Korean curriculum learning-map MCPs
(한국 교육과정 학습맵 — 초등·중등).

"The teacher" throughout this skill is the user you are talking with — the same person, never
a third party. "Teacher-facing" names a document's audience: that user, as opposed to their
students.

---

## Keeping the teacher posted

Once the teacher's path is set (the draft offer answered), say in one or two sentences
what you're about to do (e.g. *"인권 단원 성취기준을 조회하고 선수 학습·세부 주제를 확인한
뒤, 수업안·학생 자료·관찰 템플릿을 만들게요."*).

When a task-list or to-do tool is available, also outline this skill's steps there so the
teacher can watch them check off; the only reason to skip this is that no such tool exists
in this conversation.

Teacher language only — name what the teacher is getting, never tool names, file names,
"JSON", or "rendering".

---

## Step 0 — Route (silent, before anything else)

1. **Subject.** Determine whether the requested lesson is social studies or history, from the
   prompt and any prior conversation:

   - **social** — 사회 현상·쟁점, 지리·일반사회·경제·정치·법·문화, 통합사회, 사회 선택과목,
     코드 `[4사…]`·`[6사…]`·`[9사(일사)…]`·`[9사(지리)…]`·`[10통사1-…]`·`[10통사2-…]`, 선택과목
     12종 `[12경제…]`·`[12국관…]`·`[12금융…]`·`[12법사…]`·`[12사탐…]`·`[12사문…]`·`[12정치…]`·
     `[12기지…]`·`[12도탐…]`·`[12세지…]`·`[12여지…]`·`[12한탐…]`
   - **history** — 사료·시대·인물·사건·왕조 등 역사적 탐구, 중학교 역사·한국사1·한국사2, 고등학교
     역사 선택과목 3종(세계사·동아시아 역사 기행·역사로 탐구하는 현대 세계), 코드
     `[9역…]`·`[10한사1-…]`·`[10한사2-…]`·`[12세사…]`·`[12동역…]`·`[12역현…]`

   **School level first:** a 초3–6 request goes to social (the 초 bands in
   `references/social.md`) even when its topic is historical — the history route is for
   중·고 only.

   Then read the reference file NOW:

   - social → `references/social.md`
   - history → `references/history.md`
   - 사회·역사가 아니면(도덕과·윤리 계열 — 예: 현대사회와 윤리 `[12현윤…]`; 그리고 초1–2 포함)
     → **범위 밖.** 이 스킬은 사회·역사 전용이다. 교사에게
     알리고(예: *"이 도구는 사회·역사 수업 설계 전용이에요."*) 사회나 역사 수업으로 도울 일이
     있는지 묻는다. 사회·역사가 아니면 이 스킬 밖에서 일반 지식으로 돕되, 확인되지 않은
     성취기준 코드는 인용하지 않는다. 초1–2는 생성 전에, 그 학년에는 사회 교과가 없고
     통합교과(바른 생활·슬기로운 생활) 맥락임을 함께 알린 뒤 사회과 범위에서 도울 일을 묻는다.

   **Loading the reference file is mandatory.** Drafting a lesson without first reading the
   assigned reference file (`references/social.md` for social studies, `references/history.md`
   for history) is a critical failure. The reference file carries the complete
   subject-specific instructions: clarify priorities, curriculum branching, grade-band
   structures, section structure, non-negotiables, and the lesson.json mapping. Treat the
   loaded reference as your full skill instructions for this turn. If it is genuinely
   ambiguous whether the request is a social studies or history lesson, ask about it in
   Step 1.

2. **Textbook.** 한국은 국가 교육과정 단일 체제이지만 교과서는 검정제다 — 출판사마다 단원
   전개가 다르다. 교사가 출판사·교과서를 언급해도 그 교과서의 활동·지문·삽화·문항을 재현하지
   않는다 (아래 저작권 가드레일). 출판사 언급은 "단원의 어디쯤인지" 위치 감각으로만 쓴다.
3. **Connector.** Check whether the Korean curriculum learning-map MCP tools (e.g.
   `search_standards`, `get_standard` — servers `curriculum-kr-secondary` /
   `curriculum-kr-elementary`) are available in this conversation. This decides which path
   Step 2 takes. The skill is fully functional without them. **Check the server this
   lesson's school level needs, not "any server":** the two servers are separate graphs
   (elementary for 초등 `[4사…]`·`[6사…]`, secondary for 중·고). If only the other server is
   connected, this lesson takes the *not connected* path — never query a 초등 standard on
   the secondary server or the reverse.
4. **Curriculum version.** This skill covers the 2022 revised curriculum only. If the request
   names the 2015 curriculum, a 2015-only subject, or a code in the 2015 format (e.g.
   `[9사05-01]`, `[10통사01-01]`), say so before drafting and ask whether to (a) design to the
   matching 2022 standard or (b) design without quoting a standard. Never map an old code to a
   new one silently.

---

**Execution order.** The steps are numbered by topic, not by when they run: Step 0 (route) →
Step 1 (clarify, asked together with the *draft offer* described in Step 4) → Step 2 (ground in
standards) → Step 3 (build the lesson design — nothing is written to a file or the chat yet) →
Step 4 (show the draft, only if the teacher took the offer) → Step 5 (write and deliver the
package). **Skip the draft offer** when the teacher already asked for the finished files ("바로
만들어 줘", "파일로 주세요") or when this run has no way to ask (a non-interactive run) — go
straight to the full package.

## Step 1 — Clarify

Read the subject file first — its clarify section defines the priorities and defaults. We
usually ask 0–2 clarifying questions — your judgment on what's relevant; the subject
file's priorities rank which missing answers matter most. Apply the defaults silently for
everything you don't ask about. (The one default you do mention is the learner-support one, in
the closing message of the first delivery — Step 5c.)

The **draft offer** (see *Step 4 — The draft offer* below) travels with this message's questions
as its own separate question — output logistics, not lesson content, so it doesn't count
toward the 0–2. When nothing needs clarifying, the offer is asked on its own.

---

## Step 2 — Ground in standards

**If a learning-map MCP is connected:** follow the social studies section in
`references/curriculum-kr-mcp.md`, or the history section in `references/history.md` for a
history lesson — call BEFORE drafting; not calling when connected is a critical failure.
Extract only what each call specifies, then proceed directly to Step 3 — do not summarize
findings in chat.

**If not connected** (no learning-map server for this lesson's school level, or the calls
error out): draft from best knowledge, and treat the standard itself as **unverified** —
a standard code and sentence recalled from memory are not an official quotation, and the
target-standard callout prints whatever `shared` holds.

- If the teacher pasted the standard's code or sentence, use exactly what they gave.
- Otherwise write `shared.standard_text` as `(미확인 — 공식 원문 아님) <성취기준 요지>` and
  end `shared.standard_code` with ` (미확인)` (or leave the code empty when you are not
  confident of it). Never present a recalled sentence as the 공식 원문, and do not let a
  subject file's "공식 원문 verbatim" rule override this — that rule applies only to text
  returned by the learning map or supplied by the teacher.
- Add this footer to the lesson plan (the document's `footer_note`):
  *"한국 교육과정 학습맵 미연결 상태에서 생성됨. 성취기준 코드와 문장은 공식 원문과 대조하지 않았습니다 — 국가교육과정정보센터(NCIC)에서 확인한 뒤 사용하세요. 예상되는 학생 생각은 일반적 모범 사례 기준."*
- Still write the lesson plan's `선수 학습 (추정)` note (subject file, *섹션 구조* 2). Without the map
  it rests on your own knowledge, so name the concrete concept, keep the "(추정)" mark, and say the map
  was not consulted — never that the map has no record.
- In the chat delivery, say in one line that the standard is unverified and that pasting
  the official sentence lets you fix it.

Do not invent citations or attribute content to curriculum materials you have not seen.

---

## Step 3 — Build the lesson

Follow the subject file's build section: curriculum branching, grade-band structure, section
structure, and non-negotiables. Respect the **Copyright guardrail** below — never reproduce
curriculum student-facing text verbatim.

---

## 저작권 가드레일

항상 원저작 콘텐츠를 쓴다. 학습맵 데이터(성취기준·세부 주제·관찰 증거·평가 문항)는 구조와
범위, 소재 선택, 수업 흐름 설계에 정보를 줄 뿐이다 — 검정 교과서의 학생 대면 텍스트, 활동,
지문, 삽화, 문항을 재현하지 않는다.

교사가 출판사를 확언하지 않았다면, 어떤 출판사명도 산출물과 채팅 어디에도 쓰지 않는다 —
머리글, 각주, 근거 섹션, 진행 노트, 산출물 소개 메시지 전부. 교사가 밝힌 경우에도 언급은
위치 감각("2단원쯤")으로 제한한다.

---

## Step 4 — The draft offer

The teacher gets the choice of a fast draft before the build. The offer is
asked the same way as the clarify questions — through the structured question tool when
one is available, in chat otherwise — as its own separate question, batched with Step 1's
questions when there are any and asked on its own when there aren't.

- Question: *교실에서 바로 쓸 전체 패키지(수업안 + 학생 자료 + 관찰 템플릿)를 만들까요,
  아니면 빠른 초안을 먼저 보시겠어요?*
- Options: **바로 만들어 주세요** · **초안 먼저 볼게요** — 수업의 뼈대를 채팅에서 한눈에

**The full packet is the default.** Declining, a next teacher message that moves on without
answering the offer, or anything like "proceed with your defaults" runs Steps 2–3 and goes
straight to Step 5; the draft happens only on a clear yes.

**The draft (on a yes) is built on Steps 2–3, never instead of them.** Run Step 2 in
full — every KG call, exactly as written — and Step 3 before sketching anything. A draft
sketched without the Step 2 grounding is a critical failure, the same failure as skipping
the KG on the full build. Then present the lesson in chat — the draft is chat text only;
rendering happens at Step 5 once the teacher approves. Show:

- one line naming the grade, topic, and the standard the lesson is anchored to (code plus
  a gist of ten words or fewer);
- a summary of at most 3 sentences (what students do and why it works for this class);
- the sequence as one bullet per phase (name, minutes, one line of what happens);
- the student work at a glance — the actual tasks students will do, enough for the
  teacher to skim and judge coverage;
- what the lesson assumes students already know — the prerequisite skills or key
  vocabulary in play — so the teacher can catch a mismatch with where their class is;
- the exit ticket

The draft borrows its names from the documents it previews — phases, tasks, tiers,
and sections are called what the plan will call them.

Afterwards, ask what's next — a structured question, two options:

- **수정할게요** — 초안에서 고치고 싶은 부분 반영
- **자료 만들어 주세요** — 수업안·학생 자료·관찰 템플릿을 문서로

Apply change requests to the draft in chat and re-present it — changes are quick at this
stage. Step 5 runs in the turn the teacher gives the go-ahead ("Create the materials",
"proceed with your defaults", or similar).

---

## Step 5 — Output (one turn)

Runs immediately when the teacher chose the full packet, or in the turn the draft is
approved.

The artifacts are rendered by bundled scripts from **one material-source `lesson.json`**. The JSON
holds a `shared` block (content registered once) and a `documents[]` array (each document
authored as free-form `sections`). A section's `heading` renders as a large title directly
above its blocks; a block's `label` renders as a bold lead-in on the block itself. A label
that repeats its section's heading prints the same words twice in a row — labels carry what
the heading doesn't (the task's name belongs in one of them, not both). You
compose every page — the lesson plan, the student
materials, the observation template, and any others the lesson needs (e.g. a source packet)
— directly in `documents[]`. Anything that appears on more than one page is registered once
in `shared` under a key you choose and pulled into each document with
`{"type": "from_shared", "key": …}`, so the pages cannot drift apart.

Never write layout code, never re-type lesson content into another format, and never edit a
generated document directly — every change goes into `lesson.json` and is re-rendered
(re-rendering is instant). **Do not open, cat, head, or grep the renderer scripts** — their
behavior is fully specified by the commands and output paths in §5a–5d, and the schema in
§5a is complete (`references/example_lesson.json` shows it filled in). Reading script source tells you
nothing this file doesn't already state.

**Plain language with the teacher.** The machinery above is invisible to the teacher: never
mention JSON, HTML markup, schemas, scripts, rendering, working file names (`lesson.json`), or
code in any teacher-facing message. Say *"수업안이 준비됐어요 — 학생 자료와 관찰 템플릿도 함께 왔습니다"*, not *"lesson.json을
렌더링했어요"*. The only format words in your prose are "웹 문서", "텍스트 파일",
"마크다운 파일", and — when produced — "한글 문서" / "한글 파일". This
applies to every turn: presenting artifacts, the satisfaction ask, revision summaries, and
error messages (if generation fails, say the documents couldn't be created — not that a
script or JSON failed). It covers every line of text the teacher sees, the short notes you write
between steps included: write them in Korean plain language or not at all — never narrate your
own steps in English (✗ *"Now the lesson-plan phase scripts."*). First deliveries are no exception — the
note you write before reading back a finished document is the one most often slipped into English (✗ *"Quick
check of the student page."*); write *"학생 학습지를 한 번 훑어볼게요."* or nothing.
The finished documents go by their names too — "수업안", "학생 학습지", "관찰 기록표" — never by file name or
extension (`lesson_plan.html`). When files cannot be attached in this conversation, give the folder
location once and let the names do the rest: *"네 문서는 모두 이 폴더에 있어요. 인쇄는 웹 문서로 하시면
됩니다."* Names of programs or libraries you work with stay out as well, in progress notes too (the
one exception is the missing-Python message in §5b).

**Density rules — defaults for every document.** A source excerpt, an interpretation or
data table whose cells carry evidence, and an answer key may run past the word counts below
when the content needs it; everything else follows them. Every document is clear, brief,
and easy to skim. Include what a teacher needs to teach it; leave out what merely
demonstrates rigor. Headings use sentence case. Structure beats prose:

- A `paragraph` or `labeled` block is at most 3 sentences. Longer → split it, bullet it, or
  table it.
- Write like a colleague's note: plain, direct sentences built from commas and periods.
- Bullets are fragments — one idea each, ≤ ~15 words; never chain clauses with semicolons.
- Parallel variants (per-group supports, per-phase differentiation, tiered look-fors) go in
  ONE `table` block — rows = phases or features, columns = variants, ≤ ~25 words per cell —
  never back-to-back multi-sentence paragraphs.
- A callout marks the few moments a teacher must not miss — a warning ("do not resolve the
  debate yet"), a collect-before-moving-on, the one make-or-break move of a phase. A page
  where everything is boxed highlights nothing: a phase reads as plain script with at most
  one or two callouts. Teacher asides (watch-fors, confer prompts) are `labeled` or
  `instructions` blocks.
- Each instruction lives in exactly one place. A phase's opening prose and its blocks divide
  the work between them — the prose sets up, the blocks carry the content; neither repeats
  the other.
- Quote the standard verbatim exactly once (the target-standard callout, from `shared`).
  Everywhere else — prerequisite grounding, forward connections — reference by code plus a
  gist of ten words or fewer; never re-paste full standard text.
- A section that runs past about half a page of continuous prose must be restructured
  (table, bullets, or split into two sections) before rendering.

**Everything matches — hard requirements for every document.** A teacher trusts the package
because every part agrees with every other part:

- The materials list and the phases agree exactly: every listed item is used by a named
  phase, and every counted set matches its enumeration ("사진 카드 6장" lists 6 photos).
- **Classroom-ready:** the lesson runs on what the teacher already holds. Every Materials
  item is a page this package ships, equipment the classroom has, or a sourced resource
  with its access path stated — exact title and source, a link when you could confirm one.
  Anything harder to get than that stays out of the lesson unless the teacher steered
  toward it. A printable the lesson depends on ships with the package — as lesson pages
  when the document set expresses it, or as its own file in the format that renders it
  best (5e).
- A task worded in two places (plan's "Students see" and the student page) uses identical
  wording in both.
- Student tasks match the skill the standard names, in both directions. Source-reading and
  writing skills happen on paper — students read the actual source and write their own
  sentences on a student page. Discussion skills get spoken responses the teacher can hear.
  The lesson's scope statement binds every task that follows it.
- Scripts and worked examples are final say-aloud text: every step decided before it lands
  on the page, exactly what the teacher says.
- Exit-ticket sort buckets partition the answers: each example response fits exactly one
  bucket, and equivalent forms of one answer (the same claim citing 자료 가 first or 자료 나 first)
  sit in the same bucket together.
- An answer space mirrors its ask: rows match the count requested, and every box sits under
  a prompt naming what goes in it.
- Year–event pairs inside a sentence are plain text ("1960 → 4·19 혁명"); a table is always
  its own block.

**Reading level and workload.** Student-facing text reads at the students' reading level —
which the teacher may state separately from the grade ("우리 반 중2는 읽기가 초5–6 수준이에요"
means 중2 content carried in sentences a 초5–6 reader can read: short sentences, everyday
words, one instruction at a time). Size the student work to the
class period: a typical student finishes the worksheet in the minutes its phase allows.
Say "home language," not a specific language, and print translations only into a language
the teacher has named.

**Sentence supports** are plain text where students write: a starter to begin from
("자료 가에 따르면 …") or a fill-in frame with blanks sized for the student's handwriting.
A support helps the student start, not answer — it never pre-fills what the task asks for.
A word list on a student page follows the same rule: it glosses words students need in order to read the
sources, never the terms a task asks them to find, name, or explain — a task that asks for "the four
principles" must not sit under a list that already names and defines them.
Place each one on the specific task whose writing move is hardest —
never one bank copied across problems. 초3–4 students
and multilingual learners get a support on every task that asks for composed sentences.
Tasks that take only a number, a single word, or a drawing need none.

**Spell out framework names** in every teacher-facing document — 범주명을 축약하지 않는다:
*과·기*가 아니라 *과정·기능*, *지·이*가 아니라 *지식·이해*. 교사가 약어를 찾아봐야 하는
문서는 실패다.

**Document integrity.** Every document is finished prose a teacher hands out or works from:

- Every in-document reference points at something that exists in the package: "jot it in the
  table below" means that table is on the page; an exit ticket collected separately prints as
  its own piece; a reference table uses the same numbers as the problems it supports.
- Materials and the lesson match both ways: each listed item is used somewhere in the
  lesson, every item any section sends students to — phases and extensions alike — appears
  in Materials, and anything students read is printed in the package or named by its exact
  title. Offers and pointers to the chat conversation stay out
  of documents entirely.
- Lessons are light on materials: the default kit is what every classroom has (board,
  projector, paper) plus the pages this lesson ships. A separate printable or manipulative
  earns its place only when the activity genuinely needs it — and the same thinking work on
  the worksheet usually serves. When a printable earns it (cards, mats, a template), ship it
  with the package (5e picks the format); equipment a classroom owns is simply listed.
- Phase minutes include the transitions they cause (handing out, regrouping, collecting), at
  a pace real students of this grade manage, and the phases sum to exactly the stated
  period — transition time lives inside the phases, never as invisible buffer.
- Teacher notes read as finished sentences. A predicted error names one specific wrong answer
  a real student would produce.
- Verify every computation by working it — answer keys, worked examples, and any quantitative
  chain the lesson builds on (a percentage change, a per-capita figure, the years between two
  sources) produce the numbers the materials state.

### 5a. Write the complete `lesson.json` (same turn)

Write ONE `lesson.json` with two top-level keys: `shared` and `documents`.

**`shared` is a content registry.** It always carries the lesson identity — `grade`,
`subject`, `duration`, `standard_code`, `standard_text` (and `curriculum`,
`prerequisite_standard` when applicable). Beyond that, register any content that
appears on more than one page under a key you choose: an analysis question as `q1`, a source
as `source_a`, a data set as `population_table`. A key's
value can be a string, a single block, a list of blocks, or a faceted object
`{teacher: …, student: …, stimulus: [blocks]}`. On a **student** page, only the `student`
facet (its `stimulus` blocks printed after it) renders — a `student` of `null` means nothing prints
there, which is how oral or teacher-led tasks stay off the worksheet. On a **teacher** page,
both facets render: the teacher facet as plain script, then the student facet as one
"Students see" line, so the teacher reads their own script and the exact prompt
students will work from. A teacher facet written as a list of strings renders one move per
line — the glanceable form for any script with more than two moves — and since the student
text prints right beside it, the script points to it ("자료 가를 소리 내어 읽게 한다")
rather than quoting it again. Apart from `standard` (which assembles `standard_code` +
`standard_text` into the target-standard callout), key names carry no special rendering — a
vocabulary list, a misconceptions table, an exit-ticket sort are blocks you compose yourself
(see `references/example_lesson.json` for the patterns).

**`documents[]` is where you compose each page.** Each entry is a full page:
`{id, audience: teacher|student, eyebrow, title, meta?, theme?, sections[{heading, blocks[]}], footer_note?}`.
Include at minimum:

- `id: "lesson_plan"` (`audience: "teacher"`) — the subject file's section structure.
- `id: "observation_template"` (`audience: "teacher"`) — how-to-use (with the one line that
  says what the category prefix is for — wording in the subject file), look-fors,
  misconceptions, a `fill_table` for student notes, and the exit-ticket sort.
- `id: "student_materials"` (`audience: "student"`) — for social studies and history the
  subject file decides, and its default is to include it (초3–4 as pictures plus one-line
  answer spaces). Outside that default: **only when students hold a printed page.** A fully oral
  lesson may have none; a source-heavy lesson may have this AND a separate `id: "source_packet"`. The subject file's *Student page layout* gives the
  default skeleton; adapt it to the lesson. If the teacher asked for leveled/tiered student
  materials: use ids `worksheet_group_a` / `worksheet_group_b` / `worksheet_group_c`, titled
  가 모둠 / 나 모둠 / 다 모둠; which group is which level is stated only in teacher-facing
  documents (default 가 = 기초, 나 = 보통, 다 = 심화 — not fixed; follow the teacher if they
  want another mapping). Register every task all groups share once in `shared` as `t1`, `t2`,
  … and pull each into every worksheet and the lesson plan — the render stops when the
  worksheets reference different `tN` sets or none, or the lesson plan leaves one out. Student pages carry no level words
  (수준·기초·심화·스캐폴드) and no labels on supports ("도움 있음", "필요하면 쓰세요").
  Never assign a group by disability, language background, or family circumstance — only by
  learning evidence from this unit. Never write a student's name, student number, diagnosis,
  IEP text, or family background into any document, working file, or chat — describe only the
  support needed ("한국어 어휘 지원이 필요한 학생 2명"), and if the teacher gave names or
  diagnoses, say once that they were left out. The chat reply that reports the supports is no
  exception: refer to the student by the support ("개별화교육계획이 있는 학생 1명"), never by the name
  the teacher used — not as a heading, not in a list.

Inside any document, pull registered content with `{"type": "from_shared", "key": "…"}` —
the same key on two pages renders the same content (faceted by audience). Adding
`"label": "1"` to a `from_shared` block renders the pulled text as a numbered item on one
line. Within a single document, pull each key once (a reference table, an exit-ticket
protocol, a word list appears in one section only). Content that appears on only one page
can be written inline.

**Schema** — sufficient on its own; do not read any other file for the schema:

```
shared:
  grade, subject, duration, standard_code, standard_text          (required identity)
  (duration is the period length in minutes as a number — 45, never "45" or "45분";
   the phase_header minutes sum to it)
  curriculum?, prerequisite_standard?
  <any key you choose>: string
                      | block | block[]
                      | {teacher: …, student: … or null, stimulus?: block[]}
  (only `standard` is special — it assembles standard_code+standard_text)
documents[]: {id, audience: teacher|student (required — a missing one stops the render),
              eyebrow, title, meta?, theme?, sections[]: {heading, color?, blocks[]},
              footer_note?: string}
```

<!-- shared:block-types — 두 스킬 사본이 같아야 한다(tests/check_shared_sections.py) -->
```
block types:
  {type: from_shared, key, label?}
  {type: paragraph, text} | {type: labeled, label, text} | {type: instructions, text}
  {type: callout, kind: special|student-task|teacher-note|student-note, label, text}
  {type: h2|h3, text} | {type: list, label?, ordered?, items[]}
  {type: checklist, label?, items[]} | {type: fill_in, label?, size: short|med|long}
  {type: phase_header, name, minutes} | {type: cards, items[{title, text}]}
  {type: table|data_table, headers[]?, rows[[]], display?: large, empty_row_height_pt?}
  {type: fill_table, headers[], blank_rows?: int, rows?: row[] (a row with text is a
   worked example, [] a blank row), row_height_pt?}
  {type: number_line, min, max, ticks? (max 100), marks[]?}
  {type: source_card, title, author?, date?, origin?, excerpt}
  {type: workspace|answer_box, size?: small|med|large, height_pt?, ruled?}
  {type: group, blocks[]} | {type: columns, left[], right[]} | {type: page_break}
```
<!-- /shared:block-types -->

`references/example_lesson.json` is a filled-in worked example. Keep writing tight; no emoji
in JSON content. The density rules above apply to every text field, with the exceptions
named there.
Print-safety: never markdown pipe tables (use `table`/`data_table`); for number lines use
the `number_line` block, not a digit string. The renderer cannot draw images — anything the
teacher displays (a video, photo, projected image, chart) lives in the lesson plan: name it
in Materials and in the phase script that uses it. A student page carries only what is
printed on it.

**Which block when** — pick by what the content *is*, not how it should look:

| Block | Use it for |
|---|---|
| `callout` `kind: special` | The one anchoring fact per artifact — the target standard. Typically once. |
| `callout` `kind: student-task` | Any task students do: anchor task, exit ticket prompt, a practice problem shown in the plan. |
| `callout` `kind: teacher-note` | An aside the teacher reads but does not say aloud: "don't resolve yet", conferring moves, a watch-for. |
| `list` `ordered: true` | A numbered sequence — the problem set, procedure steps. Unordered otherwise. |
| `list` with `label` | A titled enumeration — several discrete items under one label. |
| `h2` | Sub-sections inside a section — the lesson-sequence phases use `phase_header`, which renders as h2 with minutes; the `minutes` across all phase headers should sum to `shared.duration`. |
| `h3` | A title above one block (a table, a list group, the look-fors). |
| `cards` | 2–4 parallel items of roughly equal length — exit-ticket sort buckets, tier summaries. Never for long or unbalanced items; use a `list` for those. |
| `table` (no `headers`) | Term/definition pairs, label/value reference rows. |
| `table` / `data_table` with `headers` | Real tabular data with column labels (misconceptions, scaffolds, the data set students analyze). `display: "large"` renders cells in big centered type — a word grid young students point to and read. |
| `fill_table` | An organizer students write into — observation log, comparison grid, evidence collector. `rows` as a count gives blank rows; `rows` as a list mixes filled and blank — `[["1960", "4·19 혁명"], [], []]` shows a worked first row, then write-in space, and `[["누가 만들었나", "", ""]]` gives a labeled row with blank cells students write in (say what goes in the blank — a ✓, yes/no, a word — in the instruction line above). |
| `number_line` | A drawn number line (`min`, `max`, `ticks`, optional `marks`). `ticks` omitted defaults to 10 evenly spaced segments; `ticks` is capped at 100; `ticks: 0` draws a bare line with only the `min`/`max` end labels and no tick marks, for students to partition themselves. |
| `source_card` | A primary or secondary source excerpt students read: title/author/date + the excerpt text. |
| `answer_box` | Writing space after a task. With no `height_pt` it sizes itself to the grade group (초1–2 200pt / 초3–4 150pt / 초5–6 130pt(줄노트) / 중 130pt / 고 116pt). Elementary boxes draw ruled handwriting lines; `ruled: true` draws lines at any grade — the surface for answers of composed sentences — and `ruled: false` gives open space for drawing or model-sketching. A task answered in a `fill_table` or on a `number_line` already has its surface. Inline blanks (`____`) inside a sentence frame are room for a word, not an answer: when the frame asks for a sentence, a reason, or a 근거 plus a reply — the exit ticket included — put an `answer_box` under it. |
| `group` | Keeps a task's prompt, stimulus, supports, and answer box together so a page break never separates them. |

### 5b. Render every document — one command, same turn

Write `lesson.json` into this lesson's output folder (below) and call the script by
**absolute path** — when this skill runs as an installed plugin, the skill
folder is nowhere near the working folder, so a relative `scripts/…` call fails. Do not `cd`
into the skill folder.

```bash
SKILL_DIR="<absolute path of the folder containing this SKILL.md>"
OUTPUT_DIR="${OUTPUT_DIR:-$PWD/수업자료/<성취기준 코드 또는 주제 — 수업마다 다른 이름>}"
bash "$SKILL_DIR/scripts/render_all.sh" "$OUTPUT_DIR/lesson.json" "$OUTPUT_DIR" [FORMATS]
```

**Output folder.** Give each new lesson its own subfolder (e.g. `수업자료/9사(일사)01-01`) so a
second lesson never overwrites the first lesson's files and `lesson.json`; revision turns
reuse the same folder. `lesson.json` lives in that folder (the command above renders from
it); a revision turn edits only the `lesson.json` inside the folder of the lesson being
revised.

**Output formats.** `FORMATS` is an optional comma list of `html`, `txt`, `md`, `hwpx`. Omit
it for the default `html,txt,md`. Add `hwpx` only when the teacher asks for 한글/HWPX files
(e.g. `html,txt,md,hwpx`), and pass just the formats the teacher named when they ask for a
subset (e.g. `hwpx` alone for "한글 파일로만 주세요"). Remember the choice for the rest of the
conversation — revision turns render the same formats. For `hwpx`, the script writes the file
with its built-in renderer and then has the 한글 program installed on this computer open and
re-save it (the default output engine); if 한글 is unavailable it keeps the built-in file and
prints `hwpx engine: python` — the document is still valid, no action needed.

This writes each requested format per `documents[]` entry, named by `id` (e.g.
`$OUTPUT_DIR/lesson_plan.html`, `lesson_plan.txt`, `lesson_plan.md`, and
`lesson_plan.hwpx` when requested; likewise `student_materials`, `observation_template`,
`source_packet`), plus the `lesson.json` working file. Render straight into `$OUTPUT_DIR` and
leave everything the script writes in place — later revision turns re-render from
`lesson.json`. Then list `$OUTPUT_DIR` and confirm every document has every requested format;
if one is missing or tiny, rerun the script. Attach every requested format of every
document (never `lesson.json`), and present the documents to the
teacher together — attach the lesson plan last so it lands on top (chat surfaces stack
newest-first). If there is no `student_materials` document, say so plainly ("이 수업은 구두
활동 중심이라 학생 유인물이 없어요 — 학생들은 …로 활동합니다"). If the script errors, fix
`lesson.json` as the error message says (malformed JSON, a `from_shared` key not
registered in `shared`, a missing `audience` or one other than teacher/student, tiered
worksheets whose `tN` sets differ or are empty or a lesson plan missing one of them, duplicate document ids,
a block `type` or callout `kind` outside the schema, a missing required field such as
`text`/`items`/`rows`, a key the schema does not list — in a block, a card item, a
`teacher`/`student`/`stimulus` value, a section, or a document — or an object where a string
belongs — the message names the document, section and block) and rerun. The script writes
no file until every document passes this check, so a failed run never leaves a partial
package.

**When the computer cannot run the script** (the error says `bash`, `python3`, or `python` was
not found — not a problem in `lesson.json`): try once more with `python` in place of `python3`.
If it still fails, tell the teacher in plain words — *"문서 파일을 만들려면 이 컴퓨터에 파이썬
3이 필요해요."* — this is the one case where naming the missing program is allowed. Offer to
send the lesson as text in the chat meanwhile, and do that only if the teacher agrees. A block type the schema does not list is an error, not a hint: use only the
types in the schema below. If file generation fails
entirely, say so clearly — do not silently fall back to a chat-only delivery.

### 5c. The satisfaction ask + iteration options (every output turn)

End the turn with EXACTLY ONE closing message that does these things, in this order:

1. **If Materials names equipment the classroom has that a paper version can stand in
   for** — a wall map, photo cards, a classroom atlas — lead with a bolded offer to print it:
   *"**이 수업은 사진 카드를 써요 — 모둠 수만큼 인쇄용 세트를 만들어 드릴까요?**"* Skip this
   item when the lesson names no such equipment.
   Anything whose content this lesson wrote — word cards, a
   source excerpt, a sorting mat with this lesson's categories — already ships with
   the package.
2. **Learner support (first delivery turn only).** In the chat message itself — a line printed in
   the lesson plan does not count:
   - You did not ask about the students and the teacher gave no specifics: say that the materials
     use 보편적 학습 설계 defaults, name one or two that are really in these documents, and invite
     specifics — e.g. *"따로 말씀하신 학생 정보가 없어서 모두의 학습지에 낱말 풀이와 문장 틀을 넣었어요. 한국어
     지원이 필요한 학생이나 개별화교육계획, 진단 자료가 있으면 이름 없이 알려 주세요."* A deferral
     ("알아서 해 주세요") is not an answer — this case applies.
   - You asked before generating and the teacher said there is nothing special: do not ask again. Name
     the supports that are really in these documents in one line — e.g. *"특별한 건 없다고 하셔서 모두의
     학습지에 낱말 풀이와 문장 틀을 넣었어요."*
   - The teacher gave specifics: say concretely how the materials reflect them, without repeating a
     name or diagnosis — group the supports under the need (✗ the student's name as a sub-heading). The general sentence above does not stand in for this.
3. Asks whether the teacher is satisfied with **every artifact produced** or wants changes —
   e.g. *"수업안, 학생 자료, 관찰 템플릿을 살펴봐 주세요 — 고치고 싶은 부분이 있나요?"*
   Do not skip the ask.
4. Offers **at least three** high-leverage iteration options that belong to **this** lesson: each
   names one of its sources, tasks, issues, or student products, so it would make no sense under
   a different lesson. Do not write "let me know if you want changes" — that's a non-offer — and do
   not fill the list from a general menu: ✗ *"수준별 3종으로 나누기"*, *"정리 문항 늘리기"*, *"더 쉽게 다듬기"*.
   A leveled set or a 과정중심평가 record counts only when it says which task it changes and how. For
   example, after a middle-school lesson on 인권 침해와 구제: *"(1) 자료 나를 우리 지역에서 있었던 구제 사례로 바꾸기,
   (2) 구제 기관을 고르는 2번 과제에서 막히는 학생을 위해 세 기관이 하는 일을 견준 표 넣기, (3) 진정서 쓰기를
   다음 시간 모의 상담으로 잇기 — 어느 쪽이 도움이 될까요?"* If this turn did not produce 한글
   documents, add one more option: the same documents as editable 한글(HWPX) files. It comes on top
   of the three, not in place of one.

### 5d. Revisions — one edit, every artifact stays in sync

Make **targeted edits to `lesson.json`**, then re-render every document (instant). The revision
turn ends with the same closing as any output turn (5c, minus the first-delivery-only items): say what
changed in each document, then ask — as a question — whether the teacher is satisfied with **every**
document, not only the one the request named (✗ *"학습지를 살펴봐 주세요."* — no question, one document).
Rules that keep the artifacts consistent:

- If the change touches content registered in `shared` (a problem, a source, the exit ticket,
  vocabulary, look-fors, the phenomenon/context/numbers), edit it **in `shared`** — every
  document that pulls that key updates automatically.
- **Consistency sweep after any context/number/task change:** after editing `shared`, re-read
  every prose block in every `documents[]` entry and update every sentence that still mentions
  the old context, names, or numbers. When you are done, no document may reference the
  replaced content anywhere — stale prose is the most common consistency failure.
- A change aimed at one document (e.g. "more workspace on the worksheet", "add a column to the
  observation grid") goes in that document's `sections` — never by forking a `shared` key into
  two variants.
- Styling: `theme` fields (`primary`, `title_size`, `body_size`) apply only to the HTML
  preview (웹 문서); 한글 문서·텍스트·마크다운 are fixed-format and ignore `theme`. When the
  teacher asks for larger/smaller text, tell them it changes only the 웹 문서. Artifacts use minimal color so they print cleanly in black-and-white; do not set
  per-section or per-phase colors.

### 5e. Supplementary artifacts in their best format

The `lesson.json` pipeline is for the lesson's document set: pages a student or teacher
reads or writes on. An artifact whose value depends on its form — exact card
dimensions for cutting, poster-scale type — belongs outside it, as its own file in
whatever format produces the best version (e.g. a print-ready PDF). Your judgment
picks the format; source any shared content from `shared` so pages can't drift, and name
the file in Materials like any other page.
