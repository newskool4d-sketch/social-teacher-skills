# Copyright 2026 Anthropic, PBC
# Copyright 2026 Learning Commons
# Copyright 2026 social-teacher-skills contributors
# 원본: anthropics/k12-teacher-skills v0.6.0 — science-teacher-skills를 거쳐 이 저장소에서 수정함
#        (변경 내역은 CHANGELOG.md와 git 이력)
# SPDX-License-Identifier: Apache-2.0

"""Shared-content helpers used by all artifact renderers.

The material-source JSON has a `shared` block holding every piece of content that appears in more
than one artifact (standard, anchor task, problems, exit ticket, look-fors, vocabulary,
misconceptions, sentence supports). Renderers expand it via `expand_from_shared`, so shared
content is written once and can never drift between artifacts.
"""
from __future__ import annotations

import math
import re
import sys

# ---- render-time print-safety repair ---------------------------------------------------
# Markdown pipe tables drawn inside prose fields print as literal '|' rows — a failure
# class that survives prompt instructions, so it is repaired structurally: they become real
# `table` blocks.

_PIPE_LINE = re.compile(r"[^|\n]*\|[^|\n]+\|")            # a line with >=2 pipe chars
_SEP_LINE = re.compile(r"^\s*\|?[\s:|\-]+\|?\s*$")        # |---|:---| separator row


def _parse_pipe_rows(lines: list[str]) -> list[list[str]]:
    rows = []
    for ln in lines:
        if _SEP_LINE.match(ln):
            continue
        rows.append([c.strip() for c in ln.strip().strip("|").split("|")])
    width = max((len(r) for r in rows), default=0)
    return [r + [""] * (width - len(r)) for r in rows]


_INLINE_SEP = re.compile(r"\|\s*:?-{2,}")  # an inline |--- separator (table collapsed to one line)
_BULLET_LINE = re.compile(r"^\s*(?:[•▪‣◦]|[-–])\s+")

# Enumerated sub-parts written mid-prose — "… from Task 1: (a) Predict … (b) Describe …" —
# read as a wall of text. Insert a line break before each "(a)"/"(1)" marker that follows
# sentence-ending punctuation, so every sub-part starts on its own line. Both renderers
# preserve single newlines as line breaks.
_ENUM_MIDPROSE = re.compile(r"(?<=[.!?:;])[ \t]+(?=\((?:[a-h]|\d{1,2})\)\s)")

# Standards bodies write sub-parts as "A. Describe ... B. Describe ..." mid-prose; a verbatim
# standard then renders as a wall of text. Break before each capital-letter marker -- but only
# when the text carries a real enumeration (both "A." and "B." present after sentence ends),
# so initials like "Emmett J. Scott" never trigger it.
_CAP_MARKER = re.compile(r"(?<=[.?])[ \t]+(?=([A-H])\.\s+[A-Z])")


def _repair_cap_subparts(text: str) -> str:
    letters = {m.group(1) for m in _CAP_MARKER.finditer(text)}
    if not {"A", "B"} <= letters:
        return text
    return _CAP_MARKER.sub("\n", text)



def _repair_enum_breaks(blk: dict) -> list[dict]:
    """Put mid-prose enumerated sub-parts ('(a) …', '(2) …') on their own lines."""
    if blk.get("type") == "group":
        return [dict(blk, blocks=[rb for b in blk.get("blocks", [])
                                  for rb in _repair_enum_breaks(b)])]
    if blk.get("type") == "columns":
        return [dict(blk,
                     left=[rb for b in blk.get("left", []) for rb in _repair_enum_breaks(b)],
                     right=[rb for b in blk.get("right", []) for rb in _repair_enum_breaks(b)])]
    if blk.get("type") in ("paragraph", "labeled", "callout") and isinstance(blk.get("text"), str):
        fixed = _repair_cap_subparts(_ENUM_MIDPROSE.sub("\n", blk["text"]))
        if fixed != blk["text"]:
            return [dict(blk, text=fixed)]
    return [blk]


def _repair_inline_bullets(blk: dict) -> list[dict]:
    """Split prose containing bullet-marked lines ('• item') into prose + bullets blocks.
    A paragraph renders newlines as spaces, so bullets written inside a text string run
    together into one unreadable line."""
    if blk.get("type") == "group":
        return [dict(blk, blocks=[rb for b in blk.get("blocks", [])
                                  for rb in _repair_inline_bullets(b)])]
    if blk.get("type") == "columns":
        return [dict(blk,
                     left=[rb for b in blk.get("left", []) for rb in _repair_inline_bullets(b)],
                     right=[rb for b in blk.get("right", []) for rb in _repair_inline_bullets(b)])]
    if blk.get("type") not in ("paragraph", "labeled") or not isinstance(blk.get("text"), str) \
            or "\n" not in blk["text"]:
        return [blk]
    lines = blk["text"].split("\n")
    if not any(_BULLET_LINE.match(ln) for ln in lines):
        return [blk]
    out: list[dict] = []
    buf: list[str] = []
    items: list[str] = []
    first = True

    def flush_text():
        nonlocal first
        t = "\n".join(buf).strip()
        if t:
            out.append(dict(blk, text=t) if first else {"type": "paragraph", "text": t})
            first = False
        buf.clear()

    def flush_items():
        nonlocal first
        if items:
            if first and blk.get("type") == "labeled" and blk.get("label"):
                # The block opens with bullets — keep its label as a lead-in line
                # instead of silently dropping it.
                out.append({"type": "labeled", "label": blk["label"], "text": ""})
            out.append({"type": "list", "items": list(items)})
            first = False
            items.clear()

    for ln in lines:
        if _BULLET_LINE.match(ln):
            flush_text()
            items.append(_BULLET_LINE.sub("", ln, count=1).strip())
        elif ln.strip():
            flush_items()
            buf.append(ln)
        else:
            buf.append(ln)  # blank line — stays in whichever prose run is open
    flush_items()
    flush_text()
    return out or [blk]


def _repair_pipe_tables(blk: dict) -> list[dict]:
    """Split a prose block containing a markdown pipe-table run into prose + table blocks."""
    if blk.get("type") == "group":
        return [dict(blk, blocks=[rb for b in blk.get("blocks", [])
                                  for rb in _repair_pipe_tables(b)])]
    if blk.get("type") == "columns":
        return [dict(blk,
                     left=[rb for b in blk.get("left", []) for rb in _repair_pipe_tables(b)],
                     right=[rb for b in blk.get("right", []) for rb in _repair_pipe_tables(b)])]
    if btype(blk) in ("list", "checklist"):
        # A pipe table inside a bullet item: split the list around it and lift the table out.
        out: list[dict] = []
        cur: list = []
        for item in blk.get("items", []):
            if isinstance(item, str) and _INLINE_SEP.search(item):
                pieces = _repair_pipe_tables({"type": "paragraph", "text": item})
                if any(p.get("type") == "table" for p in pieces):
                    if cur:
                        out.append(dict(blk, items=cur))
                        cur = []
                    out.extend(pieces)
                    continue
            cur.append(item)
        if cur:
            out.append(dict(blk, items=cur))
        return out or [blk]
    if blk.get("type") not in ("paragraph", "labeled", "callout") \
            or not isinstance(blk.get("text"), str):
        return [blk]
    text = blk["text"]
    if "\n" not in text and _INLINE_SEP.search(text):
        # Table collapsed onto one line — restore row boundaries ("| |" marks a row break).
        text = re.sub(r"\|\s+\|", "|\n|", text)
        blk = dict(blk, text=text)
    lines = blk["text"].split("\n")
    if any(_INLINE_SEP.search(ln) for ln in lines):
        # Prose sharing a line with a table row would be swallowed into the table —
        # split "intro text: | a | b |" and "| x | y | trailing text" onto separate lines.
        norm: list[str] = []
        for ln in lines:
            m = re.match(r"^([^|]*[^|\s])\s*(\|.+\|)\s*$", ln)
            if m and not _SEP_LINE.match(ln):
                norm += [m.group(1), m.group(2)]
                continue
            m = re.match(r"^\s*(\|.+\|)\s*([^|]+)$", ln)
            if m and not _SEP_LINE.match(ln):
                norm += [m.group(1), m.group(2)]
                continue
            norm.append(ln)
        lines = norm
    out: list[dict] = []
    buf: list[str] = []
    i, first = 0, True

    def flush():
        nonlocal first
        t = "\n".join(buf).strip()
        if t:
            out.append(dict(blk, text=t) if first else {"type": "paragraph", "text": t})
            first = False
        buf.clear()

    while i < len(lines):
        if _PIPE_LINE.search(lines[i]):
            j = i
            while j < len(lines) and (_PIPE_LINE.search(lines[j]) or _SEP_LINE.match(lines[j])):
                j += 1
            if sum(1 for k in range(i, j) if not _SEP_LINE.match(lines[k])) >= 2:
                flush()
                if first and blk.get("label"):
                    # 본문이 표로 시작해도 label(과 callout 틀)은 남긴다.
                    out.append(dict(blk, text=""))
                rows = _parse_pipe_rows(lines[i:j])
                out.append({"type": "table", "headers": rows[0],
                            "rows": rows[1:] or [[""] * len(rows[0])]})
                first = False
                i = j
                continue
        buf.append(lines[i])
        i += 1
    flush()
    return out or [blk]


# Keys in `shared` that are document/identity metadata, never expanded as content blocks.
_IDENTITY_KEYS = {"grade", "subject", "duration", "curriculum", "standard_code",
                  "standard_text", "prerequisite_standard", "smps"}


# shared 값의 facet 이름 — 이 밖의 키는 오타로 본다.
_FACET_KEYS = ("teacher", "student", "stimulus")


def _reject_unknown_keys(obj: dict, known, what: str, legacy=()) -> None:
    """렌더러가 읽지 않는 키에 내용이 들어 있으면 멈춘다. 조용히 버리면 출처·제목·과제가 빠진
    문서가 오류 없이 나간다. 빈 값(null·빈 문자열·빈 목록)은 잃을 내용이 없으므로 넘어간다."""
    bad = [str(k) for k in obj
           if k not in known and k not in legacy and obj[k] not in (None, "", [], {})]
    if bad:
        raise ValueError(f"알 수 없는 {what} 키 {', '.join(map(repr, sorted(bad)))} — "
                         f"쓸 수 있는 키: {', '.join(known) or '(없음)'}")


def _is_block(v) -> bool:
    return isinstance(v, dict) and ("type" in v or "blocks" in v)


def _as_blocks(v) -> list[dict]:
    """Coerce a shared-registry value into renderer blocks. Accepts a block dict, a list of
    block dicts, a typeless dict carrying the text/label/items field shapes (the schema's
    stable contract — a `{label, text}` value renders as a labeled block, never as its
    Python repr), or anything else (-> a single paragraph)."""
    if v is None or v == "":
        return []
    if _is_block(v):
        return [v]
    if isinstance(v, dict) and v.get("items"):
        return [{"type": "list", **v}]   # 나머지 키도 실어 보낸다 — 모르는 키는 구조 검증이 잡는다
    if isinstance(v, dict) and v.get("text"):
        btype = "labeled" if v.get("label") else "paragraph"
        return [{"type": btype, **v}]
    if isinstance(v, list) and v and all(_is_block(x) for x in v):
        return list(v)
    if isinstance(v, list) and any(isinstance(x, (dict, list)) for x in v):
        # 문자열과 블록이 섞인 목록 — 각각 제 모양으로 푼다 (repr로 찍지 않는다).
        return [b for x in v for b in _as_blocks(x)]
    if isinstance(v, list):
        return [{"type": "list", "items": ["" if x is None else str(x) for x in v]}]
    if isinstance(v, dict):
        # text·items·type 어느 것도 없는 dict — 지면에 Python repr가 찍히는 대신 멈춘다.
        raise ValueError("해석할 수 없는 값 — 블록(type), {label, text}, {items}, "
                         "{teacher, student, stimulus} 중 하나여야 함 "
                         f"(받은 키: {', '.join(sorted(str(k) for k in v)) or '(없음)'})")
    return [{"type": "paragraph", "text": str(v)}]


def _facet_text(v) -> str:
    """Flatten a plain facet (string / paragraph / list blocks) to text, or '' if it
    contains richer blocks that should render as-is."""
    blocks = _as_blocks(v)
    if not blocks or not all(b.get("type") in ("paragraph", "list") for b in blocks):
        return ""
    return "\n".join(b.get("text", "") if b.get("type") == "paragraph"
                     else "\n".join(f"- {it}" for it in b.get("items", []))
                     for b in blocks)


def _faceted(val: dict, audience: str) -> list[dict]:
    """Expand a {teacher?, student?, stimulus?} value.

    Student pages: student facet, then stimulus — the worksheet reads task-then-surface —
    and nothing else: teacher script never reaches the worksheet, and a null/absent
    student facet renders nothing (so oral/teacher-led tasks leave no trace).

    Teacher pages: stimulus + teacher facet as plain script, then the
    student facet as ONE quoted "Students see" line — the teacher reads their own script and
    the exact prompt students will work from, the way a printed teacher edition shows both.
    Neither facet is a callout: callouts are reserved for the few moments a teacher must not
    miss, and a page where every task is boxed highlights nothing."""
    out: list[dict] = list(_as_blocks(val.get("stimulus")))
    if audience != "teacher":
        out[:0] = _as_blocks(val.get("student"))
        return out
    t_blocks = _as_blocks(val.get("teacher"))
    if len(t_blocks) == 1 and t_blocks[0].get("type") == "list":
        # A list-form script renders as a real list — one glanceable move per line —
        # not a paragraph with dash-prefixed lines.
        out.append(t_blocks[0])
    else:
        t = _facet_text(val.get("teacher"))
        if t:
            out.append({"type": "instructions", "text": t})
        else:
            out.extend(t_blocks)
    s = _facet_text(val.get("student"))
    if s:
        out.append({"type": "labeled", "label": "학생에게 보이는 과제", "text": s})
    else:
        out.extend(_as_blocks(val.get("student")))
    return out


def expand_from_shared(key: str, shared: dict, audience: str = "teacher",
                       blk: dict | None = None) -> list[dict]:
    """Expand a `{"type": "from_shared", "key": ...}` block into plain renderer blocks.

    The registry is freeform: any key the model registered in `shared` resolves the same way.
    The only special case is `standard`, which is stored under `standard_code`/`standard_text`
    rather than a single key.

    audience: "teacher" (lesson plan / observation) or "student" (worksheet).
    blk: the originating from_shared block — carries an optional `label` for numbered tasks.
    """
    shared = dict(shared or {})
    if key == "standard":
        if not (shared.get("standard_text") or shared.get("standard_code")):
            return []
        code = str(shared.get("standard_code", "")).strip()
        return [{"type": "callout", "kind": "special",
                 "label": f"성취기준 {code}".strip(),
                 "text": shared.get("standard_text", "")}]

    if key not in shared:
        # 오타 난 키가 과제를 조용히 지우면 "세 수준이 어긋날 수 없다"는 계약이 깨진다 —
        # 렌더를 멈춰 JSON을 고치게 한다.
        known = ", ".join(sorted(str(k) for k in shared)) or "(없음)"
        raise ValueError(f"from_shared: shared에 없는 키 {key!r} — 등록된 키: {known}")
    val = shared[key]
    if val is None or val == "" or val == []:
        return []
    if key in _IDENTITY_KEYS:
        return [{"type": "paragraph", "text": str(val)}]

    try:
        if isinstance(val, dict) and not _is_block(val) and any(k in val for k in _FACET_KEYS):
            # {"teacher": …, "students": …}처럼 facet 이름이 틀리면 학습지에서 과제가 통째로
            # 사라진다 — null·부재 facet은 "찍지 않음"이라는 뜻이라 렌더 결과로는 구분되지 않는다.
            _reject_unknown_keys(val, _FACET_KEYS, "facet")
            out = _faceted(val, audience)
        else:
            out = _as_blocks(val)
    except ValueError as e:
        raise ValueError(f"shared[{key!r}]: {e}") from None

    # `{type: from_shared, key: p1, label: "1"}` — fold the label into the first text-bearing
    # block (scanning past leading diagram blocks, which have nothing to fold into) so a
    # numbered prompt renders on one line, not an orphan number above a paragraph.
    # A label must never render alone. Dispatch on that block's FIELDS, not its
    # type name — type names change (callout -> instructions broke the old version of
    # this); the text/label/items field shapes are the schema's stable contract.
    label = (blk or {}).get("label")
    if label and out:
        i = next((j for j, b in enumerate(out)
                  if b.get("label") or b.get("text") or b.get("items")), 0)
        first = out[i]
        if first.get("label"):
            out[i] = {**first, "label": f"{label}. {first['label']}"}
        elif first.get("text"):
            out[i] = {"type": "labeled", "label": str(label), "text": first["text"]}
        elif first.get("items"):
            items = list(first["items"])
            out[i] = {"type": "labeled", "label": str(label), "text": str(items[0])}
            if items[1:]:
                out.insert(i + 1, {**first, "items": items[1:]})
        else:
            out.insert(i, {"type": "labeled", "label": str(label), "text": ""})
    return out


def expand_blocks(blocks: list, shared: dict, audience: str = "teacher",
                  _depth: int = 0) -> list[dict]:
    """Replace any from_shared blocks in a block list (recursing into columns and groups,
    and into shared values that themselves pull from shared)."""
    if _depth > 8:
        raise ValueError("from_shared가 서로를 끝없이 참조함 — shared 값 안의 from_shared를 확인")
    out: list[dict] = []
    for blk in blocks or []:
        if not isinstance(blk, dict):
            out.append(blk)  # 구조 검증이 위치와 함께 알린다
            continue
        btype = blk.get("type")
        if btype == "from_shared":
            _reject_unknown_keys(blk, ("type", "key", "label"), "from_shared")
            out.extend(expand_blocks(
                expand_from_shared(blk.get("key", ""), shared, audience, blk),
                shared, audience, _depth + 1))
        elif btype == "columns":
            out.append({**blk,
                        "left": expand_blocks(blk.get("left", []), shared, audience, _depth),
                        "right": expand_blocks(blk.get("right", []), shared, audience, _depth)})
        elif btype == "group":
            out.append({**blk, "blocks": expand_blocks(blk.get("blocks", []), shared,
                                                       audience, _depth)})
        else:
            out.append(blk)
    return out


_PROMPT_TYPES = ("paragraph", "labeled", "callout", "list", "h3")


def _pair_writing_space(blocks: list[dict]) -> list[dict]:
    """Glue a prompt block to the workspace/answer_box that follows it so a page break can
    never separate a question from its writing space (renderers keep groups together).
    Types are compared post-alias (btype) so canonical and legacy names both pair."""
    out: list[dict] = []
    i = 0
    while i < len(blocks):
        b = blocks[i]
        if (btype(b) in _PROMPT_TYPES and i + 1 < len(blocks)
                and btype(blocks[i + 1]) == "workspace"):
            out.append({"type": "group", "blocks": [b, blocks[i + 1]]})
            i += 2
            continue
        out.append(b)
        i += 1
    return out


def _strip_heading_echo(section: dict) -> dict:
    """Drop a leading repeat of the section heading from the first text block —
    'If you finish early' + text starting 'If you finish early: …' prints twice."""
    heading = str(section.get("heading", "")).strip().rstrip(":").strip()
    blocks = section.get("blocks") or []
    if not heading or len(heading) < 4 or not blocks:
        return section
    first = blocks[0]
    btype = first.get("type")
    target = first if btype in ("paragraph", "labeled", "callout") else None
    if btype == "group" and first.get("blocks"):
        inner = first["blocks"][0]
        target = inner if inner.get("type") in ("paragraph", "labeled", "callout") else None
    if not target or not isinstance(target.get("text"), str):
        return section
    m = re.match(r"\s*\**" + re.escape(heading) + r"\**\s*[:!.—–-]\s*", target["text"],
                 re.IGNORECASE)
    if not m or not target["text"][m.end():].strip():
        return section
    fixed = dict(target, text=target["text"][m.end():])
    if btype == "group":
        new_first = dict(first, blocks=[fixed] + first["blocks"][1:])
    else:
        new_first = fixed
    return {**section, "blocks": [new_first] + blocks[1:]}


def expand_document(data: dict, audience: str = "teacher") -> dict:
    """Return a copy of a document dict with all from_shared blocks expanded."""
    shared = data.get("shared", {})
    doc = dict(data)
    validate_structure(data)
    doc["sections"] = [
        {**s, "blocks": expand_blocks(s.get("blocks", []), shared, audience)}
        for s in data.get("sections", [])
    ]
    # 확장 뒤에 검사한다 — 문서 고유 블록과 shared에서 끌어온 블록을 한 번에 본다.
    for si, s in enumerate(doc["sections"], 1):
        validate_blocks(s["blocks"], f"{_doc_name(data)} 섹션 {si}"
                                     f"({str(s.get('heading') or '').strip() or '제목 없음'})")
    # Print-safety repair pass — post-expansion so it covers model prose AND shared content,
    # in every artifact and both output formats (HTML and HWPX render through here).
    doc["sections"] = [
        {**s, "blocks": _pair_writing_space(
            [rb for b in s.get("blocks", [])
             for eb in _repair_enum_breaks(b)
             for tb in _repair_pipe_tables(eb)
             for rb in _repair_inline_bullets(tb)])}
        for s in doc["sections"]
    ]
    doc["sections"] = [_strip_heading_echo(s) for s in doc["sections"]]
    return doc


# ============================================================================
# Shared rendering primitives — format-agnostic helpers used by every renderer.
# Moved from render_lesson_html.py so render_lesson_hwpx.py can import the same
# theme, alias, callout, and grade-band logic without duplication.
# ============================================================================

DEFAULT_THEME = {
    "primary": "#17A267", "title_color": "#14613F",
    "text": "#222222", "muted": "#666666", "rule": "#D0D4D8", "border": "#CBD2D8",
    "title_size": 22, "body_size": 10.5,
}
HEX = re.compile(r"^#[0-9A-Fa-f]{3,8}$")

# Legacy block-type names -> canonical names. Keeps existing lesson JSONs rendering.
ALIASES = {"subheading": "h3", "bullets": "list", "answer_box": "workspace",
           "data_table": "table",
           # frame_bank retired as a component: legacy JSON renders as a plain
           # labeled list — sentence supports are ordinary text the model
           # composes, not a boxed special.
           "frame_bank": "list"}


def btype(blk: dict) -> str:
    t = blk.get("type") or "paragraph"
    return ALIASES.get(t, t)


# Callout kinds: semantic name -> (icon, css class). Legacy `style`/`role` values map in.
CALLOUT_KINDS = {
    "special":      ("⭐", "special"),
    "student-task": ("📌", "task"),
    "teacher-note": ("✋", "tnote"),
    "student-note": ("✋", "snote"),
}
CALLOUT_ALIASES = {
    "accent": "special", "standard": "special",
    "info": "student-task", "activity": "student-task",
    "note": "teacher-note", "tip": "teacher-note",
    "warning": "teacher-note", "caution": "teacher-note", "important": "special",
}


def resolve_callout_kind(blk: dict) -> str:
    raw = str(blk.get("kind") or blk.get("role") or blk.get("style") or "student-task").lower()
    return raw if raw in CALLOUT_KINDS else CALLOUT_ALIASES.get(raw, "student-task")


# ============================================================================
# 구조 검증 — 오타 난 type·키, 잘못된 값 타입을 렌더 전에 잡는다. 모르는 블록을
# 조용히 지우면 답란·자료가 빠진 학습지가 오류 없이 나간다; from_shared 키 오타와
# 같은 등급의 실패이므로 같은 방식(ValueError → 렌더 중단)으로 다룬다.
# ============================================================================

BLOCK_TYPES = frozenset({
    "paragraph", "labeled", "h1", "h2", "h3", "instructions", "list", "checklist",
    "callout", "cards", "fill_in", "phase_header", "group", "workspace", "labeled_box",
    "page_break", "table", "columns", "source_card", "fill_table", "number_line",
}) | frozenset(ALIASES)

# 타입별 필수 필드(별칭을 푼 정식 이름 기준). 안쪽 튜플은 "이 중 하나".
_REQUIRED = {
    "paragraph": (("text",),), "labeled": (("text",),), "instructions": (("text",),),
    "h1": (("text",),), "h2": (("text",),), "h3": (("text",),),
    "list": (("items",),), "checklist": (("items",),), "cards": (("items",),),
    "callout": (("text", "body", "content", "label"),),
    "phase_header": (("name",),), "group": (("blocks",),), "table": (("rows",),),
    "columns": (("left", "right"),), "source_card": (("excerpt", "text"),),
}
_TEXT_KEYS = ("text", "label", "name", "title", "excerpt", "author", "date", "origin",
              "body", "content")

# 타입별로 렌더러가 읽는 키(SKILL.md 5a 스키마). 새 필드를 렌더러에 더하면 여기에도 더한다.
_WORKSPACE_KEYS = ("size", "height_pt", "ruled")
_BLOCK_KEYS = {
    "paragraph": ("text",), "labeled": ("label", "text"), "instructions": ("text",),
    "h1": ("text",), "h2": ("text",), "h3": ("text",),
    "list": ("label", "ordered", "items"), "checklist": ("label", "items"),
    "callout": ("kind", "label", "text"), "cards": ("items",), "fill_in": ("label", "size"),
    "phase_header": ("name", "minutes"), "group": ("blocks",), "workspace": _WORKSPACE_KEYS,
    "labeled_box": ("label",) + _WORKSPACE_KEYS, "page_break": (), "columns": ("left", "right"),
    "table": ("headers", "rows", "display", "empty_row_height_pt"),
    "fill_table": ("headers", "blank_rows", "rows", "row_height_pt"),
    "source_card": ("title", "author", "date", "origin", "excerpt"),
    "number_line": ("min", "max", "ticks", "marks"),
}
# 스키마에는 없지만 렌더러가 받아 주는 옛 키 — 오류로 보지 않되 안내문에는 싣지 않는다.
_LEGACY_BLOCK_KEYS = {
    "checklist": ("ordered",), "callout": ("role", "style", "body", "content"),
    "table": ("row_height_pt",), "fill_table": ("cols", "empty_row_height_pt", "display"),
    "source_card": ("text",),
}
_SECTION_KEYS = ("heading", "blocks", "color")
_DOC_KEYS = ("id", "audience", "eyebrow", "title", "meta", "theme", "sections", "footer_note")
_LEGACY_DOC_KEYS = ("shared", "subject", "grade", "duration", "curriculum", "materials",
                    "standard_code", "standard_text", "prerequisite_standard", "smps")


def _doc_name(data: dict) -> str:
    return f"문서 {str(data.get('id') or data.get('title') or '(id 없음)')!r}"


def _is_scalar(v) -> bool:
    return v is None or isinstance(v, (str, int, float))


def validate_structure(data: dict) -> None:
    """문서의 뼈대 — sections[]와 각 섹션의 blocks[]."""
    name = _doc_name(data)
    sections = data.get("sections")
    if not isinstance(sections, list) or not sections:
        hint = " ('section'이 아니라 'sections')" if "section" in data else ""
        raise ValueError(f"{name}: sections는 비어 있지 않은 목록이어야 함{hint}")
    try:
        _reject_unknown_keys(data, _DOC_KEYS, "문서", _LEGACY_DOC_KEYS)
    except ValueError as e:
        raise ValueError(f"{name}: {e}") from None
    for si, s in enumerate(sections, 1):
        if not isinstance(s, dict):
            raise ValueError(f"{name} 섹션 {si}: 객체여야 함 (받은 값: {type(s).__name__})")
        if not isinstance(s.get("blocks"), list):
            hint = " ('block'이 아니라 'blocks')" if "block" in s else ""
            raise ValueError(f"{name} 섹션 {si}: blocks는 목록이어야 함{hint}")
        if not _is_scalar(s.get("heading")):
            raise ValueError(f"{name} 섹션 {si}: heading은 문자열이어야 함")
        try:
            _reject_unknown_keys(s, _SECTION_KEYS, "섹션")
        except ValueError as e:
            raise ValueError(f"{name} 섹션 {si}: {e}") from None


def validate_blocks(blocks, where: str) -> None:
    """확장이 끝난 블록 목록을 재귀 검사한다. 위반은 위치와 함께 ValueError."""
    if not isinstance(blocks, list):
        raise ValueError(f"{where}: 블록 목록이어야 함 (받은 값: {type(blocks).__name__})")
    for bi, blk in enumerate(blocks, 1):
        at = f"{where} 블록 {bi}"
        if not isinstance(blk, dict):
            raise ValueError(f"{at}: 블록은 객체여야 함 (받은 값: {type(blk).__name__})")
        raw = blk.get("type")
        if raw is None:
            raise ValueError(f"{at}: type이 없음 (받은 키: {', '.join(sorted(blk))})")
        if raw == "from_shared":
            raise ValueError(f"{at}: from_shared가 확장되지 않음")
        if raw not in BLOCK_TYPES:
            raise ValueError(f"{at}: 알 수 없는 type {raw!r} — 쓸 수 있는 type: "
                             f"{', '.join(sorted(BLOCK_TYPES))}, from_shared")
        t = ALIASES.get(raw, raw)
        if raw != "frame_bank":
            for alts in _REQUIRED.get(t, ()):
                if not any(k in blk for k in alts):
                    raise ValueError(f"{at} ({raw}): 필수 필드 없음 — {' 또는 '.join(alts)} "
                                     f"(받은 키: {', '.join(sorted(blk))})")
            try:
                _reject_unknown_keys(blk, _BLOCK_KEYS[t], "블록",
                                     ("type",) + _LEGACY_BLOCK_KEYS.get(t, ()))
                if t == "cards" and isinstance(blk["items"], list):
                    for it in blk["items"]:
                        if isinstance(it, dict):
                            _reject_unknown_keys(it, ("title", "text"), "카드 항목")
            except ValueError as e:
                raise ValueError(f"{at} ({raw}): {e}") from None
        for k in _TEXT_KEYS:
            if not _is_scalar(blk.get(k)):
                raise ValueError(f"{at} ({raw}): {k}는 문자열이어야 함 "
                                 f"(받은 값: {type(blk[k]).__name__})")
        if t == "callout":
            kind = blk.get("kind") or blk.get("role") or blk.get("style")
            if kind is not None and str(kind).lower() not in CALLOUT_KINDS \
                    and str(kind).lower() not in CALLOUT_ALIASES:
                raise ValueError(f"{at} (callout): 알 수 없는 kind {kind!r} — "
                                 f"{', '.join(CALLOUT_KINDS)}")
        if "items" in blk and t in ("list", "checklist", "cards"):
            items = blk["items"]
            if not isinstance(items, list):
                raise ValueError(f"{at} ({raw}): items는 목록이어야 함 "
                                 f"(받은 값: {type(items).__name__})")
            for ii, it in enumerate(items, 1):
                ok = _is_scalar(it) or (t == "cards" and isinstance(it, dict) and all(
                    _is_scalar(it.get(k)) for k in ("title", "text")))
                if not ok:
                    raise ValueError(f"{at} ({raw}) 항목 {ii}: 문자열이어야 함 "
                                     f"(받은 값: {type(it).__name__})")
        if t in ("table", "fill_table") and isinstance(blk.get("rows"), list):
            for ri, r in enumerate(blk["rows"], 1):
                cells = r if isinstance(r, list) else list(r.values()) \
                    if isinstance(r, dict) else [r]
                if not all(_is_scalar(c) for c in cells):
                    raise ValueError(f"{at} ({raw}) 행 {ri}: 칸은 문자열이어야 함")
        if t in ("table", "fill_table") and isinstance(blk.get("headers"), list) \
                and not all(_is_scalar(h) for h in blk["headers"]):
            raise ValueError(f"{at} ({raw}): headers의 각 칸은 문자열이어야 함")
        if t == "group":
            validate_blocks(blk.get("blocks"), at)
        if t == "columns":
            for side in ("left", "right"):
                validate_blocks(blk.get(side, []), f"{at} {side}")


class Theme:
    def __init__(self, overrides: dict | None):
        t = dict(DEFAULT_THEME)
        t.update(overrides or {})
        self.raw = t
        self.answer_height, self.answer_gap, self.answer_row = 120.0, 22.0, 96.0
        self.ruled_default = False
        self.student_doc = False

    def safe(self, key: str) -> str:
        val = str(self.raw.get(key, DEFAULT_THEME.get(key, "")))
        return val if HEX.match(val) else str(DEFAULT_THEME.get(key, "#222222"))


def meta_text(meta) -> str:
    """Normalize `meta` to a display string. The schema says it's a string, but models
    sometimes emit a list of {label, value} dicts — join those as 'Label: value · …'."""
    if isinstance(meta, dict):
        meta = [meta]
    if isinstance(meta, (list, tuple)):
        parts = []
        for item in meta:
            if isinstance(item, dict):
                label = str(item.get("label") or "").rstrip(":").strip()
                value = str(item.get("value") or item.get("text") or "").strip()
                parts.append(f"{label}: {value}" if label and value else (value or label))
            elif item:
                parts.append(str(item))
        return " · ".join(p for p in parts if p)
    return str(meta) if meta else ""


def grade_number(data: dict):
    """Best-effort grade parse: 0 for K, 1-12, or None."""
    shared = data.get("shared") or {}
    for src in (data.get("grade"), shared.get("grade") if isinstance(shared, dict) else None):
        s = str(src or "").strip().lower()
        if not s:
            continue
        if s.startswith("k") or "kind" in s:
            return 0
        if "grade" not in s:
            # 한국식 표기 — "중학교 2학년"·"고1"의 첫 숫자를 그대로 읽으면 초등 저학년
            # 프로필(큰 답란·괘선)로 렌더된다. 학교급을 더해 1–12로 옮긴다.
            km = (re.search(r"(초|중|고)(?:등학교|학교|등학생|학생|등)?\s*(\d)", s)
                  or re.search(r"(초등|중학|중등|고등).*?(\d)\s*학년", s))   # "중학교 사회 2학년"
            if km:
                return {"초": 0, "중": 6, "고": 9}[km.group(1)[0]] + int(km.group(2))
            if re.search(r"[가-힣]", s):
                # 학교급이 없는 한국식 표기. "통합사회1"의 1은 학년이 아니고, "1학년"·"2학년"은
                # 초1–2가 범위 밖이므로 중·고다 — 어느 쪽인지 모르니 기본 답란을 쓴다.
                km = re.search(r"(\d{1,2})\s*학년", s)
                if km and 3 <= int(km.group(1)) <= 12:
                    return int(km.group(1))
                continue
        m = re.search(r"\d{1,2}", s)
        if m and int(m.group(0)) <= 12:   # "2022 개정 …"의 20 같은 값은 학년이 아니다
            return int(m.group(0))
    for which, src in (("eyebrow", data.get("eyebrow")), ("meta", meta_text(data.get("meta")))):
        s = str(src or "").lower()
        if "kindergarten" in s:
            return 0
        m = (re.search(r"\bgrade[:\s]*(k|\d{1,2})\b", s)
             or re.search(r"\b(\d{1,2})(?:st|nd|rd|th)[\s-]*grade\b", s))
        if not m and which == "eyebrow":
            m = re.search(r"^\s*(k|1[0-2]|[1-9])(?:st|nd|rd|th)?\b"
                          r"(?!\s*(?:min|minute|hour|problem|tier|page|point|task|question))", s)
        if m:
            g = m.group(1)
            return 0 if g == "k" else int(g)
    return None


def answer_profile(data: dict) -> tuple:
    """학년군별 답란 기본값: (높이 pt, 줄 간격 pt, 표 행 pt, 기본 줄노트 여부).

    한국 학년군(초1–2 / 초3–4 / 초5–6 / 중1–3 / 고1–3)마다 하나 — 같은 학년군의 두 학년이
    다른 크기로 나오지 않게 한다. 초등은 손글씨 줄노트가 기본이고, 블록의 `ruled`가 우선한다."""
    n = grade_number(data)
    if n is None:
        return 120.0, 22.0, 96.0, False
    if n <= 2:
        return 200.0, 40.0, 160.0, True
    if n <= 4:
        return 150.0, 28.0, 126.0, True
    if n <= 6:
        return 130.0, 24.0, 108.0, True
    if n <= 9:
        return 130.0, 24.0, 108.0, False
    return 116.0, 22.0, 96.0, False


def coerce_marks(raw):
    """Number-line marks: bare numbers or {position/value, label} dicts -> [(value, label)].
    Models write both forms; a mark the renderer can't read must never vanish silently —
    a task that says "the point for 1/6 is shown" depends on it being drawn."""
    out = []
    for m in raw or []:
        if isinstance(m, (int, float)) and not isinstance(m, bool):
            out.append((float(m), None))
        elif isinstance(m, dict):
            v = m.get("position", m.get("value", m.get("x")))
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                lab = m.get("label")
                out.append((float(v), str(lab) if lab not in (None, "") else None))
    return out


WORKSPACE_SIZES = {"small": 70.0, "med": 130.0, "large": 220.0}
FILL_IN_CHARS = {"short": 12, "med": 28, "long": 60}  # underscore counts for non-CSS formats


def workspace_height(blk: dict, theme: Theme) -> float:
    """Resolve a workspace block's height in points (format-agnostic)."""
    h = blk.get("height_pt")
    if h is None:
        h = WORKSPACE_SIZES.get(str(blk.get("size", "")).lower())
    if h is None:
        h = theme.answer_height
    try:
        return float(h)
    except (TypeError, ValueError):
        return float(theme.answer_height)


def label_text(blk: dict) -> str:
    """Normalized label string — strips a trailing colon so renderers can add their own
    consistently without doubling it."""
    label = blk.get("label")
    return "" if label is None else str(label).rstrip(":")


def label_sep(label: str) -> str:
    """Separator after a label: numeric labels (task numbers like "1", "2a") get a period;
    word labels ("Anchor task", "Exit ticket") get a colon. A label that already ends in a
    period gets no extra separator."""
    s = label.strip()
    if s.endswith("."):
        return ""
    return "." if re.fullmatch(r"\d+[a-z]?", s, re.IGNORECASE) else ":"


_CONTROL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff\ud800-\udfff]")


def strip_control(text: str) -> str:
    """XML 1.0이 금지하는 C0 제어문자·U+FFFE/U+FFFF·짝 없는 서러게이트를 지운다 —
    \\x0b(수동 줄바꿈)는 줄바꿈으로 살린다.
    교과서·한글 문서에서 복사한 텍스트에 섞여 들어와 HWPX XML을 깨뜨린다."""
    return _CONTROL.sub("", text.replace("\x0b", "\n"))


def normalize_text(text) -> str:
    """Format-agnostic text fixups applied before any inline-markdown parse."""
    t = strip_control("" if text is None else str(text))
    t = re.sub(r"(?<!_)_{3,9}(?!_)", "______", t)
    t = re.sub(r"\s+\|\s+", " · ", t)
    return t


# 기울임은 여는 * 앞과 닫는 * 뒤가 영숫자가 아닐 때만 — "P*Q", "2*3=6"의 *는 그대로 둔다.
_MD_TOKEN = re.compile(r"(\*\*.+?\*\*|(?<![A-Za-z0-9*])\*(?!\s).+?(?<!\s)\*(?![A-Za-z0-9*])|\n)")


def md_tokens(text) -> list:
    """Parse mini-markdown into format-neutral tokens.

    Returns a list of (text, attrs) where attrs is a dict with optional 'bold',
    'italic', 'break' keys. normalize_text() is applied first."""
    t = normalize_text(text)
    out = []
    for part in _MD_TOKEN.split(t):
        if not part:
            continue
        if part == "\n":
            out.append(("", {"break": True}))
        elif part.startswith("**") and part.endswith("**"):
            out.append((part[2:-2], {"bold": True}))
        elif part.startswith("*") and part.endswith("*"):
            out.append((part[1:-1], {"italic": True}))
        else:
            out.append((part, {}))
    return out


def coerce_rows(rows) -> list[list]:
    """Normalize model-emitted table rows. Each row must be a list of cells, but models
    sometimes emit a bare string ("Total: $5.99"), a dict ({"label": ..., "value": ...}),
    or null — coerce instead of crashing (renderer KeyError) or garbling (one cell per
    character); null becomes a blank write-in row."""
    if isinstance(rows, str):
        # The whole rows value drawn as one pipe string — restore rows and cells.
        rows = _parse_pipe_rows(rows.splitlines()) if "|" in rows else [[rows]]
    out: list[list] = []
    for r in rows or []:
        if isinstance(r, list):
            out.append(["" if c is None else c for c in r])
        elif isinstance(r, dict):
            out.append(["" if c is None else c for c in r.values()])
        elif r is None:
            out.append([])
        else:
            out.append([str(r)])
    return out


def coerce_headers(headers) -> list:
    """Normalize table headers. A bare string ("Item | Cost") is the pipe-joined header
    row a model meant — split it; a dict's values are its labels; any other non-list
    becomes a single header."""
    if isinstance(headers, list):
        return ["" if h is None else h for h in headers]
    if not headers:
        return []
    if isinstance(headers, dict):
        return list(headers.values())
    s = str(headers)
    if "|" in s:
        parsed = _parse_pipe_rows([s])
        return parsed[0] if parsed else []
    return [s]


SLOT_LABEL = re.compile(r"\(?(?:[①-⑳]|\d{1,2}[.)]|[가-하][.)])\)?|.*:")


def table_col_weights(headers: list, rows: list, ncols: int) -> tuple[list[float], bool]:
    """표의 열 너비 비율과, 질문 열과 답란 열이 섞인 표인지. 웹·한글 렌더러가 함께 쓴다.

    열별 최장 텍스트의 제곱근으로 나눈다 — 어휘 표(짧은 용어/긴 뜻)가 대략 30/70이 된다.
    답란은 글자 수로 재면 0이라 질문 열보다 좁아지므로(결함 V2/F12) 따로 정한다:
      - 빈 답란 열: 최대 서술 폭
      - 보기가 일부 든 열: 가장 넓은 질문 열보다 좁지 않게
      - 머리글이 질문이고 칸에 번호나 이름표('①', '자료 가:')만 있는 열: 학생이 쓰는 칸
      - 전부 답란인 표: 머리글 길이에 비례해 짧은 식별 열(모둠 등)이 좁게"""
    head = [str(headers[i]) if i < len(headers) else "" for i in range(ncols)]
    cells = [[str(r[i]).strip().strip("_ ") if i < len(r) else "" for r in rows]
             for i in range(ncols)]
    blank, part, weights = [], [], []
    for h, col in zip(head, cells):
        asks = h.strip().endswith(("?", "?)"))
        blank.append(bool(col) and all(not v or (asks and SLOT_LABEL.fullmatch(v))
                                       for v in col))
        part.append(any(not v for v in col))
    prompt = [not b and not p for b, p in zip(blank, part)]
    if rows and all(blank):
        return [float(max(len(h), 2)) for h in head], False
    for i in range(ncols):
        longest = max([len(head[i])] + [len(str(r[i])) for r in rows if i < len(r)])
        weights.append(math.sqrt(60 if blank[i] else min(max(longest, 6), 60)))
    widest = max((w for w, p in zip(weights, prompt) if p), default=0.0)
    weights = [w if p else max(w, widest) for w, p in zip(weights, prompt)]
    return weights, any(prompt) and not all(prompt)


def table_row_height(blk: dict, theme: Theme, *, full_blank: bool) -> float:
    """Minimum height (pt) for a table row containing empty writing-space cells.
    An explicit empty_row_height_pt / row_height_pt wins (floored at the 40pt
    writable minimum the deterministic checks enforce) — a sort grid whose cells
    take an X is deliberately shorter than a sentence row, and flooring it to
    the grade band printed near-blank pages of grid. The band sizes rows only
    when the model didn't say."""
    try:
        explicit = float(blk.get("empty_row_height_pt")
                         or blk.get("row_height_pt") or 0)
    except (TypeError, ValueError):
        explicit = 0.0
    band = theme.answer_row
    if theme.student_doc:
        if explicit:
            return max(explicit, 40.0)
        return band if full_blank else 0.45 * band
    return explicit or 36.0


def _str_list(v) -> list[str]:
    """목록 자리에 문자열 하나가 와도 글자 단위로 쪼개지 않는다."""
    if isinstance(v, (list, tuple)):
        return [str(x) for x in v if x is not None]
    return [str(v)]


def load_source(path) -> dict:
    """입력 JSON을 읽는다. BOM이 있어도 받고, 인코딩·문법 오류는 위치가 담긴 한 줄
    ValueError로 바꾼다(원시 traceback 대신 'error: …'로 보고되게)."""
    import json
    from pathlib import Path as _Path
    try:
        text = _Path(path).read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise ValueError(f"{path}: UTF-8로 저장된 파일이 아님 — UTF-8로 다시 저장할 것") from None
    try:
        data = json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"{path}: JSON 문법 오류 — {e.lineno}행 {e.colno}열: {e.msg}") from None
    if not isinstance(data, dict):
        raise ValueError(f"{path}: 최상위 값은 객체여야 함 (받은 값: {type(data).__name__})")
    return data


def utf8_stdio() -> None:
    """Windows 콘솔·파이프(cp949)에서도 한국어 메시지가 깨지거나, 다 쓴 뒤 print에서
    UnicodeEncodeError로 실패 처리되지 않게 표준 출력을 UTF-8로 고정한다."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def preamble_blocks(data: dict) -> list[dict]:
    """Top-level standard / prerequisite / practices blocks rendered between the header
    and the first section. Shared by both formats so the preamble can never drift."""
    blocks: list[dict] = []
    if data.get("standard_text"):
        code = str(data.get("standard_code", "")).strip()
        blocks.append({"type": "callout", "kind": "special",
                       "label": f"성취기준 {code}".strip(),
                       "text": data["standard_text"]})
    if data.get("prerequisite_standard"):
        blocks.append({"type": "labeled", "label": "선수 학습",
                       "text": data["prerequisite_standard"]})
    if data.get("smps"):
        blocks.append({"type": "labeled", "label": "수학적 실천",
                       "text": "; ".join(_str_list(data["smps"]))})
    return blocks


def build_header(data: dict) -> dict:
    """Format-agnostic header fields: eyebrow, title, meta string, optional name_line."""
    meta = meta_text(data.get("meta"))
    if not meta:
        bits = [data.get("standard_code"), data.get("grade"), data.get("duration"),
                data.get("curriculum")]
        if data.get("materials"):
            bits.append("준비물: " + ", ".join(_str_list(data["materials"])))
        meta = " · ".join(str(b) for b in bits if b)
    name_line = ""
    if meta and data.get("audience") == "student" and re.search(r"name\s*:|이름\s*:", meta, re.I):
        name_line, meta = meta, ""
    return {"eyebrow": data.get("eyebrow", ""), "title": data.get("title", "수업안"),
            "meta": meta, "name_line": name_line}
