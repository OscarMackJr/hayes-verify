# Phase 46: Closing Gate -- Review Packet & Blocking Ruling - Pattern Map

**Mapped:** 2026-11-01
**Files analyzed:** 10 (4 new `tests/` modules, 2 manifest edits, 3 planning documents, 1 ledger)
**Analogs found:** 9 / 10 (the multi-select grammar inside `v6_closing_gate.py` is new surface)

All line numbers are from the tree at HEAD `bca4e8f8c2`. The Phase 38 and 39 files are pinned: import from them, never edit them.
Packet quote slicing must use markers, not these line numbers.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/v6_closing_gate.py` | gate helper (items, pinned text, grammar, renderer) | transform / file-I/O | `tests/demo3_run_request_gate.py` | exact (single-select part); multi-select layer has NO analog |
| `tests/v6_closing_packet.py` | packet renderer + figure checks | transform / file-I/O | `tests/demo3_run_request_packet.py` | exact (quote machinery); FIG-line sweep is new |
| `tests/test_v6_closing_gate.py` | test | request-response (in-memory records) | `tests/test_demo3_run_request_gate.py` | exact |
| `tests/test_v6_closing_packet.py` | test | file-I/O | `tests/test_demo3_run_request_packet.py` | exact |
| `tests/suite_shards.json` (+rows) | config | batch | commit `894ff8cf0d` | exact |
| `tests/suite_estimates.json` (+rows) | config | batch | commit `894ff8cf0d` | exact |
| `46-REVIEW-PACKET.md` | planning doc (rendered by code) | transform | `38-REVIEW-PACKET.md` | exact |
| `46-CHECKPOINT-CLOSING-GATE.md` | planning doc (skeleton, then ruled form) | file-I/O | `38-CHECKPOINT-RUN-REQUEST-GATE.md` | exact |
| `46-RED-OBSERVATIONS.md` | ledger | file-I/O | Phase 38 plan 38-10 Task 1 ledger (see 46-RESEARCH.md "How each prior gate ordered the work") | role-match |
| `gate_problems()` predicate (R46-02) | gate predicate | request-response | `record_problems` / `checkpoint_state` in `demo3_run_request_gate.py` | partial: new predicate |

## Import conventions (all four modules)

`tests/` is on `sys.path` (pytest rootdir style); sibling helpers are imported by bare name. Copy this header shape from `tests/demo3_run_request_gate.py:17-33`:

```python
from __future__ import annotations

import datetime, hashlib, json, re
from pathlib import Path
from typing import Final

import demo3_design_gate as g34
import demo3_run_request_builder as builder
import demo3_run_request_gate as g38          # import, never copy: encode_notes etc.

from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    RULING_SECTION_HEADING_PATTERN,
)
```

Test-file header (`tests/test_demo3_run_request_gate.py:12-27`): `import demo3_run_request_builder as builder`, `import demo3_run_request_gate as g`, `import demo3_run_request_imports as imports`, `import pytest`, `from hayes_verify import demo1a_git_reader as reader`.
Packet test additionally uses `hygiene` (`tests/demo3_fixture_run_hygiene.py`) and `confinement` (`tests/test_demo2_layer_confinement.py`) -- see the packet test header for the exact aliases.

Names to import rather than redefine (verified at these locations):

| Name | Defined at | Notes |
|---|---|---|
| `PREFERENCE_RE`, `AGENT_CONCLUSION_PATTERN` | `tests/demo3_design_gate.py:238-253`; re-exported `demo3_run_request_gate.py:226-227` | `PREFERENCE_RE = re.compile(r"(?i)recommend\|prefer(?!ence\.)\|suggest\|advis")`; the conclusion pattern also bars `\bshould\b` and `(is\|are) ... (met\|satisfied\|accepted\|acceptable\|accounted for\|traceable)` |
| `AUTHORIZING_TERMS` (11), `authorizing_text_problems(text)`, `approval_text_problems(text, claude_text)`, `APPROVAL_RE` | `tests/demo3_run_request_builder.py:123-135`, `:656-675` | case-folded substring scan, returns `["term present: <term>"]` |
| `BARE_WORD`, `DISCOVERY_TOKENS` | `tests/test_demo2_layer_confinement.py:55-62` | tokens built from fragments so no file holds a whole token; do the same for any literal you need |
| `hygiene_problems(paths)`, `SYNTHETIC_PREFIX` | `tests/demo3_fixture_run_hygiene.py:12-24` | takes file paths (write the scannable text to `tmp_path` first) |
| `encode_notes`, `decode_notes`, `NotesNotRepresentableError`, `NOTES_ENCODING`, `NOT_REPRESENTABLE`, `NOT_RULING_NOW`, `OTHER_LABEL`, `SECTION`, `EM_DASH`, `write_lf` | `demo3_run_request_gate.py:46-49, 354-425, 813` | importing this module is safe (builds `QUESTIONS` from the committed request JSON, nothing network-capable) |
| `NOT_YET_RULED_SENTINEL`, `RULING_SECTION_HEADING_PATTERN` | `hayes_verify.demo1a_profile_consumption_gate` | |

## Pattern Assignments

### `tests/v6_closing_gate.py` (gate helper, transform)

**Analog:** `tests/demo3_run_request_gate.py` (1105 lines). Mirror its names so the Phase 38 tests transplant almost line for line. The Phase 46 module is a NEW module, not an edit.

**Constants block to mirror** (`:35-74`):

```python
REPO_ROOT: Final[Path] = builder.REPO_ROOT
_PHASE_NAME: Final[str] = "46-closing-gate-review-packet-blocking-ruling"
PHASE_DIR: Final[Path] = REPO_ROOT / ".planning" / "phases" / _PHASE_NAME
PACKET_PATH: Final[Path] = PHASE_DIR / "46-REVIEW-PACKET.md"
CHECKPOINT_PATH: Final[Path] = PHASE_DIR / "46-CHECKPOINT-CLOSING-GATE.md"
PACKET_RELATIVE_PATH / CHECKPOINT_RELATIVE_PATH  # f".planning/phases/{_PHASE_NAME}/..." strings
ITEM_IDS: Final[tuple[str, ...]] = (...)      # NEXT, NEXT_NONE, ACCEPT, <9 debt ids>, DEBT_ALL
ASK_CALLS: Final[tuple[tuple[str, ...], ...]] = (...)   # each call <= 4 items; flattened == ITEM_IDS
ITEM_HEADERS / ITEM_TITLES / OFFERED_OPTIONS / LABEL_TO_VALUE / OPTION_DESCRIPTIONS / QUESTIONS
```

Item set per rulings: NEXT (4-option multi-select), NEXT_NONE ("None now -- close v6.0 only" / "Not ruling now", R46-01), ACCEPT (4 options, D46-02), the 9 debt items (R46-03: let stand / fix in the next milestone / "Not ruling now"), DEBT_ALL. About 13 items across 4 calls (R46-03 says "about 12-13 questions across 4 calls"). Unlike Phase 38 there is no request JSON to build questions from, so `QUESTIONS` is a literal dict (still pinned by digest).

**Value mapping** (`:120-158`): `NOT_RULED = "NOT_RULED"`, `FREE_TEXT_RECORDED`; `OFFERED_OPTIONS[item][-1]` is always `NOT_RULING_NOW`; `LABEL_TO_VALUE[item][NOT_RULING_NOW] = NOT_RULED`. Debt items copy the `CARRIED_*` shape: `{"Let stand": "LET_STAND", NOT_RULING_NOW: NOT_RULED}` plus a "fix in the next milestone" label.

**Record grammar regexes to reuse by copy** (`:432-457`; underscore names, so copy not import):

```python
_OPTION_LINE_RE = re.compile(r'^\*\*Option selected \(verbatim\):\*\* "(.+)"$', re.MULTILINE)
_NOTES_LINE_RE = re.compile(
    r'^\*\*Free-text notes \(verbatim\):\*\* ("(?:[^"\\]|\\.)*"|none|NOT REPRESENTABLE)$',
    re.MULTILINE,
)
_PROVENANCE_LINE_RE = re.compile(r"^\*\*Provenance:\*\* .*AskUserQuestion.*$", re.MULTILINE)
_QUESTION_LINE_RE = re.compile(r"^\*\*Question as asked:\*\* (.*)$")
_OPTIONS_LINE_RE = re.compile(r"^\*\*Options offered, in order:\*\* (.*)$")
_NOTES_LABEL = "**Free-text notes (verbatim):** "
_RULING_LINE_PREFIXES = ("**Option selected (verbatim):**", "**Free-text notes (verbatim):**", "**Provenance:**")
```

**Heading and block machinery to copy** (`:473-560`): `_expected_options_line`, `_normalise`, `_heading_line(item)` = `f"## {item} {EM_DASH} {ITEM_TITLES[item]}"` (whole-line match), `_heading_starts`, `_heading_problem`, `_item_blocks`, `_ruling_body`, `_item_bodies`, `checkpoint_header`, `agent_authored_checkpoint_text`.

**Kind reading** (`:464-470`, `selection_kind` at `:660`): seven kinds `NOT_ASKED`, `ASKED_UNANSWERED`, `OFFERED_OPTION`, `NOT_RULING_NOW`, `OTHER_FREE_TEXT`, `OTHER_NOT_RULED`, `OTHER_NOT_REPRESENTABLE`. Typed text is never mapped to an option. Add `CONTRADICTORY` only for the NEXT/NEXT_NONE pair (see multi-select section).

**State** (`:796-810`):

```python
def checkpoint_state(text: str) -> str:
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    if any(_heading_problem(lines, item) is not None for item in ITEM_IDS):
        return MALFORMED
    unruled = all(... bodies.get(item, "").strip() == NOT_YET_RULED_SENTINEL for item in ITEM_IDS) \
        and not _misplaced_ruling_problems(lines)
    return "NOT_PERFORMED" if unruled else "PERFORMED"
```

**Renderer** (`apply_answers`, `:881-933`). Signature to mirror exactly:

```python
def apply_answers(
    text: str,
    answers: dict[str, tuple[str, str | None]],     # item -> (label, typed-or-None)
    *,
    asked_on: str,                                   # YYYY-MM-DD, _check_date refuses others
    not_representable: frozenset[str] = frozenset(),
) -> str:
```

It is pure and raises `AnswerRefusedError` before changing anything. The refusals to keep: unknown item, duplicate/missing heading, already ruled (`_is_unruled(body)`), no question or options line to fill, label neither offered nor `Other`, text beside an offered label, `Other` without text, and typed text routed through `encode_notes` (`_notes_line_for`, `:854-878`):

```python
if label == OTHER_LABEL:
    if flagged: ...            # NOT_REPRESENTABLE only when encode_notes really refuses
    if typed is None or not typed.strip(): raise AnswerRefusedError(f"{item}: Other without text")
    return f'"{encode_notes(typed)}"'
...
if typed is not None: raise AnswerRefusedError(f"{item}: text beside the offered label {label!r}")
return "none"
```

The ruled body (`_ruled_body`, `:827-837`) is exactly three lines; the provenance sentence is `"**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on {asked_on}; not relayed through any subagent."` (must match `_PROVENANCE_LINE_RE`).

**Skeleton and record check** (`:940-1091`):

```python
def render_checkpoint_skeleton() -> str:           # header, then per item:
    lines += [_heading_line(item), "", f"**Presented in:** 46-REVIEW-PACKET.md {SECTION} {item}", "",
              f"**Question as asked:** {_NOT_YET_ASKED}", "",
              f"**Options offered, in order:** {_NOT_YET_ASKED}", "",
              "### Developer Ruling", "", NOT_YET_RULED_SENTINEL, ""]

def record_problems(text: str) -> list[str]:        # holds over skeleton AND any ruled form
    # CR present -> problem; header != skeleton header -> problem; MALFORMED -> MALFORMED_PROBLEM;
    # asked_item_problems(text); each item with no selection must equal its skeleton block
```

`HEADER_STATEMENTS` (`:940-973`) is the pinned-header tuple; rewrite for Phase 46 but keep the sentences about "Only the orchestrator writes a ruling field", "Committed alone", "Never auto-approvable", "An executor that reaches the checkpoint task halts and returns", and the `BACKSLASH_ESCAPED_V1` statement. Replace the Phase 38 "No answer starts a run, edits CLAUDE.md, changes the transport allowlist or sends the W1 request" sentence with the SGATE-02 wording (no answer starts a run, edits CLAUDE.md, changes the transport allowlist). Hash files with the LF-normalising `_file_sha256` (`:976-978`, D39-05).
`write_skeleton(path)` (`:1098`) refuses to overwrite a ruling (`RulingPresentError`); copy it.

**New: `gate_problems()` predicate (R46-02 "Predicate").** There is no analog. Shape it as a pure function over text:
- returns a non-empty list on the unanswered skeleton, e.g. one entry per unruled item;
- returns `[]` only for an answered record whose provenance lines are present.
A named test asserts both in memory (skeleton -> non-empty; answered in-memory form -> `[]`). The committed suite stays green while the on-disk record is skeleton or partly answered, so no committed test calls `gate_problems(on_disk_text) == []`. The on-disk assertions are `record_problems(disk) == []` and `checkpoint_state(disk) in {"NOT_PERFORMED", "PERFORMED"}`.

**New: multi-select layer (NO ANALOG).** Every gate module pins one `**Option selected (verbatim):** "<label>"` line. The only multi-select precedents are unparsed prose: `**Selections (verbatim):** ...` (`43-RULINGS-REVIEW.md` R43-21) and `**Selected:** "A", "B"` (`45-RULINGS-EXECUTE.md` R45-06). 46-RESEARCH.md "Pattern 3" recommends an additive grammar that leaves single-select lines byte-identical for every other item:

```
**Options selected (verbatim):** "label one"; "label two"
**Free-text notes (verbatim):** none
**Provenance:** ...(same line as Phase 38)
```

Plan it as separate functions applied to NEXT only (e.g. `apply_multi_answer`, `parse_multi_selection`), with its own tests: parse then re-render is the identity; every label is offered; no duplicates; empty selection refused. Reuse `_notes_line_for`, `encode_notes` and `_ruled_body`'s provenance sentence. Contradiction handling (`NEXT_NONE` = "None now" alongside any NEXT step, R46-01): record verbatim, count NOT_RULED, never infer. Rehearsal rows are listed in the test section below.

---

### `tests/v6_closing_packet.py` (packet renderer, transform / file-I/O)

**Analog:** `tests/demo3_run_request_packet.py` (726 lines).

**Quote machinery to copy verbatim** (`:90-137`, `:172-304`):

```python
class QuoteMarkerError(ValueError): ...
def _matching(lines, marker, first=0): return [i for i in range(first, len(lines)) if lines[i].startswith(marker)]
def slice_quote(source_text: str, start: str, end: str | None) -> str:
    # start marker must occur exactly once; end marker (if given) exactly once and after start;
    # trailing blank lines dropped; raises QuoteMarkerError otherwise
QUOTE_BEGIN_RE = re.compile(r"^\*\*Quoted verbatim from (.+) \(quote ([A-Za-z0-9_-]+)\):\*\*$")
QUOTE_END_RE = re.compile(r"^\*\*End of quote ([A-Za-z0-9_-]+)\.\*\*$")
def quote_lines(quote_id, relative_path, text) -> list[str]   # "> " prefix, ">" for empty
def unquote(block_lines) / find_quote_blocks(text) / _strip_quote_blocks(text, *, keep_markers)
def scannable_text(text)       # quote bodies removed, marker lines kept: the agent-authored text
def text_without_quotes(text)  # markers removed too
def packet_section(text, heading)
```

Refuse a CR in any source (`quote_block`, `:120-126`: `if b"\r" in raw: raise QuoteMarkerError(...)`). Phase 46 quotes come from `git show <commit>:<path>` (CLAUDE.md per D46-09, `45-RULINGS-EXECUTE.md` at `1fd7dc40a7`); do the byte read through a `subprocess` `git show`, then run the same CR refusal and `slice_quote`.

**Opening and statements** (`:144-146`): `TITLE`, `PACKET_OPENING = "Prepared by an agent. It rules on nothing."`, then fixed statements added right after (Phase 38 used `builder.NO_RUN_STATEMENT` etc. at `render_review_packet:655-660`). Phase 46 should define its own no-run / no-CLAUDE-edit / no-allowlist-change statements. Each must pass `authorizing_text_problems`; avoid "is approved", "is permitted", "may start".

**Render skeleton** (`:651-668`):

```python
def render_review_packet(*, repository_root: Path) -> str:
    out = _Out()
    out.add(TITLE); out.add(PACKET_OPENING); out.add(<statements>)
    <section functions>(out, repository_root, ...)
    return out.text()           # LF-joined, one trailing LF
```

`_Out`, `_cell`, `_row`, `_table` are at `:389-422`. Section headings are module constants (`HEADING_* = "## ..."`, `:197-209`) and each is checked by the packet test.

**Figure check pattern** (`figure_problems`, `:671-721`): re-reads the sources with `json.loads` (not the renderer) and requires exact lines `- name: value`, each table row, each sha256 line; each problem names the failing field. Phase 46 adds the D46-10 `FIG` line (46-RESEARCH.md "Pattern 2"): `- FIG <id>: <value> | source: <path>@<commit> | locate: ... | command: ...`, plus an unmeasured-number sweep. This FIG line and the sweep are new (no analog); keep `figure_problems` signature `(packet_text, *, repository_root) -> list[str]`.
Counts the packet can derive by importing `src` constants (46-RESEARCH.md table): `len(run_service_lifecycle.STATES)` = 9; `run_service_terminal.BLOCKED_CODES/FAILED_CODES/STOP_CODES` = 6/5/11; `VALIDATOR_FINDING_CODES` 6; `SEAL_FINDING_CODES` 13; `run_service_entry.REPLAY_FINDING_CODES` 13; `APPLICABILITY_FILE_CODES` 3; `run_service_request.REFUSAL_CODES` 21. Re-derive in the test through an independent route.

**Writer** (`:724-726`): `g.write_lf(g.PACKET_PATH, render_review_packet(repository_root=REPO_ROOT))`.

---

### `tests/test_v6_closing_gate.py` (test)

**Analog:** `tests/test_demo3_run_request_gate.py` (955 lines). Copy these tests, adapting item lists.

**Pinned-text sweep** (`:307-344`): per item assert `len(header) <= 12`, `2 <= len(labels) <= 4`, `labels[-1] == "Not ruling now"`, unique labels, descriptions cover labels, no `"(Recommended)"`, then for every question/label/description:

```python
assert g.PREFERENCE_RE.search(text) is None, text
assert g.AGENT_CONCLUSION_PATTERN.search(text) is None, text
assert builder.authorizing_text_problems(text) == [], text
```

with a planted control (`builder.authorizing_text_problems(OLD_OWNER_SENTENCE) == ["term present: approval is given"]`) and a `QUESTIONS_DIGEST` sha256 of `json.dumps([...], sort_keys=True, separators=(",", ":"))`. The digest constant is measured after the wording passes the sweeps (gate-plan trap 1). NEXT has four labels plus "Not ruling now" would make five, so NEXT's four steps carry no extra `Not ruling now` label; NEXT_NONE carries it (R46-01). The "last label is Not ruling now" assertion is therefore an exception for NEXT; pin that exception explicitly rather than weakening the loop.

**Label-promise rule** (`:385-421`): copy `LABEL_PROMISE_WORDS = ("other","type","edit","specify","enter","write","adopt with edits")` and `_promise_problems`, with `test_label_promise_rule_is_load_bearing`.

**Load-bearing leg shape** (`:415-433`; CLAUDE.md and memory require disarm and restore in memory, never on disk):

```python
monkeypatch.setattr(sys.modules[__name__], "LABEL_PROMISE_WORDS", ())   # disarm
assert _promise_problems(planted) == []
monkeypatch.undo()                                                       # restore
assert _promise_problems(planted) == ["SCOPE: Adopt with edits"]
```

Do not use `with ... as monkeypatch:` (a v4.1 consumption-record sweep refuses that form in any test file).

**Record tests to transplant** (`:479-480, 535-933`): `_applied(item, label, typed=None)` helper; notes round trip and escape; `test_unrepresentable_text_is_refused_never_edited`; free-text-never-maps-to-option; `test_apply_answers_refuses_what_was_not_given`; ruled-item-never-overwritten (load-bearing); `NOT REPRESENTABLE` stays not ruled; asked-item checks fire on altered question/unoffered selection; ruling line outside body reported; checkpoint is skeleton or ruled form; `checkpoint_state` NOT_PERFORMED until a ruling exists; damaged record reads MALFORMED (`_damaged_forms`, `:911-925`); skeleton writer refuses to overwrite a ruling (`tmp_path`); gate module imports no network-capable module (uses `demo3_run_request_imports.import_problems` with `strict=False`, `:863-877`).

**Rehearsal over answered in-memory forms (D46-12, Phase 39 lesson).** Model: `_ruled_forms()` at `test_demo3_run_request_gate.py:800-816`, then `test_every_committed_record_check_holds_over_a_ruled_variant` (`:819-830`) asserting `record_problems(form) == []` and `checkpoint_header(form) == checkpoint_header(skeleton)` for each:

```python
forms = {
  "all accept": ..., "all decline": ..., "partial (one item)": ...,
  "Other with free text (incl. quote/backslash/newline)": ...,
  "Other not representable": ... not_representable=frozenset({"X"}),
  # multi-select rows (new): single, several, all four, none+one (contradictory), Other-with-text, nothing selected
}
```

Build every planted case from an in-memory unruled form (`g.render_checkpoint_skeleton()`), never from the on-disk record (Phase 39 fix `550500a924`: 19 of 40 failed once answered because tests read the disk). The disk-judging tests must accept either skeleton or ruled state.

**Phase 39 analog for the Other-with-follow-up leg only:** `tests/test_demo3_debt_checkpoint.py:675-745`.

```python
def record_answer(text, group, asked_on, *, label=None, typed=None) -> str:
    if (label is None) == (typed is None): raise ValueError("give exactly one of label and typed")
    if label is not None and label not in OFFERED_LABELS: raise ValueError(...)
    ...
    answered = rederived(with_answer(text, group, selection, note, asked_on))
    # re-parse; require after == before with only this block changed; checkpoint_problems(answered) == []
    return answered

def add_follow_up(text, parent, rows, question) -> str:
    # pure; appends an unruled "## {parent}-F{n} -- follow-up" block; raises ValueError on
    # structural/wording problems (steering word, rows outside parent)
```

That recorder is in a 2751-line TEST module (not cleanly importable) with a different grammar (`**Asked:**`, fenced follow-ups). Use it as a model only. Note `unruled_form` (`:604-633`) and `SKELETON_SHA256` (`:643`, `skeleton_problems` `:646`) show the technique of hashing the skeleton form so a ruled record can still be checked against it; adopt if the planner wants a pinned skeleton digest.

**SC3 tests (D46-08).** Bind to the freeze commit K, not a moving HEAD (46-RESEARCH.md Pitfall 5):
- `git diff --quiet ba327723bc <K> -- CLAUDE.md` exits 0; `sha256(git show <K>:CLAUDE.md)` begins `615e609a...` (full digest to be measured, 9477 bytes).
- Transport allowlist: cite and run `tests/test_run_service_retained_gates.py:266` `test_the_transport_is_byte_unchanged` and `tests/test_demo3_run_request_endpoints.py:158` `test_the_transport_digest_is_bound`; sha256 of `src/hayes_verify/demo1b_github_transport.py` = `47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0`.
- A test that no `LABEL_TO_VALUE` value maps to a run, CLAUDE.md edit or allowlist change.
- Use the repo's git helper `hayes_verify.demo1a_git_reader` (`resolve_head_commit`, `is_ancestor`, `read_commit`, `diff_tree_blobs`, as used at `test_demo3_run_request_gate.py:377-382`) or `subprocess` git with `./.venv/Scripts/python.exe`-independent argument lists. Never read the working-tree `CLAUDE.md`.

---

### `tests/test_v6_closing_packet.py` (test)

**Analog:** `tests/test_demo3_run_request_packet.py` (522 lines).

- Whole-packet equality: `test_review_packet_is_the_renderers_output` (`:187`) compares committed bytes with `p.render_review_packet(repository_root=ROOT)`.
- Figures: `test_the_packet_carries_the_phase_37_figures_unchanged` (`:320`) plants a drift per field and requires `figure_problems` to name it. Copy the planted-drift approach for FIG lines.
- Wording sweep (`:483-500`), copy as is:

```python
scanned = p.scannable_text(_committed())
target = tmp_path / "scanned.txt"
target.write_bytes(scanned.encode("utf-8"))
assert hygiene.hygiene_problems([target]) == []
assert confinement.BARE_WORD.search(scanned) is None
assert not any(token in scanned for token in confinement.DISCOVERY_TOKENS)
assert hygiene.SYNTHETIC_PREFIX not in scanned
needles = (confinement.DISCOVERY_TOKENS[0], "sup" + "ported", "KNOWN_" + "TRUE", "SYNTHETIC" + "_ONLY_x")
for number, needle in enumerate(needles):
    planted = tmp_path / f"planted_{number}.txt"
    planted.write_bytes((scanned + "\n" + needle + "\n").encode("utf-8"))
    assert hygiene.hygiene_problems([planted]) != [], needle
```

Add `AUTHORIZING_TERMS`, `AGENT_CONCLUSION_PATTERN`, `PREFERENCE_RE`, `approval_text_problems(scanned, claude_text)` over `scannable_text` with a planted leg for each (D46-10). CLAUDE.md quoted text contains "Permitted, exactly once" and the v4.1 approval sentence; they may appear only inside quote blocks. Quoted rulings contain "(Recommended)"; also only inside quote blocks.
- Carried-by-id-only test (`:503-522`) is the model for the debt section: ids listed, source titles absent from scannable text, planted title makes hygiene fail.

---

### `tests/suite_shards.json` and `tests/suite_estimates.json` (config, batch)

**Analog:** commit `894ff8cf0d` (`feat(45-02)`). Its diffs:

`tests/suite_shards.json` (`@@ -306,6 +306,9 @@`, shard-6 `files` array, alphabetical, `+3` lines):

```json
        "tests/test_run_service_resume.py",
+        "tests/test_run_service_retained.py",
+        "tests/test_run_service_retained_closure.py",
+        "tests/test_run_service_retained_refusals.py",
        "tests/test_run_service_single_use.py",
```

`tests/suite_estimates.json` (`entries` array, alphabetical by `path`, one object per file, `summary_line` taken from that file's own single-file run):

```json
+    {
+      "path": "tests/test_run_service_retained.py",
+      "seconds": 48.13,
+      "summary_line": "9 passed in 48.13s"
+    },
```

Rule: add each new `tests/test_v6_closing_*.py` to the lightest shard (lowest recorded `seconds` that has room; lowest index on a tie). At HEAD the recorded seconds are shard-1 2992.53, -2 3296.49, -3 3074.73, -4 3586.83, -5 3241.42, -6 2923.06, so shard-6 is the lightest. Insert the path in sorted position (`tests/test_v6_closing_gate.py`, `tests/test_v6_closing_packet.py` sort after `tests/test_suite_shard_six_measurement.py`; confirm against the neighbouring entries when editing). The 894ff8cf0d diff did not touch `collected` or `seconds` in the shard objects, and neither should Phase 46 (D46-13: SHARD-05 record stands; the packet states the gate files postdate it). Estimates need the single-file run's real summary line, so the entries are written after a targeted run of each new file. The helper modules `tests/v6_*.py` have no `test_` prefix and need no row. The enforcing tests are `tests/test_suite_shard_partition.py:338` `test_every_test_file_is_assigned_to_exactly_one_shard` and the estimates completeness check.

---

### `46-CHECKPOINT-CLOSING-GATE.md` (skeleton, then ruled form)

**Analog:** `38-CHECKPOINT-RUN-REQUEST-GATE.md`, produced by `render_checkpoint_skeleton()` and `write_skeleton()`; never hand-typed. The ruled form is produced only by the orchestrator through `apply_answers` (answers JSON in the scratchpad via the Write tool, script calls `apply_answers`, requires `record_problems(new) == []`, prints `decoded_notes` for comparison, `write_lf`). Sequence copied from 38-10 (46-RESEARCH.md): K-to-R proof, commit R alone with an explicit path, only then tracking by hand. Per CLAUDE.md § Human checkpoints no agent writes a ruling.

### `46-RED-OBSERVATIONS.md` (ledger)

Only commit allowed between K and R (Phase 38 plan 38-10 Task 1). Records preconditions: `git diff --quiet -- <reviewed pathspec>`, tracking last-touch vs K, targeted pytest summary line, no ruling record exists. Because the repo's tdd-red-evidence gate cannot parse pytest, record the real pytest output and do not synthesize TAP.

## Shared Patterns

### No-ruling / neutrality sweeps
**Source:** constants in the import table above.
**Apply to:** every pinned question, label and description; the agent-authored packet text (`scannable_text`); the checkpoint header (`agent_authored_checkpoint_text`).
Planted-violation leg for each sweep, disarmed and restored in memory (`monkeypatch.setattr(...)` then `monkeypatch.undo()`).

### LF-only writes
**Source:** `demo3_run_request_gate.py:813-815`
```python
def write_lf(path: Path, text: str) -> None:
    path.write_bytes(text.encode("utf-8"))
```
Apply to the packet, skeleton and ruled record. `record_problems` flags any `"\r"`.

### Typed-answer encoding (BACKSLASH_ESCAPED_V1)
**Source:** `demo3_run_request_gate.py:378-425`. Import `encode_notes`/`decode_notes`; do not write a second escaper (CR38R2-C1: non-ASCII edge whitespace must be refused at record time).

### File hashing
**Source:** `demo3_run_request_gate.py:976-978` -- hash with `.replace(b"\r\n", b"\n")` (D39-05).

### Network-capable import closure
**Source:** `test_demo3_run_request_gate.py:863-877`, `tests/test_demo3_debt_closure_allowlist.py`. Stay on stdlib; `subprocess` for `git` is the only process-capable import and the gate module should say why.

### Environment / line length
Python as `./.venv/Scripts/python.exe`; lint only the files edited (`ruff check <file>`); lines <= 100 columns, and run `tests/test_lint_line_length_regression.py` after lint (the E501 carve-out set is pinned). Do not touch `.gitignore`, `CLAUDE.md`, `tests/demo3_run_request_draft.py`, or any Phase 38/39 file.

## No Analog Found

| File / part | Role | Data Flow | Reason |
|---|---|---|---|
| Multi-select record grammar (`**Options selected (verbatim):** "a"; "b"`) and its parser/renderer, inside `v6_closing_gate.py` | grammar | transform | No gate module has handled a multi-select; prior multi-selects are unparsed prose in R43-21 / R45-06 |
| NEXT / NEXT_NONE contradiction rule | validation | transform | New (R46-01); recorded verbatim, counted NOT_RULED |
| `gate_problems()` predicate (R46-02) | predicate | request-response | Prior gates only report `NOT_PERFORMED`; none returns problems on the skeleton |
| FIG lines and the unmeasured-number sweep | validation | transform | New (D46-10); `figure_problems` is the closest shape |
| SC3 K-bound CLAUDE.md test | test | request-response | New; closest is the transport digest pins named above |

## Metadata

**Analog search scope:** `tests/demo3_run_request_{gate,packet}.py`, `tests/test_demo3_run_request_{gate,packet}.py`, `tests/test_demo3_debt_checkpoint.py`, `tests/demo3_run_request_builder.py`, `tests/demo3_design_gate.py`, `tests/test_demo2_layer_confinement.py`, `tests/demo3_fixture_run_hygiene.py`, `tests/suite_shards.json`, `tests/suite_estimates.json`, commit `894ff8cf0d`.
**Files scanned:** 14
**Pattern extraction date:** 2026-11-01
