# Phase 32: DEMO-1 Acceptance Certification - Pattern Map

**Mapped:** 2026-10-02
**Files analyzed:** 14 new or modified
**Analogs found:** 13 / 14 (one partial: the HEAD-injection patch has no existing test precedent)

All excerpts are from tracked files in this repository. Nothing here quotes any retained body, and nothing
was read from `evidence/` except key names already recorded in 32-RESEARCH.md. Line numbers drift, so each
excerpt also names its file and function. No pytest, ruff, git-mutating command, or `hayes_verify.demo1b_run`
invocation was run.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `tests/test_demo1b_live_package_replay.py` | test (replay driver) | batch / file-I/O (read sealed tree, write OS temp, byte compare) | `tests/test_demo1b_live_assessment_run.py::test_the_live_package_replays_from_retained_responses_alone` + `tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization` | role-match (composed) |
| `tests/test_demo1b_acceptance_packet.py` | test (builder, closed schema, render, sweeps) | transform | `tests/test_demo1a_certification.py` (render + no-score) and `tests/test_demo1b_live_assessment_package_schema.py` (closed-schema controls) | role-match (composed) |
| `tests/test_demo1b_acceptance_gate_record.py` | test (gate record family and acceptance record) | request-response (human checkpoint record) | `tests/test_demo1b_go_no_go_gate_record.py` | exact |
| `tests/demo1b_acceptance_builder.py` | utility (pure builder + renderer, tests-resident) | transform | `tests/demo1b_recorded_github.py` (placement and pins), `render_certification_markdown` in `tests/test_demo1a_certification.py` (renderer shape) | role-match |
| `tests/test_demo1b_phase30_governance.py` (additive edit) | test (governance pin) | config | its own `_SANCTIONED_TEST_HELPER_IMPORTS` rows added by 31-04 | exact |
| `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json` | record (digest-only measurement) | file-I/O | `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` | role-match |
| `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` | record (closed-schema document) | transform | `docs/demo1a/DEMO_1A_CERTIFICATION.json` | role-match |
| `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.md` | record (rendered view) | transform | `docs/demo1a/DEMO_1A_CERTIFICATION.md` | exact |
| `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json` | schema (closed) | config | `schemas/demo1b_live_assessment_package.schema.json` (`additionalProperties:false` shape) | role-match |
| `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.schema.json` | schema (closed) | config | same | role-match |
| `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.schema.json` | schema (closed, `if/then`) | config | same, plus the Phase 29 load-bearing-leg pattern | role-match |
| `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` (written only after the ruling commit) | record | CRUD (written once) | `.planning/v4.1-DEMO1B-CONSUMPTION.json` (closed, bound to commits) | role-match |
| `.planning/phases/32-.../32-CHECKPOINT-ACCEPTANCE-GATE.md` | checkpoint record | request-response | `31-CHECKPOINT-GO-NO-GO-GATE.md` | exact |
| `.planning/phases/32-.../32-ACCEPTANCE-PACKET-REVIEW.md` | review packet | request-response | `31-GO-NO-GO-PACKET.md` | exact |

## Pattern Assignments

### `tests/test_demo1b_live_package_replay.py` (test, replay driver)

**Analog A (mechanism):** `tests/test_demo1b_live_assessment_run.py::test_the_live_package_replays_from_retained_responses_alone`
(around line 253).

**Docstring with the netblock line** (module docstring, `test_demo1b_live_assessment_run.py` lines 14-17). The
pin `test_every_demo1b_test_file_names_the_netblock_flag` requires a docstring line whose stripped text starts
with `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`:
```python
Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_live_assessment_run.py
```

**Imports pattern** (same file, lines 19-47; trim to what is needed):
```python
from __future__ import annotations
import hashlib
import json
import sys
from pathlib import Path
from typing import Final
import pytest
from hayes_verify import demo1b_retained_response_replay_provider as replay_provider
from hayes_verify import demo1b_retained_response_writer as writer
```
Import no network-capable root (`subprocess socket http urllib requests httpx ftplib telnetlib smtplib asyncio
importlib`); that is the D30-07 gate over every `tests/test_demo1b_*.py`. `tempfile` and `tests/aa4_*` are not
in that set. For the real replay add `from hayes_verify import demo1a_git_reader` and
`from hayes_verify import demo1b_run` (see Analog B for how `demo1b_run` may be used).

**Core mechanism, with the netblock assertion first** (`test_the_live_package_replays_from_retained_responses_alone`):
```python
assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
...
replay = replay_provider.RetainedResponseReplay(root=first_root)
second_root = tmp_path / "run2"
second = acquisition.run_live_assessment(
    **_base_kwargs(tmp_path, run_root=second_root, fetch=replay)
)
assert second["exit_code"] == acquisition.EXIT_OK
first_bytes = (first_root / "package.json").read_bytes()
second_bytes = (second_root / "package.json").read_bytes()
assert first_bytes == second_bytes
assert replay.unconsumed_artifact_ids() == ()
```
This compares only `package.json`. D32-03 adds a comparison of every `RESP-nnnn.json` and `.body` under
`writer.RETAINED_RESPONSES_DIRNAME`. The retained-file loop in `test_every_raw_response_of_the_run_is_retained_under_the_run_directory`
shows the directory walk:
```python
retained_dir = resolved_root / "retained_responses"
record = json.loads((retained_dir / f"{artifact_id}.json").read_bytes().decode("utf-8"))
assert set(record) == set(writer.PROVENANCE_FIELDS)
body_path = (retained_dir / record["body_file"]).resolve()
```

**Small-builder pattern for the synthetic corpus** (`_base_kwargs`, lines 80-97). The unknown-keyword guard is
worth copying so a typo in an override cannot be silently ignored:
```python
unknown = sorted(set(overrides) - set(kwargs))
assert unknown == [], f"no such run_live_assessment parameter: {unknown}"
```

**Two-reading clock** (new; `run_live_assessment` calls the clock exactly twice, start and finish; sketch in
32-RESEARCH.md § Code Examples). The existing `double.fixed_clock` in `tests/demo1b_recorded_github.py`
returns one instant for both readings and is not enough for the strict identity of D32-19.

**Analog B (real-package route without `main`):** `tests/test_demo1b_run.py::test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization`
(around line 999):
```python
run_inputs = demo1b_run.build_run_inputs(
    fetch=fetch, clock=double.fixed_clock, run_root=tmp_path / "run"
)
result = demo1b_run.assess(run_inputs)
assert result["exit_code"] == 0
```
The replay swaps `fetch` for `RetainedResponseReplay(root=<sealed dir>)` and `clock` for the two-reading clock
returning the sealed start and finish instants. `build_run_inputs(*, fetch, clock, run_root)` and `assess`
are the only `demo1b_run` names the replay may call (`src/hayes_verify/demo1b_run.py::build_run_inputs`,
`::assess`). Never call `main`.

**HEAD injection (partial analog only).** `build_run_inputs` reads HEAD through
`demo1b_run._head_commit` -> `demo1a_git_reader.resolve_head_commit(repository_root=...)`, and
`demo1b_evidence_acquisition.py` line ~999 reads it again for `hayes_commit`. Both go through the one function in
`src/hayes_verify/demo1a_git_reader.py` (`resolve_head_commit(*, repository_root: Path) -> str`, line ~626).
The patch form is keyword-only:
```python
monkeypatch.setattr(
    demo1a_git_reader, "resolve_head_commit", lambda *, repository_root: SEALED_HAYES_COMMIT
)
```
There is no existing test that patches this function, so no tracked precedent exists for it (listed under
No Analog Found). The `monkeypatch.setattr(demo1b_run, "CONSUMPTION_RECORD_PATH", ...)` idiom in
`tests/test_demo1b_run.py::_redirect_the_authorization` (line ~919) is a precedent for monkeypatching, but it
patches `demo1b_run` and is not needed here. Read `SEALED_HAYES_COMMIT` and both instants from the sealed
package's `run_manifest`, and cross-check the start instant against `.planning/v4.1-DEMO1B-CONSUMPTION.json`
`started_at_utc`; do not type them.

**Skip only on absence** (Pattern 2, 32-RESEARCH.md; precedent `tests/test_aa4_real_evidence_checkpoint_record.py`
lines ~176-182 for `pytest.skip`). Keep `package_is_absent(path)` a pure function, unit-test it on a present
empty dir, a dir with only `package.json`, a file and a dangling link, and call `pytest.skip(PINNED_REASON)` as
the first statement of the one test, never inside a loop.

**OS-temp output, not `tmp_path`.** `pyproject.toml` pins `addopts="--basetemp=.pytest-temp"`, so `tmp_path` is
in-repo and persists. Precedent for an OS temp directory in `src/hayes_verify/demo1b_run.py::pre_request_refusal`;
use `tempfile.TemporaryDirectory(prefix="demo1b-replay-", ignore_cleanup_errors=True)` and assert after the
`with` block that the directory is gone.

**Reach-sweep rules to obey** (`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
rules in `_real_record_reach_problems`, `_indirect_reach_problems`, `_binding_reach_problems`):
- `_REAL_REACH_NEEDLES` (line ~402): no non-docstring string constant may contain, contiguously, the three needles
  built there. The file builds its own strings from fragments: `_RECORD_FILE_FRAGMENT = "CONSUMPTION" + ".json"`,
  `_MARKER_FILE_FRAGMENT = "AUDIT" + ".md"`, `_RUN_DIRECTORY_FRAGMENT = "demo1b-" + "riskmvp-"`. Do the same
  for the sealed path and for `.planning/v4.1-DEMO1B-` + `CONSUMPTION.json`. The go/no-go test does exactly
  this: `".planning/v4.1-DEMO1B-" + "CONSUMPTION.json"` (`PACKET_FRAGMENT_STATEMENTS`).
- `_REAL_PATH_ATTRIBUTES` (`CONSUMPTION_RECORD_PATH`, `V41_CLOSE_MARKER_PATH`, `V41_ARCHIVED_CLOSE_MARKER_PATH`,
  `RUN_DIRECTORY`) may not be call arguments or method receivers. Build the sealed path from literals and use the
  constant only as a comparison operand, as `_REAL_RUN_DIRECTORY` is held in that file.
- No name imported from the run module; `from hayes_verify import demo1b_run` then attribute access only.
- `_RUN_MODULE_BANNED_ATTRIBUTES = {"REPOSITORY_ROOT"}`: do not read `demo1b_run.REPOSITORY_ROOT`.
- Run `tests/test_demo1b_consumption_record.py` against each draft; its `_indirect_reach_problems` /
  `_binding_reach_problems` rules are not all derivable from reading.

**Never import `subprocess`** (D30-07). Git reads go through `hayes_verify.demo1a_git_reader`.

---

### `tests/test_demo1b_acceptance_packet.py` (test, transform)

**Analog A (closed-schema controls):** `tests/test_demo1b_live_assessment_package_schema.py`.

**Walkers to copy, not import** (importing a private helper adds a sibling-helper pin; copy by pattern). From
`_dict_node_paths`, `_inject_at`, `_schema_object_nodes`, `_open_object_problems` (lines ~183-242):
```python
def _dict_node_paths(document: object) -> list[tuple[object, ...]]:
    paths: list[tuple[object, ...]] = []
    def _walk(node: object, path: tuple[object, ...]) -> None:
        if isinstance(node, dict):
            paths.append(path)
            for key, value in node.items():
                _walk(value, path + (key,))
        elif isinstance(node, list):
            for index, item in enumerate(node):
                _walk(item, path + (index,))
    _walk(document, ())
    return paths

def _inject_at(document: dict, path: tuple[object, ...], key: str, value: object) -> dict:
    mutated = copy.deepcopy(document)
    target = mutated
    for segment in path:
        target = target[segment]
    target[key] = value
    return mutated

def _open_object_problems(schema: dict) -> list[str]:
    nodes = _schema_object_nodes(schema)
    if not nodes:
        return ["no object node"]
    return [f"object node without additionalProperties:false: {node!r}"
            for node in nodes if node.get("additionalProperties") is not False]
```

**Undeclared key at every object level** (`test_every_object_level_rejects_an_undeclared_key`, line ~587):
```python
paths = _dict_node_paths(base)
expected_count = serialize_record(base).encode("utf-8").count(b"{")
assert len(paths) == expected_count, (len(paths), expected_count)
for path in paths:
    mutated = _inject_at(base, path, "unexpected_extra_key", "intruder")
    errors = c.live_assessment_package_errors(mutated)
    assert errors, f"undeclared key accepted at {path or ('<root>',)}"
```
Use `Draft202012Validator(schema)` directly (the new schemas carry no `$ref`, so no registry is needed; the
Phase 29 `$ref` vacuity trap does not apply). The `{` count assertion is a good guard against a walker that
silently skips a node type.

**Load-bearing leg** (`test_every_object_schema_declares_additional_properties_false`, line ~600): delete the
constraint from an in-memory deep copy, observe the bad document accepted, and plant an open object to prove the
checker fires:
```python
without_additional_properties = copy.deepcopy(live_schema)
del without_additional_properties["$defs"]["run_manifest"]["additionalProperties"]
assert _open_object_problems(without_additional_properties) != []
with_planted_open_object = copy.deepcopy(live_schema)
with_planted_open_object["properties"]["planted"] = {"type": "object"}
assert _open_object_problems(with_planted_open_object) != []
assert _open_object_problems({}) == ["no object node"]
```

**`$id` hygiene** (`test_no_demo1b_schema_id_names_result_or_evidence`): keep every new `$id` free of the words
`result` and `evidence`, even under `docs/demo1b/`. That is cheap future-proofing against the DEMO-0 item-11
reclassification (32-RESEARCH.md Q4 row 13).

**Analog B (render equivalence):** `tests/test_demo1a_certification.py::render_certification_markdown` (line
~365) and `::_markdown_problems` (line ~503), with tests at lines ~803-855. The one renderer owns the view; the
test compares decoded text, not bytes, so CRLF settings do not matter:
```python
def _markdown_problems(view_text: str, record: dict) -> list[str]:
    expected = render_certification_markdown(record)
    if view_text == expected:
        return []
    expected_lines = expected.split("\n")
    view_lines = view_text.split("\n")
    for number, (want, got) in enumerate(zip_longest(expected_lines, view_lines), start=1):
        if want != got:
            return [f"line {number}: expected {want!r}, got {got!r}"]
    return []
```
Copy the "fires on an edit" controls from `test_the_markdown_problems_helper_fires_on_an_edit_anywhere` (appended
text and a mid-text one-character edit). Note the comment in `test_the_markdown_check_fires_on_an_edited_view`
that the older test was a tautology; the later helper test is the real one. Copy the later.

**Analog C (no-score check, to extend not duplicate):** `tests/test_demo1a_certification.py::test_the_certification_carries_no_aggregate_score`
(line ~782) and `_SCORE_WORD_RE` (line ~188):
```python
_SCORE_WORD_RE: Final[re.Pattern[str]] = re.compile(r"(?i)score|grade|rating|percent")
...
offending = [key for key in _walk_keys(record) if _SCORE_WORD_RE.search(key)]
assert offending == [], offending
assert "%" not in CERTIFICATION_JSON_PATH.read_text(encoding="utf-8")
assert "%" not in CERTIFICATION_MD_PATH.read_text(encoding="utf-8")
```
Re-declare the regex locally with the D32-08 vocabulary added (compliant, compliance, pass rate, certified).
Do not import it from a `test_demo1a_*` file. The packet must say "not a compliance claim", so the sweep needs a
pinned, counted exception list (the demo1a record carries `"not_a_compliance_claim": true`, line 21 of
`DEMO_1A_CERTIFICATION.json`, and its `opening_statement` carries "No aggregate score, grade or percentage
appears anywhere in this record"; so even the certified record trips its own vocabulary and the exceptions must
be counted, not waved through).

**Analog D (planted-slice control):** `tests/test_demo1b_live_assessment_run.py::_sweep_directory_for_token_leaks`
(line ~152) is the shape for the body-byte sweep. It returns `()` for "nothing scanned", and a companion test
(`test_the_token_sweep_fires_on_a_planted_token`) proves the non-empty case fires:
```python
paths = sorted(p for p in root.rglob("*") if p.is_file())
if not paths:
    return ()
```
Copy the discipline: a sweep that can pass vacuously needs a planted-violation control that always runs.

**Skip rule for the rebuild test** (D32-07): same `package_is_absent` predicate and pinned reason as the replay
test. Put the predicate and the reason string in `tests/demo1b_acceptance_builder.py` so both test files share
one definition (this adds `demo1b_acceptance_builder` to each test file's sibling-import pin).

**Pitfalls specific to this file:** the retained bodies embed their request `url` strings, so the packet must
carry artifact id, URL kind, status, byte count and body sha256 and no URL string (32-RESEARCH.md Pitfall 5).

---

### `tests/test_demo1b_acceptance_gate_record.py` (test, gate record family)

**Analog:** `tests/test_demo1b_go_no_go_gate_record.py` (19 tests, 837 lines). Copy structure; replace
constants.

**Imports** (lines 40-62). Reuse nine helpers imported unchanged from the Phase 27 test, the same set the Phase
31 file imports:
```python
from test_demo1a_certification_gate_record import (
    _item_sections, _option_lines, _question_item_sections, _record_asked_question,
    _record_offered_options_line, _ruling_body_problems, _synthetic_ruling_body,
    ruled_notes, ruled_selection,
)
from hayes_verify.demo1a_profile_consumption_gate import (
    NOT_YET_RULED_SENTINEL, ruling_record_problems,
)
```
Pin `{"test_demo1a_certification_gate_record"}` for this file in `_SANCTIONED_TEST_HELPER_IMPORTS`. The
Phase 31 file also imports `demo1b_run` for `STARTED_LABEL_TO_POINT`; Phase 32 has no such pin, so do not
import it.

**Constants block** (lines 76-179; pinned by the planner so nothing is reworded at ask time):
```python
ITEM_IDS: Final[tuple[str, ...]] = ("GO_NO_GO", "STARTED", "ID_LOOKUP")   # Phase 32: ("ACCOUNTED", "TRACEABLE", "ACCEPTANCE")
ITEM_HEADERS: Final[dict[str, str]] = {...}      # each <= 12 characters
ITEM_TITLES: Final[dict[str, str]] = {...}
QUESTIONS: Final[dict[str, str]] = {...}         # ends with "(<packet>.md § <ITEM>)"
OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {"ID_LOOKUP": ("Within amendment", "Outside amendment", "Not ruling now")}
OPTION_DESCRIPTIONS: Final[dict[str, dict[str, str]]] = {...}   # keyed item, then label
NEVER_AUTO_APPROVED_STATEMENTS: Final[tuple[str, ...]] = (
    "workflow.auto_advance", "workflow._auto_chain_active", "workflow.human_verify_mode",
    "D31-06", "halts and returns", "Committed alone, before any tracking write",
    "A partial ruling closes only what it covers",
)
PACKET_REQUIRED_HEADINGS / PACKET_REQUIRED_STATEMENTS / PACKET_FRAGMENT_STATEMENTS
```
Phase 32: three items each offering `("Meets", "Does not meet", "Not ruling now")` (D32-14), no label or
description carrying a preference. Replace `D31-06` with `D32-17` in the never-auto-approved list. Keep the
sentence `"Prepared by an agent. It rules on nothing."` in the required-statements list verbatim; the test
`test_checkpoint_packet_opens_prepared_by_an_agent_ruling_on_nothing` looks for it in the first paragraph.

**Grammar regexes redeclared locally** (lines 251-255):
```python
_ITEM_HEADING_RE = re.compile(r"^## (\S+) — ", re.MULTILINE)
_RULING_HEADING_RE = re.compile(r"^#{2,4} Developer Ruling[ \t]*$")
_ANY_HEADING_RE = re.compile(r"^#{1,6} ")
_PACKET_HEADER_LINE_RE = re.compile(r"^\s*(?:>\s*)?\*\*Header:\*\*\s*(.*)$")
```

**Record shape / asked-item checks** (`_record_shape_problems` line ~277, `_asked_item_problems` line ~294).
Copy as is; they iterate `ITEM_IDS`. The "Other without notes" rule and the "ruled but never asked" rule are the
D32-14 "Other records free text verbatim" behaviour:
```python
selected = selections.get(item_id)
if selected is not None:
    if not asked:
        problems.append(f"{item_id}: ruled but never recorded as asked")
    elif selected not in OFFERED_OPTIONS[item_id] and selected != "Other":
        problems.append(f"{item_id}: selection {selected!r} is not offered or Other")
    if selected == "Other" and not (notes.get(item_id) or "").strip():
        problems.append(f"{item_id}: selection 'Other' without free-text notes")
```

**Holds over unruled and ruled records** (32-RESEARCH.md Pattern 3, Q3b). Compute expectations from parsed
state. Verbatim from `test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled` (line ~604):
```python
selections = ruled_selection(text)
expected = {
    f"RULING_SECTION_NOT_YET_RULED: {index + 1}"
    for index, item_id in enumerate(ITEM_IDS)
    if selections.get(item_id) is None
}
assert set(ruling_record_problems(text)) == expected
```
Never assert the sentinel is present or count the unruled items. Build ruled variants with `_ruled_variant`
(line ~382, in memory only) and discard them.

**Skeleton record grammar** (the file to write, `31-CHECKPOINT-GO-NO-GO-GATE.md`). Per item:
```
## <ITEM> — <title>

**Presented in:** <packet>.md § <ITEM>

**Question as asked:** <QUESTIONS[item] verbatim, or NOT YET ASKED>

**Options offered, in order:** `Meets`; `Does not meet`; `Not ruling now`   (or NOT YET ASKED)

### Developer Ruling

NOT YET RULED      <- NOT_YET_RULED_SENTINEL; after the ruling, the three-line body below

**Option selected (verbatim):** "<label>"

**Free-text notes (verbatim):** none

**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on <date>; not relayed through any subagent.
```
(The in-memory builders `_synthetic_section` and `_synthetic_record`, lines ~339-364, show the unruled form.)
The test `test_checkpoint_record_names_every_item_exactly_once_in_order` also asserts `b"\r" not in raw_bytes`;
write the record LF-only.

**New tests this file adds beyond the Phase 31 family** (no analog; design from CONTEXT D32-13/15/16):
- `test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone`: exhaustive product of limb states,
  plus a mutant derivation that reads the limbs and a control proving the test fails on it.
- Acceptance-record negative controls and load-bearing legs: use the Phase 29 shape above (mutate a deep copy of
  a valid record; remove the constraint from an in-memory schema copy; observe the bad record accepted).
- Cross-binding to the ruling commit: any `git` read must go through `hayes_verify.demo1a_git_reader`
  (`read_commit(commit, *, repository_root)` returns `{"tree","parents","subject","committer_epoch"}`;
  `read_blob_bytes`, `is_ancestor`, `walk_blobs` also exist). No changed-paths-by-commit function exists, but
  `diff_tree_blobs(base_commit, target_commit, *, repository_root)` can derive the changed set from the ruling
  commit and its first parent. The `subprocess`-based `_git_blob`/`_git_show_bytes` in
  `tests/test_demo1a_certification.py` (lines ~212-230) are NOT usable from a demo1b-surface file (D30-07).
  `tests/test_demo1b_consumption_record.py` pins a `blob_at_commit` reader from
  `hayes_verify.demo1a_profile_consumption_gate` (`_BLOB_READER`, `_BLOB_READER_MODULE`, lines ~920-921) as a
  sanctioned way to read a blob at a commit; check it first.
- Both "record absent" and "record present" must hold (the legal state between the ruling commit and the record
  commit is no JSON file).

---

### `tests/demo1b_acceptance_builder.py` (utility, tests-resident, transform)

**Analog:** `tests/demo1b_recorded_github.py` for placement and constraints; `render_certification_markdown`
(`tests/test_demo1a_certification.py` line ~365) for the renderer shape.

**Docstring, imports and constants style** (`tests/demo1b_recorded_github.py` lines 1-31):
```python
"""Test double: ... 

Not a test file itself -- its name puts it on the D30-07 demo1b surface, so it must reach no
network-capable module (it does not: it imports only ... `copy`, `json`, `pathlib` and `typing`).
...
"""
from __future__ import annotations
import copy
import json
from pathlib import Path
from typing import Final

_FIXTURE_DIR: Final[Path] = Path(__file__).resolve().parent / "fixtures" / "demo1b" / "transport"
```
Note: only `tests/test_demo1b_*.py` files need the netblock docstring line
(`test_every_demo1b_test_file_names_the_netblock_flag` filters on that name prefix), but
`tests/demo1b_*.py` files still need an entry in `_SANCTIONED_TEST_HELPER_IMPORTS` and obey the
network-import gate. This helper has an empty import set of siblings, so its entry is `frozenset()`, like
`"tests/demo1b_recorded_github.py": frozenset()`.

**Pure helper style.** Functions return values, never write; the serializer is the repository's canonical one:
`json.dumps(obj, indent=2, sort_keys=True) + "\n"` (`tests/demo1b_recorded_github.py::body_bytes` line ~48 and
`test_a_recorded_live_run_writes_a_valid_live_package` line ~195). The sealed `package.json` re-serializes to
itself under this rule (32-RESEARCH.md Q1 table).

**Single renderer rule.** One function `render_packet_markdown(packet: dict) -> str`; the `.md` view is exactly
its output, joined with `"\n"` and compared as decoded text.

**Row-state helper** (32-RESEARCH.md § Code Examples; the three states follow D32-18):
```python
def row_state(predicted, observed, *, observable: bool) -> str:
    if not observable:
        return "NOT_CARRIED_BY_THE_PACKAGE"      # D32-18 wording; research used NOT_OBSERVABLE_IN_PACKAGE
    return "EQUAL" if predicted == observed else "DIFFERENT"
```
Condition codes come from `control_results[].rationale.condition_codes`, never from
`unresolved_conditions[].condition_code` (CONTEXT § Specific Ideas).

**Tree-listing derivation without emitting body content** (32-RESEARCH.md Q2c): parse the tree body in memory,
emit only booleans per ruled path, the entry count and `truncated`.

**Constraints:** no `subprocess`; no `os.environ`; no `print`; no `Path` write; no import from `hayes_verify.demo1b_run`
by name (a name import fails the reach sweep).

---

### `tests/test_demo1b_phase30_governance.py` (additive edit)

**Analog:** the rows 31-04 added to `_SANCTIONED_TEST_HELPER_IMPORTS` (lines ~241-275). Add rows in the same
commit that creates each new file, one row per file, additive only:
```python
    # Phase 31 (D31-03).
    "tests/test_demo1b_consumption_record.py": frozenset(),
    "tests/test_demo1b_run.py": frozenset({"demo1b_recorded_github"}),
    "tests/test_demo1b_go_no_go_gate_record.py": frozenset(
        {"test_demo1a_certification_gate_record"}
    ),
```
Phase 32 rows (the sets must equal the exact bare-name sibling imports each file makes):
```python
    # Phase 32.
    "tests/test_demo1b_live_package_replay.py": frozenset({...}),
    "tests/test_demo1b_acceptance_packet.py": frozenset({"demo1b_acceptance_builder"}),
    "tests/test_demo1b_acceptance_gate_record.py": frozenset(
        {"test_demo1a_certification_gate_record", ...}
    ),
    "tests/demo1b_acceptance_builder.py": frozenset(),
```
The enforcing test is `test_the_test_helper_imports_are_pinned` (line ~790):
```python
surface = {e for e in _derive_demo1b_surface() if not _is_demo1b_source_entry(e)}
assert surface == set(_SANCTIONED_TEST_HELPER_IMPORTS)
for entry, expected in _SANCTIONED_TEST_HELPER_IMPORTS.items():
    source = (REPO_ROOT / entry).read_text(encoding="utf-8")
    assert _sibling_test_helper_imports(source) == expected, entry
```
Because `surface` is derived by glob, the test goes red the moment a new `tests/test_demo1b_*.py` or
`tests/demo1b_*.py` file exists without its row. So each file and its row must land in the same commit, and two
plans must not both edit this one file in the same wave (serialize; 32-RESEARCH.md sequencing rule). Also
update the file's header comment, which says the Phase 29 files and `tests/demo1b_recorded_github.py` "are
read, never edited", only if the planner chooses; do not otherwise edit the file.

---

### `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json` (record, digest-only measurement)

**Analog:** `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`. Read-only; no certified DEMO-1A file is edited.

**Shape to mirror** (top-level keys and the first values, lines 1-20): `record_type` constant string,
`certifying_commit`, `measured_at_head` (40-hex), `preconditions{...}` with booleans and the porcelain count,
then a `replay{command, exit_line, output{...}}` group. Phase 32 swaps in the D32-02 fields:
`measured_at_head`, `command`, `exit_line`, `netblock: true`, `sealed_package_sha256`,
`replayed_package_sha256`, `package_bytes_equal`, `artifacts[12]{artifact_id, json_sha256, body_sha256,
replayed_json_equal, replayed_body_equal}`, `unconsumed_artifact_ids: []`, `consumed_artifact_count: 12`,
`identity_rule` (the D32-19 wording, verbatim), `injected_inputs` (names clock and HEAD), `output_sha256`.
Hex digests only, no bytes. The printed output must not contain HEAD or any volatile value, so a later re-run at
a different HEAD reproduces it byte for byte.

**Pin test** (D32-02): in `tests/test_demo1b_live_package_replay.py`, committed in the same commit as this
record (32-RESEARCH.md Pitfall 4). The DEMO-1A pin to copy is `test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
in `tests/test_demo1a_certification_gate_record.py` (currently one of the carried red tests, so use it as a
shape reference only, not a behaviour reference).

---

### `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` / `.md` / `.schema.json` (record, rendered view, closed schema)

**Analog:** `docs/demo1a/DEMO_1A_CERTIFICATION.json` and `.md`.

**Record conventions** (`DEMO_1A_CERTIFICATION.json` lines 20-21): an `opening_statement` string and a boolean
`"not_a_compliance_claim": true`. Phase 32 needs the same pair, plus a pinned statement that a green replay or exit 0
is not acceptance (T-32-01).

**No JSON schema file exists for the demo1a record** (it is validated by hand-written test code), so there is
no schema-file analog for the packet. Use the closed-object shape the demo1b contract schema uses
(`"additionalProperties": false` on every `"type": "object"`, no `$ref`) and prove it with the controls in the
`test_demo1b_acceptance_packet.py` section above.

**Canonical bytes:** `json.dumps(obj, indent=2, sort_keys=True) + "\n"`, LF only. The `.md` is the one renderer's
output; write it LF-only.

**Packet content rule (D32-05):** identifiers and digests only. No URL strings, no retained body, no file
content, no excerpt.

---

### `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.schema.json` and the record (closed schema with `if/then`)

**Analog for binding and closure:** `.planning/v4.1-DEMO1B-CONSUMPTION.json` (closed, `record_kind`,
`schema_version`, `ruling_record{commit, path}` nested object, `started_at_utc`, target block). Its
validating tests are in `tests/test_demo1b_consumption_record.py::test_the_record_names_the_authorization_the_target_and_the_start_instant`
(line ~131) with `_RECORD_KEYS` / `_TARGET_KEYS` (lines ~39-60) pinning the exact key sets.

**No analog** for the `if acceptance_state == ACCEPTED then ...` conditional constraint; the existing schemas
carry no `if/then`. See No Analog Found.

**Record-kind hygiene:** do not use `AUTHORIZATION_OF_RECORD` as a `record_kind` (DEMO-0 item 14).

---

### `.planning/phases/32-.../32-CHECKPOINT-ACCEPTANCE-GATE.md` and `32-ACCEPTANCE-PACKET-REVIEW.md`

**Analogs:** `31-CHECKPOINT-GO-NO-GO-GATE.md` (record) and `31-GO-NO-GO-PACKET.md` (packet).

**Record preamble paragraphs to reuse in kind** (31-CHECKPOINT-GO-NO-GO-GATE.md lines 1-50), each a bold-led
paragraph: what the record is; "Written by an agent; every unasked or unruled field is unruled on purpose";
"Only the orchestrator writes a ruling field, and only verbatim"; "Committed alone, before any tracking write";
"A partial ruling closes only what it covers"; "Never auto-approvable" (names `workflow.auto_advance`,
`workflow._auto_chain_active`, `workflow.human_verify_mode`; "An executor that reaches the checkpoint task halts
and returns; it does not call `AskUserQuestion` and it does not write to this file"). These strings are the ones
`NEVER_AUTO_APPROVED_STATEMENTS` checks, so they must appear in the Phase 32 record.

**Packet structure** (`31-GO-NO-GO-PACKET.md` headings, lines 15-308): opening paragraph
`**Prepared by an agent. It rules on nothing.**`; `**How to read it.**`; `**The item list, in the order asked:**`;
`**No option label carries a recommendation.**`; `**Independence.**`; `**The gate is reached, not performed, until
you rule.**`; `**Where the ruling is recorded:**`; then `## Already ruled, not asked again`, the evidence sections,
`## Questions as they will be asked` with one `### <ITEM>` per item holding `**Header:** <text>` (<= 12 chars),
one `## <ITEM>` section per item, and `## After the ruling`. For Phase 32 the evidence sections present the
packet, the replay record and the comparison rows as measured, and add no agent conclusion on any limb.

**Rulings carried into the packet as disclosures** (do not re-ask): D32-12's 2026-10-01 workflow-file ruling at
`1e53ee1c3b` with its stated limit; D32-18's "not carried by the package" ruling; D32-19's strict-with-disclosed-
injection ruling. These come from `32-CONTEXT.md`, with verbatim text in `32-DISCUSSION-LOG.md`.

---

## Shared Patterns

### Netblock docstring line
**Source:** `tests/test_demo1b_live_assessment_run.py` lines 14-17; enforced by
`tests/test_demo1b_phase30_governance.py::test_every_demo1b_test_file_names_the_netblock_flag`
(`_docstring_names_the_netblock_flag`, line ~557).
**Apply to:** each new `tests/test_demo1b_*.py` file.
```python
Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1b_<name>.py
```
The check is on the module docstring's lines, stripped, starting with the pinned prefix; a comment will not do.

### Netblock-installed assertion
**Source:** `test_the_live_package_replays_from_retained_responses_alone` first line.
**Apply to:** every test that replays or rebuilds.
```python
assert getattr(sys, "_hayes_verify_aa4_netblock_installed", False) is True
```

### Network-import confinement (D30-07)
**Source:** `tests/test_demo1b_phase30_governance.py::_NETWORK_CAPABLE_MODULES` (lines 31-46) and
`test_demo1b_network_capable_imports_are_confined`.
**Apply to:** all four new demo1b-named Python files. Forbidden roots: `subprocess socket http urllib requests
httpx ftplib telnetlib smtplib asyncio importlib`, plus relative imports and unparseable source. The sanctioned
offender set must stay exactly one entry (`demo1b_github_transport.py: urllib`). Read git through
`hayes_verify.demo1a_git_reader`.

### Pinned sibling-helper imports
**Source:** `_SANCTIONED_TEST_HELPER_IMPORTS` and `_sibling_test_helper_imports`.
**Apply to:** every new demo1b-named file (additive row, same commit).

### Reach sweep over every `tests/**/*.py`
**Source:** `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`.
**Apply to:** all new Python files in `tests/`. Build the sealed path and the consumption-record path from
fragments (`"demo1b-" + "riskmvp-"`, `"CONSUMPTION" + ".json"`); never pass `demo1b_run.RUN_DIRECTORY` or the
other real-path attributes as an argument or receiver; never call `demo1b_run.main`; never import a name from the
run module.

### Line length 100
**Source:** `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line`
and `::test_the_irreducible_line_exemptions_are_still_load_bearing` (pinned counts 16 and 9).
**Apply to:** every new tracked `.py`. No physical line over 100 columns, including a 64-hex digest literal
(put it on its own line with at most 8 columns of indent). Wrap long constants in parentheses as the Phase 31
file does for `QUESTIONS` and the `PACKET_REQUIRED_STATEMENTS` entries that span two strings:
```python
"If RiskMVP lacks any of the four files ..."   # split across adjacent string literals in parentheses
```
Run the line-length test after lint (project memory: ruff-clean is not the contract).

### Canonical JSON
**Source:** `tests/demo1b_recorded_github.py::body_bytes` and the writer.
**Apply to:** every committed JSON record and the builder.
```python
(json.dumps(body, indent=2, sort_keys=True) + "\n").encode("utf-8")
```

### Gate-record grammar and in-memory variants
**Source:** `tests/test_demo1b_go_no_go_gate_record.py` (`_synthetic_record`, `_ruled_variant`,
`_drop_item_section`) and the shared helpers from `test_demo1a_certification_gate_record`.
**Apply to:** `test_demo1b_acceptance_gate_record.py`, and any test of the acceptance record's relation to the
checkpoint. Variants are built in memory and discarded; no test writes the checkpoint or the acceptance record.

### Digest-only, no private content
**Source:** D32-05; the closed-key `PROVENANCE_FIELDS` (`src/hayes_verify/demo1b_retained_response_writer.py`);
`tests/test_aa4_run_record_sink.py` lines 94-103 (`_AUTHORIZED_PACKAGE_SHA256`,
`_AUTHORIZED_EVIDENCE_STATE_SHA256`).
**Apply to:** every committed record and every test output. The package digest constant
`7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e` is already pinned in that test; reuse the
value as a literal in the Phase 32 files rather than importing from it.

### Human-checkpoint discipline
**Source:** CLAUDE.md § Human checkpoints and `31-CHECKPOINT-GO-NO-GO-GATE.md` preamble.
**Apply to:** the checkpoint task. The executor writes an unruled skeleton and a review packet and halts; it never
calls `AskUserQuestion`, never writes a ruling field, and never records "accepted". The orchestrator asks one call
per item, records verbatim, and commits the checkpoint alone with explicit paths.

## No Analog Found

| File or behaviour | Role | Data Flow | Reason |
|-------------------|------|-----------|--------|
| Patching `demo1a_git_reader.resolve_head_commit` in a replay test | test seam | event-driven (monkeypatch) | No existing test patches it. The call site is `demo1b_run._head_commit` and `demo1b_evidence_acquisition` (`hayes_commit`), both through the one function. Use RESEARCH.md § Code Examples; confirm by running the synthetic-corpus mechanism test first. |
| Two-reading clock injected into the real-package replay | test helper | batch | Existing tests use `double.fixed_clock`, one constant for both readings. New helper per RESEARCH.md. |
| `if/then` conditional in a closed schema (acceptance state follows ACCEPTANCE item) | schema | config | No schema in `schemas/` or `docs/` uses `if/then`. The negative-control and load-bearing-leg method is copied from Phase 29; the conditional itself is new. |
| Test that `pytest.skip` is reachable only under an absence predicate (AST pin) | test | transform | The nearest precedent is `tests/test_demo1b_run.py` lines ~965-996, which detects conditional forms inside one named test function (`ast.If, ast.Try, ast.IfExp, ast.Return, ast.Match`), and `tests/test_aa4_real_evidence_checkpoint_record.py` lines ~176-182, which is a use of `pytest.skip`, not a pin on it. Adapt the first. |
| Gate item that cannot imply another (acceptance independent of the limbs) with a mutant derivation | test | request-response | The Phase 31 family proves item independence only for the parser (`test_checkpoint_parser_reads_exactly_the_unruled_items_as_not_yet_ruled`, one item ruled at a time). The exhaustive product and mutant control are new. |

## Governance Pins To Re-run After Each New File

Pre-registered from 32-RESEARCH.md Q4; one process at a time, backgrounded when over a minute, never piped:
`tests/test_demo1b_phase30_governance.py`, `tests/test_demo1b_consumption_record.py`,
`tests/test_lint_line_length_regression.py`, then per wave `tests/test_demo1a_profile_boundaries.py` (SEC-23-01
stays 44 because no `src/hayes_verify` module is added), `tests/test_aa4_run_record_sink.py`,
`tests/test_aa4_suite_credential_sweep.py`, `tests/test_demo1a_certification.py`, and every `tests/test_demo0_*.py`.
Do not edit `.gitignore`, any `schemas/demo1b_*`, any `docs/demo1a/*`, `tests/fixtures/demo1b/*`, or
`docs/demo1b/DEMO_1B_W1_PREDICTION.json`.

## Metadata

**Analog search scope:** `tests/test_demo1b_*.py`, `tests/demo1b_*.py`, `tests/test_demo1a_certification*.py`,
`src/hayes_verify/demo1b_run.py`, `demo1b_retained_response_replay_provider.py`, `demo1a_git_reader.py`,
`docs/demo1a/`, `.planning/phases/31-*`, `.planning/v4.1-DEMO1B-CONSUMPTION.json`.
**Files read:** 14 (several in part), plus 32-CONTEXT.md and 32-RESEARCH.md in full.
**Pattern extraction date:** 2026-10-02
