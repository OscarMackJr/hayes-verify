# Phase 38: Closing Gate -- Run Request & Blocking Ruling - Pattern Map

**Mapped:** 2026-10-11
**Files analyzed:** 17 new/modified (13 new tests-side or record files, 1 edited, 3 data/manifest edits counted below)
**Analogs found:** 17 / 17 (two with a documented gap: the free-text grammar and the AST allowlist reader have no code analog, only RESEARCH.md prototypes)

Everything is tests-side or a `docs/demo3/` record. No `src/hayes_verify` file is added (SEC-23-01, D35-15 sweep).
Cite functions and constants by name; line numbers were read at HEAD `54680dd1cd` and drift if a file is edited.
Python is `./.venv/Scripts/python.exe` only. Do not edit any analog file named below except `tests/demo3_fixture_run_comparison_builder.py` and `tests/suite_shards.json`.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `tests/demo3_fixture_run_comparison_builder.py` (EDIT, D38-04) | utility (rule) | transform | itself, `observed_reason` lines 162-179 | exact (in-place fix) |
| `tests/test_demo3_live_reachable_rule.py` (new) | test | transform | `tests/test_demo3_fixture_run_comparison.py` `test_the_reason_rule_is_one_function` (254-298) + `_result` (162-166) | exact |
| `tests/demo3_run_request_builder.py` (new) | builder/utility | transform + file-I/O | `tests/demo3_w1_builder.py` | exact |
| `docs/demo3/RUN_AUTHORIZATION_REQUEST.json` / `.schema.json` / `.md` (new) | record | file-I/O (built by code) | `docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.{json,schema.json,md}` | exact |
| `tests/test_demo3_run_request.py` (new) | test | request-response (fidelity/rebuild) | `tests/test_demo3_w1_request.py` | exact |
| `tests/demo3_run_request_gate.py` (new) | builder (packet, draft, skeleton, parser) | transform | `tests/demo3_criteria_gate.py` (Phase 36, hardened) | exact (copy parser lines 1314-1615) |
| `tests/test_demo3_run_request_gate.py` (new) | test | request-response | `tests/test_demo3_criteria_gate.py` | exact |
| `.planning/phases/38-.../38-REVIEW-PACKET.md` (new, built by code) | document | transform | `36-REVIEW-PACKET.md` via `render_review_packet` | role-match |
| `.planning/phases/38-.../38-CHECKPOINT-RUN-REQUEST-GATE.md` (new, skeleton) | record | event-driven (human) | `36-CHECKPOINT-CRITERIA-GATE.md` via `render_checkpoint_skeleton` | exact |
| `tests/demo3_run_request_ruling_builder.py` (new, run only post-R) | builder | transform | `tests/demo3_ruling_builder.py` (and Phase 36 `demo3_criteria_builder.py`) | exact |
| `docs/demo3/RUN_REQUEST_RULING_RECORD.json` / `.schema.json` (new, post-R only) | record | file-I/O | `docs/demo3/DESIGN_RULING_RECORD.{json,schema.json}`, `CRITERIA_RULING_RECORD.json` | exact |
| `tests/test_demo3_run_request_ruling_record.py` (new) | test | request-response (structural binding) | `tests/test_demo3_criteria_ruling_record.py` | exact |
| `tests/test_demo3_run_request_hygiene.py` (new, `PHASE_38_FILES`) | test | batch (file-list sweep) | `tests/test_demo3_fixture_run_file_hygiene.py` + `tests/demo3_fixture_run_hygiene.py` | exact |
| `tests/suite_shards.json` (EDIT) | config | -- | existing `files` lists, shards 2 and 3 | exact |
| draft Scope amendment constants (inside `demo3_run_request_builder.py`) | const text | transform | `27-REVIEW-PACKET.md` § SCOPE ("AGENT DRAFT -- NOT ADOPTED") | role-match |
| draft-not-applied check (in `test_demo3_run_request.py`) | test | transform | none in code; `test_demo1a_certification_gate_record.py:2634` asserts the heading only | partial |
| AST allowlist reader (in `demo3_run_request_builder.py`) | utility | transform | none in code; RESEARCH.md Pattern 1 prototype | no code analog |

## Pattern Assignments

### `tests/demo3_fixture_run_comparison_builder.py` (edit, utility, transform) -- D38-04

**Analog:** itself. The function to change is `observed_reason`, regime `EMS_AUTHORITY` branch (lines 171-178).

**Current rule to replace** (lines 171-178):
```python
    if regime == evaluators.EMS_AUTHORITY:
        invoked = evaluators.EVALUATOR_NOT_INVOKED not in codes
        if evaluator_output["applicability_source"] == evaluators.EMS_AUTHORITY and invoked:
            return {"value": True, "reason": first}
        following = codes.index(evaluators.EVALUATOR_NOT_INVOKED) + 1 if not invoked else 0
        if following and following < len(codes):
            return {"value": False, "reason": codes[following]}
        return {"value": False, "reason": first}
```
**Tightened rule** (CR37-W7's own recommended fix, RESEARCH.md "The D38-04 fix"; byte-identity over all 21 golden results was measured):
```python
    if regime == evaluators.EMS_AUTHORITY:
        stops = [c for c in codes if c in evaluators.APPLICABILITY_CODES]
        if evaluator_output["applicability_source"] == evaluators.EMS_AUTHORITY and not stops:
            return {"value": True, "reason": first}
        if evaluators.EVALUATOR_NOT_INVOKED in codes:
            following = codes.index(evaluators.EVALUATOR_NOT_INVOKED) + 1
            if following < len(codes):
                return {"value": False, "reason": codes[following]}
        return {"value": False, "reason": first}
```
Keep `.index` behind the `in` test (else `ValueError`). Every line <= 100 columns, LF, no tab, one trailing LF: this file is in `PHASE_37_FILES` and `_one_file_shape_holds` checks it. Do NOT add the three stop codes to `reason_vocabulary()` (that changes `FIXTURE_RUN_COMPARISON.schema.json` bytes = developer stop). Verify with `git diff --quiet -- docs/demo3/FIXTURE_RUN_COMPARISON.json docs/demo3/FIXTURE_RUN_COMPARISON.md docs/demo3/FIXTURE_RUN_COMPARISON.schema.json` (exit 0).

---

### `tests/test_demo3_live_reachable_rule.py` (new, test, transform)

**Analog:** `tests/test_demo3_fixture_run_comparison.py`. Name must NOT match `test_demo3_fixture_run_*` (Phase 37 discovery globs, see Shared Pattern "Discovery-glob avoidance").

**`_result` helper to copy** (lines 162-166):
```python
def _result(outcome: str, codes: list[str], source: str) -> dict:
    return {
        "applicability_source": source,
        "control_result": {"outcome": outcome, "rationale": {"condition_codes": codes}},
    }
```
**Table-row pattern to extend additively** (`test_the_reason_rule_is_one_function`, lines 254-298; existing rows must still hold, none edited):
```python
    for output, regime, value, reason in table:
        assert b.observed_reason(output, regime) == {"value": value, "reason": reason}
    with pytest.raises(ValueError):
        b.observed_reason(table[0][0], "NO_SUCH_REGIME")
```
RED test: for each code in `evaluators.APPLICABILITY_CODES`, `b.observed_reason(_result(evaluators.STOP_OUTCOME, [code], evaluators.EMS_AUTHORITY), evaluators.EMS_AUTHORITY)["value"] is False` (today 3 of 4 return True: an assertion failure, not an ImportError). Disarm leg: rebind `evaluators.APPLICABILITY_CODES` to `()` using the `monkeypatch` fixture **parameter** (`def test_x(monkeypatch: pytest.MonkeyPatch)`, as line 254 does), show the old behaviour returns, `undo()`, show restored. Never `with ... as monkeypatch:` (consumption-record sweep). Add a halt test reusing the tmp-dir pattern of `test_a_post_criteria_difference_halts_before_any_write` (line 604): a MALFORMED-stamped-EMS control gives a DIFFER mark so `PostCriteriaDifferenceError` is raised before any write.

---

### `tests/demo3_run_request_builder.py` (new, builder, transform + file-I/O)

**Analog:** `tests/demo3_w1_builder.py` (332 lines). Not a test file.

**Imports and path constants** (lines 15-36):
```python
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Final

import demo3_field_measurement as m
import demo3_schema_checks as checks

REQUEST_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "W1_NOT_APPLICABLE_RULE_REQUEST.json"
SCHEMA_PATH: Final[Path] = (
    m.REPO_ROOT / "docs" / "demo3" / "W1_NOT_APPLICABLE_RULE_REQUEST.schema.json"
)
VIEW_PATH: Final[Path] = m.REPO_ROOT / "docs" / "demo3" / "W1_NOT_APPLICABLE_RULE_REQUEST.md"
```
Do NOT import `hayes_verify.demo1b_github_transport` (network-capable closure; REQUIREMENTS line 29). Read it as text via the AST reader below.

**Const statements and marker line** (lines 45-68): `REQUEST_KIND`, `REQUEST_ID`, `TRANSMISSION_STATUS = "NOT_TRANSMITTED"`, `TRANSMISSION_STATEMENT`, `NO_ANSWER_STATEMENT`, `MARKER_LINE = "**Transmission status:** NOT_TRANSMITTED"`, and the target consts `TARGET_ID = "TARGET-riskmvp-live"`, `TARGET_REPOSITORY = "https://github.com/oscarmackjr-twg/RiskMVP"`, `TARGET_COMMIT = "42aa362c76980a934fbaa470e603b48c7ef4b0b7"`. Phase 38 equivalents: a `NO_RUN_AUTHORIZED` const, "Hayes sets and assumes no EMS value", "no live entry exists for the demo3 layer".

**Banned-phrase list with planted control per term** (lines 70-84, 160-162):
```python
ANSWER_OR_EMS_VALUE_TERMS: Final[tuple[str, ...]] = ("HAYES_HYPOTHETICAL", "CLASSIFICATION_MATCH", ... )
def answer_text_problems(text: str) -> list[str]:
    return [f"term present: {term}" for term in ANSWER_OR_EMS_VALUE_TERMS if term in text]
```
Phase 38 terms: e.g. "is hereby", "is authorized"; the negated no-run const must not itself contain a banned term.

**Digest-bound citation helpers** (lines 104-109) -- copy verbatim for every cited record (both pre-registrations, comparison, goldens, W1 request, transport source file):
```python
def _digest(repository_root: Path, relative: str) -> str:
    return hashlib.sha256((repository_root / relative).read_bytes()).hexdigest()

def _bound(repository_root: Path, relative: str) -> dict:
    return {"path": relative, "sha256": _digest(repository_root, relative)}
```

**Builder shape** (lines 121-157): `build_*(*, repository_root: Path) -> dict` returning consts plus `_bound(...)` pairs and values read by code with `json.loads((repository_root / PATH).read_bytes())`. Every figure (21 sources, slot counts, 0/16 counts, limitation codes) is read from the source JSON, never typed (RESEARCH.md anti-pattern). `candidate_runs` must have identical key sets for RUN_A and RUN_B (D38-01 "neither reads as default").

**Single renderer + view check** (lines 165-227):
```python
def render_w1_request_markdown(request: dict) -> str:
    """The one renderer. Lines are joined by LF and the text ends with one LF."""
    lines = [ "# ...", "", MARKER_LINE, "", f"Request id: {request['request_id']}", ... ]
    return "\n".join(lines) + "\n"

def markdown_problems(view_text: str, request: dict) -> list[str]:
    """The first differing line, split on LF only, or `[]` when the view equals the renderer."""
    expected = render_w1_request_markdown(request).split("\n")
    actual = view_text.split("\n")
    for index in range(max(len(expected), len(actual))):
        want = expected[index] if index < len(expected) else None
        have = actual[index] if index < len(actual) else None
        if want != have:
            return [f"line {index + 1} differs: expected {want!r}, found {have!r}"]
    return []
```

**Closed schema helpers** (lines 230-303) -- copy `_obj`, `_const`, `_sha`, `_cited`:
```python
def _obj(properties: dict) -> dict:
    return {"type": "object", "additionalProperties": False,
            "properties": properties, "required": sorted(properties)}
def _const(value: str) -> dict:
    return {"type": "string", "const": value}
def _sha() -> dict:
    return {"type": "string", "pattern": r"^[0-9a-f]{64}$"}
def _cited(path: str) -> dict:
    return _obj({"path": {"type": "string", "enum": [path]}, "sha256": _sha()})
```
`build_*_schema(request)` returns `{"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": "https://hayes-verify.example/demo3/<name>.schema.json", **schema}`. Any string with no measured source is a `_const` or an enum derived by code (exempt from caps; cheapest way to never be wrong).

**Writer** (lines 327-332):
```python
def write_w1_files() -> None:
    request = build_w1_request(repository_root=m.REPO_ROOT)
    REQUEST_PATH.write_bytes(checks.canonical_text(request).encode("utf-8"))
    SCHEMA_PATH.write_bytes(checks.canonical_text(build_w1_schema(request)).encode("utf-8"))
    VIEW_PATH.write_bytes(render_w1_request_markdown(request).encode("utf-8"))
```

**AST allowlist reader (no code analog; adapt RESEARCH.md Pattern 1 prototype; fail closed on unknown nodes):**
```python
import ast
PLACEHOLDERS = {"_API_BASE": "<api_base>", "_OWNER_REPO": "<owner>/<repo>", "_SHA_PATTERN": "<40-hex sha>"}
def read_allowlist(source_text: str) -> dict:
    named = {}
    for n in ast.parse(source_text).body:
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            t = n.targets[0] if isinstance(n, ast.Assign) else n.target
            if isinstance(t, ast.Name):
                named[t.id] = n.value
    methods = ast.literal_eval(named["ALLOWED_HTTP_METHODS"].args[0])   # Call(frozenset, [Set])
    templates = []
    for call in named["RULED_URL_PATTERNS"].elts:                       # Tuple of re.compile(rf"...")
        out = ""
        for part in call.args[0].values:                                # JoinedStr
            out += part.value if isinstance(part, ast.Constant) else PLACEHOLDERS[part.value.id]
        templates.append(out)
    return {"methods": sorted(methods), "host": ast.literal_eval(named["API_HOST"]), "templates": templates}
```
The record binds `src/hayes_verify/demo1b_github_transport.py` path + sha256 (`47b45c97…e6f0`, re-measure). The request must state List A is valid for `oscarmackjr-twg/RiskMVP` only (owner/repo is inside every regex; RESEARCH Pitfall 1).

**List B derivation:** walk `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` slots; one entry per distinct `source` with controls, evidence classes, slot ids, status `NOT_BUILT`. Pinned code-to-group mapping (tested): `REPOSITORY_BLOB_AT_PINNED_SHA` = covered by List A; `SUPPLIED_DIGEST_BOUND_ARTIFACT` = needs supplied artifact; nine GitHub codes = List B (eight REST + `GITHUB_GRAPHQL_PULL_REQUESTS` with the named POST note). Label the grouping an interpretation (RESEARCH A3).

---

### `tests/test_demo3_run_request.py` (new, test)

**Analog:** `tests/test_demo3_w1_request.py` (252 lines). Copy these tests, each with its negative control:

**Helpers and no-network heads** (lines 34-95): `FORBIDDEN_IMPORT_HEADS` frozenset; `_head_blob_sha256`:
```python
def _head_blob_sha256(relative: str) -> str:
    head = reader.resolve_head_commit(repository_root=m.REPO_ROOT)
    blob = blob_at_commit(head, relative, repository_root=m.REPO_ROOT)
    assert blob is not None, relative
    raw = reader.read_blob_bytes(blob, repository_root=m.REPO_ROOT)
    return hashlib.sha256(raw).hexdigest()
```
and `_network_import_problems(source)` (AST over `Import`/`ImportFrom`). Extend it: also fail on any text import of `demo1b_github_transport`, and plant `import urllib.request` as a control.

**Digest fidelity** (`test_request_digests_equal_committed_files`, 113-132): for each cited record require `b"\r" not in bytes`, `digest == _sha256_of(rel)`, `digest == _head_blob_sha256(rel)`, then a drifted digest differs. Add the pinned digests from RESEARCH "Measured Values" (`ae2c49c0…`, `8c42d504…`, `94826fc0…`, `a11b01b2…`).

**Target binding** (`test_request_binds_the_pin_and_the_target`, 135-143): `assert request["target"]["repository"] in claude` where `claude` is CLAUDE.md decoded. Cross-check the v4.1 consumption record (path built from fragments in a tests file, see Shared Pattern "Consumption-record sweep").

**No-run / not-transmitted consts with planted control per term** (`test_request_is_not_transmitted_and_states_no_answer`, 146-161):
```python
    assert w.MARKER_LINE in view.split("\n")
    assert w.answer_text_problems(raw) == []
    for term in w.ANSWER_OR_EMS_VALUE_TERMS:
        assert w.answer_text_problems(raw + "\nplain " + term + " text") == [f"term present: {term}"], term
```

**Rebuild equals committed** (`test_the_committed_request_equals_the_builder_output`, 174-184): `REQUEST_PATH.read_bytes() == checks.canonical_text(rebuilt).encode("utf-8")`, same for schema, `b"\r" not in` all three, shifted-copy differs.

**Closed schema** (187-217): `Draft202012Validator.check_schema`, `_errors(schema, request) == []`, status-const flip rejected, `checks.dict_node_paths` + `checks.inject_at(request, path, "undeclared_key", "x")` rejected at every object level (pin the path count), `checks.open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems` all `[]`.

**Cap pin** (`test_the_request_caps_are_pinned_by_measured_values`, 220-229): `checks.cap_problems(schema, cap_basis=CAP_BASIS, measurement=json.loads(m.MEASUREMENT_PATH.read_bytes())) == []`; a wrong-width pattern must produce problems. `CAP_BASIS` keyed by JSON pointer (lines 50-57 and `test_demo3_criteria_ruling_record.py` 34-47: `MEASURED:ACCEPTANCE_RECORD:...`, `NO_REAL_EXEMPLAR:CHECKPOINT_VERBATIM_TEXT`).

**View equals renderer / no bare word** (232-244): `w.markdown_problems(view, request) == []` plus a mutated-line control; `re.search(r"(?i)\bsupported\b", text) is None` for json, schema and md, with a positive control string.

**New Phase 38 tests (no analog, named in RESEARCH Pattern 3/4):** `test_the_allowlist_is_read_from_source_text_and_the_builder_imports_no_network_module` (planted fifth pattern / `POST` changes the extraction); `test_the_draft_amendment_is_marked_not_adopted_and_authorizes_no_run`; `test_the_draft_amendment_is_not_applied_to_claude_md` (`applied_problems(claude_text, draft)` absence of sentinel heading, `AGENT DRAFT -- NOT ADOPTED`, request id, first distinctive sentence; plant each into an in-memory copy; an unrelated appended section yields none); `test_claude_md_is_unedited_in_place` (sha256 of the prefix `CLAUDE.md[:N]`, N re-measured at execution, measured 9477 bytes / `615e609a…da9cb1`; one-byte-edit control; plus `git diff --quiet -- CLAUDE.md`).

---

### `tests/demo3_run_request_gate.py` (new, builder, transform)

**Analog:** `tests/demo3_criteria_gate.py` (1617 lines). Prefer it over `tests/demo3_design_gate.py` (it holds the CR36-W1/PG3-IN-01 fixes). Must be a sibling copy: importing the existing gates reads the wrong `ITEM_IDS/QUESTIONS/OFFERED_OPTIONS/CHECKPOINT_PATH`.

**Imports** (lines 16-37):
```python
import demo3_design_gate as g34          # only for PREFERENCE_RE, AGENT_CONCLUSION_PATTERN
import demo3_field_measurement as m
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL,
    RULING_SECTION_HEADING_PATTERN,
)
```

**Paths and constants** (39-61, 128-131): `PHASE_DIR`, `PACKET_PATH`, `CHECKPOINT_PATH`, `PACKET_RELATIVE_PATH`, `CHECKPOINT_RELATIVE_PATH`; `SECTION = "§"`, `EM_DASH = chr(0x2014)`, `NOT_RULING_NOW = "Not ruling now"`. Item tables to define (names from Phase 36): `ITEM_IDS`, `ASK_CALLS` (tuple of tuples each <= 4; proposed 4,4,3), `ITEM_HEADERS` (<= 12 chars), `ITEM_TITLES`, `QUESTIONS` (each starts `f"{item} ("`, ends `QUESTION_TAIL`), `OFFERED_OPTIONS` (last label always `NOT_RULING_NOW`, <= 4 labels), `OPTION_DESCRIPTIONS` (the `NOT_RULING_NOW` description reads `f"{item} is recorded as NOT_RULED and listed open."`), `LABEL_TO_VALUE`.
```python
QUESTION_TAIL: Final[str] = (
    " No option carries a preference. To state a condition, choose Other and type it; it is "
    "recorded verbatim, and the item stays not ruled."
)
```
Phase 38 must change the tail semantics for free-text items (see "Free-text grammar" below); a "type it via Other" option LABEL is forbidden (Phase 27 returned no value).

**Grammar regexes to copy** (lines 306-332):
```python
PREFERENCE_RE = g34.PREFERENCE_RE; AGENT_CONCLUSION_PATTERN = g34.AGENT_CONCLUSION_PATTERN
_OPTION_LINE_RE = re.compile(r'^\*\*Option selected \(verbatim\):\*\* "(.+)"$', re.MULTILINE)
_NOTES_LINE_RE = re.compile(r'^\*\*Free-text notes \(verbatim\):\*\* ("(?:[^"]*)"|none)$', re.MULTILINE)
_PROVENANCE_LINE_RE = re.compile(r"^\*\*Provenance:\*\* .*AskUserQuestion.*$", re.MULTILINE)
_QUESTION_LINE_RE = re.compile(r"^\*\*Question as asked:\*\* (.*)$")
_OPTIONS_LINE_RE = re.compile(r"^\*\*Options offered, in order:\*\* (.*)$")
_PRESENTED_LINE_RE = re.compile(r"^\*\*Presented in:\*\*")
_RULING_HEADING_RE = re.compile(RULING_SECTION_HEADING_PATTERN)
_NOTES_LABEL = "**Free-text notes (verbatim):** "
_RULING_LINE_PREFIXES = ("**Option selected (verbatim):**", "**Free-text notes (verbatim):**", "**Provenance:**")
```

**Skeleton (NOT YET ASKED / NOT YET RULED)** (`render_checkpoint_skeleton`, 1294-1311):
```python
def render_checkpoint_skeleton() -> str:
    lines = _skeleton_header()
    for item in ITEM_IDS:
        lines += [
            f"## {item} {EM_DASH} {ITEM_TITLES[item]}", "",
            f"**Presented in:** 36-REVIEW-PACKET.md {SECTION} {item}", "",
            f"**Question as asked:** {_NOT_YET_ASKED}", "",
            f"**Options offered, in order:** {_NOT_YET_ASKED}", "",
            "### Developer Ruling", "",
            NOT_YET_RULED_SENTINEL, "",
        ]
    return "\n".join(lines)
```
**Header text** (`_skeleton_header`, 1220-1291) must keep these pinned phrases (the test pins them): "has not been performed", "Only the orchestrator writes a ruling field, and only verbatim.", "Committed alone, before any tracking write.", "A partial ruling closes only what it covers.", "Never auto-approvable.", "never auto-approved", `workflow.auto_advance`, `workflow._auto_chain_active`, `workflow.human_verify_mode`, the standing unattended ruling date `2026-09-17`, the D38 decision id, and the pinned digests. Change the 36-specific wording (D36-01, D36-17, "A free-text answer ... the item stays not ruled") for Phase 38.

**Parser (copy lines 1314-1615 whole; do not simplify):** `_normalise`, `agent_authored_checkpoint_text`, `checkpoint_header`, `_heading_line`, `_heading_starts`, `_heading_problem`, `_item_blocks`, `_ruling_body`, `_body_lines`, `_ruling_body_problem` (three-line grammar: option line, notes line, provenance line), `_item_bodies`, `_item_line`, `asked_question`, `offered_labels`, `ruled_selection`, `free_text_notes`, `_is_ruling_line`, `_misplaced_ruling_problems`, `asked_item_problems`, `_ruled_body`, `ruled_variant` (in-memory ruled copy, never written), `checkpoint_state` (`NOT_PERFORMED` only when every item has one heading and a sentinel body), `write_lf`. Key excerpt:
```python
def checkpoint_state(text: str) -> str:
    bodies = _item_bodies(text)
    lines = _normalise(text).split("\n")
    unruled = all(
        _heading_problem(lines, item) is None
        and bodies.get(item, "").strip() == NOT_YET_RULED_SENTINEL
        for item in ITEM_IDS
    ) and not _misplaced_ruling_problems(lines)
    return "NOT_PERFORMED" if unruled else "PERFORMED"
```
and in `asked_item_problems` (1548-1553):
```python
        elif selected not in OFFERED_OPTIONS[item] and selected != "Other":
            problems.append(f"{item}: selection {selected!r} is not offered or Other")
        if selected == "Other" and not (free_text_notes(text, item) or "").strip():
            problems.append(f"{item}: selection 'Other' without free-text notes")
        if not _PROVENANCE_LINE_RE.search(bodies.get(item, "")):
            problems.append(f"{item}: ruled without an AskUserQuestion provenance line")
```

**Free-text grammar (NO analog; the real gap, RESEARCH Pitfall 2 / Open Question 1).** `_NOTES_LINE_RE` cannot hold a `"` inside notes, and both earlier gates treat `Other` as "item stays not ruled". Phase 38 needs a per-item `FREE_TEXT_ITEMS` set whose `Other`+non-empty notes is ruled kind `OTHER_FREE_TEXT`, and a quote-safe notes encoding pinned by a round-trip test with planted `"` and `\`. Multi-line answers are recorded on one line with ` / ` (Phase 34 convention). Decide this in 38-03 before K; never silently edit a developer answer.

**Packet renderer:** analog `render_review_packet` (1043-1185), `packet_problems(text, expected)` (first differing line, 1194-1200), `packet_section(text, heading)` (1203-1208), `scannable_text`. The packet quotes D38-16 / D38-14 sources by a `QUOTES` table `{id: (file, start_marker, end_marker)}` (slice between heading markers, locator = heading, not line number). Packet opens "prepared by an agent, it rules on nothing", lists already-ruled items (start rulings Q1-Q10, DESIGN-03 at R `01bd6f1720`, D36-01 at R `268fca792c`, v4.1 consumption).

---

### `tests/test_demo3_run_request_gate.py` (new, test)

**Analog:** `tests/test_demo3_criteria_gate.py`. Copy:

**Pinned neutral questions** (`test_questions_are_pinned_neutral_and_within_tool_limits`, 388-421): per item `question.endswith(TAIL)`, `question.startswith(f"{item} (")`, `len(ITEM_HEADERS[item]) <= 12`, `len(labels) in (3, 4) and labels[-1] == NOT_RULING_NOW` (Phase 38: REQUEST has 4, others 2-3; adapt the allowed lengths), `PREFERENCE_RE.search(text) is None`, `"(Recommended)" not in text`, packet and agent-authored checkpoint text contain no `(Recommended)`, `all(len(call) <= 4 ...)`, calls partition `ITEM_IDS`, and a sha256 digest of `json.dumps([ITEM_IDS, ITEM_HEADERS, QUESTIONS, OFFERED_OPTIONS, OPTION_DESCRIPTIONS], sort_keys=True, separators=(",", ":"))` pinned as `QUESTIONS_DIGEST`. Keep a hand-typed `EXPECTED_*` copy in the test file (module must equal it character for character).

**Packet shows the questions exactly as asked** (`test_the_packet_shows_the_questions_exactly_as_they_will_be_asked`, 491).

**Skeleton and ruled variants** (`test_checkpoint_record_shape_unruled_and_ruled`, 592-614):
```python
    assert g.checkpoint_header(text) == g.checkpoint_header(skeleton)
    assert g.asked_item_problems(text) == []
    variant = g.ruled_variant(skeleton, {"CRITERION_009": "Admit as proposed", "PATTERN_042": "Not ruling now"})
    ...
    assert all(value is None for value in g.ruled_selection(skeleton).values())
```
**Header never-auto-approvable** (`test_checkpoint_record_states_it_is_never_auto_approvable`, 617-634): loop over the pinned phrases `assert statement in header`.
**Altered question/label fires, unoffered selection / bare Other fires** (637-679), **`test_checkpoint_state_is_not_performed_until_a_ruling_exists`** (679). **Packet fidelity:** `test_review_packet_is_the_renderers_output` (256), `test_review_packet_carries_no_agent_conclusion` (292, `AGENT_CONCLUSION_PATTERN` over `scannable_text`), `test_design_record_digest_is_pinned` (317). Add quote-fidelity: independent re-slice equals packet block, each marker occurs exactly once, one-character-edit control.

---

### `tests/demo3_run_request_ruling_builder.py` (new, builder; written pre-gate, run only post-R)

**Analog:** `tests/demo3_ruling_builder.py` (258 lines). Hard-wired to `g.ITEM_IDS`, `d.FORK_IDS`, `g.CHECKPOINT_RELATIVE_PATH`; copy as a sibling.

**Imports** (14-23):
```python
import demo3_design_gate as g
import demo3_schema_checks as checks
from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit
```
**Refusal classes and builder** (56-61, 105-141):
```python
class CheckpointNotPerformedError(ValueError): ...
class CheckpointMalformedError(ValueError): ...

def build_ruling_record(checkpoint_text, *, ruling_commit, checkpoint_sha256, ..., packet_sha256, packet_commit) -> dict:
    if g.checkpoint_state(checkpoint_text) == "NOT_PERFORMED":
        raise CheckpointNotPerformedError("the checkpoint carries no ruling; nothing is built")
    problems = g.asked_item_problems(checkpoint_text)
    if problems:
        raise CheckpointMalformedError("; ".join(problems))
    selections = g.ruled_selection(checkpoint_text)
    items = [_item_entry(checkpoint_text, item, selections[item]) for item in g.ITEM_IDS]
```
**`_item_entry`** (64-102): selection kinds `OFFERED_OPTION / NOT_RULING_NOW / OTHER_FREE_TEXT / ASKED_UNANSWERED / NOT_ASKED`; free text never mapped onto an option (`value = LABEL_TO_FORK_VALUE[item][shown]` only for `OFFERED_OPTION`). Phase 38: `OTHER_FREE_TEXT` on a `FREE_TEXT_ITEMS` member is a ruled value (`FREE_TEXT_RECORDED`).
**Read only blobs at named commits** (144-163):
```python
def blob_bytes_at(commit: str, relative: str) -> bytes:
    blob = blob_at_commit(commit, relative, repository_root=REPO_ROOT)
    if blob is None:
        raise ValueError(f"{relative} does not resolve to a blob at {commit}")
    return reader.read_blob_bytes(blob, repository_root=REPO_ROOT)
def build_from_commits(*, ruling_commit: str, packet_commit: str) -> dict:
    raw = blob_bytes_at(ruling_commit, g.CHECKPOINT_RELATIVE_PATH)
    packet = blob_bytes_at(packet_commit, PACKET_RELATIVE_PATH)
```
**Closed ruling schema** (166-251): `_item_schema` (per-item enums for offered labels + `Other`, `question_as_asked` enum `[NOT_YET_ASKED, QUESTIONS[item]]`, notes `pattern: checks.STRUCTURAL_PATTERN`), `_sha_node(r"^[0-9a-f]{40}$")` / `(r"^[0-9a-f]{64}$")`, `_path_object(relative, extra)`, root `additionalProperties: False`, `items` via `prefixItems` with `minItems == maxItems == len(ITEM_IDS)`. Writer `write_outputs(*, ruling_commit, packet_commit)` uses `g.write_lf(RECORD_PATH, checks.canonical_text(record))`. Per RESEARCH Open Question 3, the record carries a derived `bound_draft` field (built by code, `NOT_APPLIED` const); no file outside the ruling record carries approval wording.

---

### `tests/test_demo3_run_request_ruling_record.py` (new, test)

**Analog:** `tests/test_demo3_criteria_ruling_record.py` (465 lines). Copy header/imports/`CAP_BASIS` (13-47, with `PACKET_COMMIT_K` = the K commit recorded in the gate plan's SUMMARY), the helpers `_raw_record`, `_head`, `_checkpoint_text_at(commit)`, and:

**The R-binding test** (`test_criteria_record_binds_to_the_ruling_commit`, 93-115) -- the load-bearing structural test:
```python
    ruling = record["checkpoint"]["ruling_commit"]
    assert reader.is_ancestor(ruling, _head(), repository_root=m.REPO_ROOT)
    parents = reader.read_commit(ruling, repository_root=m.REPO_ROOT)["parents"]
    assert len(parents) == 1
    changed = reader.diff_tree_blobs(parents[0], ruling, repository_root=m.REPO_ROOT)
    assert sorted(changed) == [g.CHECKPOINT_RELATIVE_PATH]
    blob_raw = cb.blob_bytes_at(ruling, g.CHECKPOINT_RELATIVE_PATH)
    digest = hashlib.sha256(blob_raw).hexdigest()
    assert digest == record["checkpoint"]["sha256_at_ruling_commit"]
    assert digest == hashlib.sha256(g.CHECKPOINT_PATH.read_bytes()).hexdigest()
    rebuilt = cb.build_from_commits(ruling_commit=ruling, packet_commit=record["review_packet"]["commit"])
    assert raw == checks.canonical_text(rebuilt).encode("utf-8")
    drifted = copy.deepcopy(record)  # flip first digest char -> bytes must differ
```
**Judged against checkpoint at HEAD** (118-123): `blob at HEAD == blob at ruling == file bytes`.
**Refuses unperformed** (199-203):
```python
def test_the_criteria_builder_refuses_an_unperformed_checkpoint() -> None:
    with pytest.raises(cb.CheckpointNotPerformedError):
        _build(g.render_checkpoint_skeleton())
    assert issubclass(cb.CheckpointNotPerformedError, ValueError)
```
**Other tests to mirror:** `test_the_built_record_transcribes_the_checkpoint_verbatim` (126), `test_ruled_values_follow_the_label_map_and_never_map_free_text` (149), `test_notes_beside_an_offered_selection_are_refused` (232; helper `_with_raw_notes` 222 uses `g._item_blocks` and `g._NOTES_LABEL`), `test_the_record_cites_...packet_at_k` (326), `test_...validates_against_its_closed_schema` (343), `test_every_object_level_rejects_an_undeclared_key` (364), `test_the_..._schema_caps_are_pinned_by_measured_values` (377, three controls: clean, wrong width, invented `maxLength: 10`), `test_no_bare_supported_word_in_the_..._record` (392), `test_the_..._schema_rejects_an_incoherent_item` (448, ~ten mutants, in memory).

**Pre-R half (no analog; RESEARCH "Binding test skeleton" note):** `test_no_ruling_record_exists_while_the_checkpoint_is_unperformed` -- if `checkpoint_state(checkpoint at HEAD) == "NOT_PERFORMED"` then `docs/demo3/RUN_REQUEST_RULING_RECORD.json` must not exist; if `PERFORMED`, the record is absent (post-R plan not yet run) or satisfies the binding test. Holds before and after the gate. The record half is a post-R plan and runs only if R exists.

---

### `tests/test_demo3_run_request_hygiene.py` (new, test, batch)

**Analog:** `tests/test_demo3_fixture_run_file_hygiene.py` (320 lines) with `tests/demo3_fixture_run_hygiene.py` (38 lines).

**Imports** (11-25): `demo3_fixture_run_hygiene as hygiene`, `demo3_w1_builder as w1_builder`, `pytest`, `test_demo2_layer_confinement as confinement`; `MAX_COLUMNS = 100`.
**Pinned file tuple + discovery globs** (27-63): `PHASE_37_FILES: tuple[str, ...]` is a hand-pinned sorted tuple; `DISCOVERY_PATTERNS` globs. For Phase 38 define `PHASE_38_FILES` and globs such as `docs/demo3/RUN_*`, `tests/demo3_run_request_*.py`, `tests/test_demo3_run_request_*.py`, `tests/test_demo3_live_reachable_rule.py` -- none matching the Phase 37 globs.
**Three checks with codes and chain** (65-127):
```python
FILE_LIST_DIFFERS = "FILE_LIST_DIFFERS"; BANNED_TOKEN_OR_VALUE = ...; FILE_SHAPE_BROKEN = ...
def discover(repository_root: Path) -> set[str]: ...glob each pattern, is_file(), relative_to(...).as_posix()
def _list_matches(listed, repository_root) -> bool: return discover(repository_root) == set(listed)
def _tokens_absent(listed, repository_root) -> bool:
    present = [repository_root / p for p in listed if (repository_root / p).is_file()]
    return hygiene.hygiene_problems(present) == []
def _one_file_shape_holds(path: Path) -> bool:
    data = path.read_bytes()
    if b"\r" in data or not data.endswith(b"\n") or data.endswith(b"\n\n"): return False
    if path.suffix == ".py":
        if b"\t" in data: return False
        if any(len(line) > MAX_COLUMNS for line in data.decode("utf-8").split("\n")): return False
    return True
_FILE_CHECKS = ((FILE_LIST_DIFFERS, "_list_matches"), (BANNED_TOKEN_OR_VALUE, "_tokens_absent"), (FILE_SHAPE_BROKEN, "_shape_holds"))
def file_problems(listed, repository_root):
    return [code for code, name in _FILE_CHECKS if not globals()[name](listed, repository_root)]
```
Each check needs a plant / stub / undo leg (`LEG_TABLE`, `_stand_in`, `_append`, `test_each_file_check_is_load_bearing`, `test_every_file_check_has_exactly_one_leg`). Reuse `hygiene.hygiene_problems(paths)` (does `confinement.discovery_token_hits`, `w1_builder.hayes_ems_value_problems`, and the `SYNTHETIC_ONLY_` prefix check).

---

### `tests/suite_shards.json` (edit, config)

**Analog:** existing `files` lists. Measured placement: Phase 37 `test_demo3_fixture_run_*` are in shard-1 (lines 57-66); Phase 34 gate tests (`test_demo3_design_gate.py` line 138 through `test_demo3_w1_request.py` line 145) are in shard-2 (starts line 83); Phase 36 tests (`test_demo3_criteria_gate.py` 217, `test_demo3_criteria_ruling_record.py` 218, `test_demo3_pregate_refusals.py` 225) are in shard-3 (starts line 167). Note this differs from RESEARCH's statement that shard 2 holds the Phase 34/36 gate tests; RESEARCH A1 (new files to shard-2, lowest load 4443 s) is still a free choice. Add each new `tests/test_*.py` to exactly one shard, lists sorted, no duplicates; helper modules `demo3_*.py` are not listed. Do not edit the recorded `collected`/`seconds` counts. Edited by hand.

---

## Shared Patterns

### Closed schema / cap / canonical text
**Source:** `tests/demo3_schema_checks.py` -- `canonical_text`, `dict_node_paths`, `inject_at`, `open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems`, `cap_problems`, `STRUCTURAL_PATTERN = r"^\S(?:[^\r\n\t]*\S)?$"`, `GRAMMAR_PATTERNS`, `NO_REAL_EXEMPLAR_KINDS`.
**Apply to:** request builder/schema, ruling builder/schema, and their tests. Every string node is a `const`, an `enum`, a pinned pattern, or has a `CAP_BASIS` entry (`MEASURED:<SOURCE_ID>:<field>` or `NO_REAL_EXEMPLAR:<kind>` with no `maxLength`). Measured real lengths: source codes max 33, limitation codes max 56, repository URL 42, SHA 40, digests 64, control id 12. Quoted weakness texts (CR37-W2/W3/W7, ~800-1000 chars with fences) go in the markdown packet only, never in a schema'd field.

### Digest binding + rebuild-equals-committed
**Source:** `tests/test_demo3_w1_request.py` `_head_blob_sha256` (80-85), `test_the_committed_request_equals_the_builder_output` (174-184).
**Apply to:** every cited record and every committed generated file. Digests of raw committed bytes; all cited files are LF-only.

### Pure-Python git reading (no `git merge-base`)
**Source:** `hayes_verify.demo1a_git_reader` (`is_ancestor`, `read_commit`, `diff_tree_blobs`, `read_blob_bytes`, `resolve_head_commit`) and `hayes_verify.demo1a_profile_consumption_gate.blob_at_commit`.
**Apply to:** ruling-record tests and builder. Shell checks in plans: `git rev-list HEAD | grep -cx <K>` (the guard denies `merge-base`), `git rev-list --count "$K..$T"` prints `0` where `T=$(git log -1 --format=%H -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md)`, `git diff --quiet "$K" HEAD -- $PS` exits 0, `git show --name-status --format= HEAD` lists exactly the checkpoint record. The tracking-write-between-K-and-R check has no test in either earlier gate; state it as a named command, not a test.

### Gate sequencing (K before R)
**Source:** RESEARCH Pattern 2 / 34-06-PLAN. Plan with the checkpoint is `autonomous: false`; Task 1 pre-gate confirmation (state `NOT_PERFORMED`, K ancestry, `K..T` count 0, pathspec diff clean, ruling record absent); Task 2 `checkpoint:human-verify gate="blocking"` whose executor behaviour is only "return `## CHECKPOINT REACHED`". Orchestrator alone asks (`AskUserQuestion`, <= 4 questions and <= 4 options per call, `Other` automatic), writes verbatim, commits the record alone with `git add -- <record>` (= R), then writes tracking by hand. Ruling record is built by the next plan, only if R exists. Phase 27/34/36 checkpoint records are genuine performed rulings: read as patterns, never edited or re-ruled.

### No hand-typed figures; no agent conclusion; no recommendation
**Source:** `AGENT_CONCLUSION_PATTERN` and `PREFERENCE_RE` (`tests/demo3_design_gate.py` 238-246), applied through `scannable_text`.
**Apply to:** packet and agent-authored parts of the checkpoint. Fidelity tests read sources by an independent path (regex over rendered text vs `json.load` of the source), never by calling the renderer under test.

### Wording sweeps (Pitfall 4)
**Source:** `hygiene_problems`, `BARE_WORD` `(?i)\bsupported\b`, `hayes_ems_value_problems` patterns (`"not_applicable_rule"\s*:\s*+(?!null)` etc.), `LIVE_PATH_GLOBS` includes `docs/demo3/*`.
**Apply to:** all Phase 38 files. Write `not_applicable_rule` only as a value string, never as a JSON key with a non-null value. Cite the profile as `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (path only; underscore defeats `\b`), never "supported". Avoid "certified"/"compliance" if `wording_problems` is reused.

### Discovery-glob avoidance
**Source:** `DISCOVERY_PATTERNS` in `tests/test_demo3_fixture_run_file_hygiene.py` 56-63 (`docs/demo3/FIXTURE_RUN_*`, `tests/demo3_fixture_run_*.py`, `tests/test_demo3_fixture_run_*.py`). Any Phase 38 file matching them fails `FILE_LIST_DIFFERS`. Never name a file `aa4_*`/`test_aa4_*` (AA4 network sweep).

### Consumption-record sweep and reach rules
**Source:** `tests/test_demo1b_consumption_record.py` (walks every `tests/**/*.py`): `monkeypatch` may only be a `def` parameter (use `patch = pytest.MonkeyPatch()` + `.undo()` as `test_demo3_fixture_run_comparison.py` does if a non-fixture patch is needed); do not write the literal consumption-record path or the run directory name in a tests file (build from fragments or cite only in markdown). Run `_reach_offenders({"x.py": src})` on each new tests file's text before committing.

### Line-length and lint
**Source:** `tests/test_lint_line_length_regression.py` (surface from `git ls-files`; carve-out set pinned exactly). Every line <= 100, LF, no tab, no wide character, break long string literals. Commit new tests before judging a full-suite GREEN. Lint only edited files; never repo-wide ruff, never `--fix`.

### Netblock
Every pytest invocation: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`. No network, no credential, no contact with any target repository.

## No Analog Found

| File / Element | Role | Data Flow | Reason |
|----------------|------|-----------|--------|
| AST reader for `demo1b_github_transport.py` allowlist | utility | transform | No committed code reads a module's constants by `ast`; use RESEARCH Pattern 1 prototype (measured) and add companion tests (no-network-import closure with planted `import urllib.request`; planted fifth pattern / `POST` changes the extraction; transport path + sha256 bound in the record) |
| Free-text (`Other`-as-ruled-value) grammar with quote-safe encoding | utility | transform | Both earlier gates treat `Other` as "not ruled" and cannot record `"` in notes; decide and pin in 38-03 before K (RESEARCH Pitfall 2 / Open Question 1) |
| `test_the_draft_amendment_is_not_applied_to_claude_md`, `test_claude_md_is_unedited_in_place` | test | transform | Only `test_demo1a_certification_gate_record.py:2634` asserts the "AGENT DRAFT -- NOT ADOPTED" heading in a packet; no "not applied" test exists. Design per RESEARCH Pattern 4 with in-memory negative controls |
| Pre-R "no ruling record while unperformed" test | test | structural | Not present in either earlier ruling-record test file; design per RESEARCH "Binding test skeleton" note |
| K-to-R no-tracking-write check | -- | -- | No test in either earlier gate; a named command in the plan task |

## Metadata

**Analog search scope:** `tests/demo3_*.py`, `tests/test_demo3_*.py`, `tests/suite_shards.json`, `docs/demo3/` (by RESEARCH inventory), CLAUDE.md, 38-CONTEXT.md, 38-RESEARCH.md.
**Files scanned:** 12 read in full or by targeted ranges (`demo3_w1_builder.py`, `demo3_ruling_builder.py`, `demo3_criteria_gate.py` lines 1-135, 304-335, 526-588, 1186-1617, `test_demo3_w1_request.py`, `test_demo3_criteria_ruling_record.py` 1-125 and 196-235, `test_demo3_criteria_gate.py` 388-421 and 592-641, `test_demo3_fixture_run_file_hygiene.py` 26-135, `demo3_fixture_run_hygiene.py`, `demo3_fixture_run_comparison_builder.py` 140-190, `test_demo3_fixture_run_comparison.py` 160-298, `suite_shards.json` greps).
**Pattern extraction date:** 2026-10-11
