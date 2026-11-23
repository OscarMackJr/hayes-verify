# Phase 62: Translation -- Dispatch Rule, ems_v2_run_records Builder & 2.0.3 Records File - Pattern Map

**Mapped:** 2026-11-22
**Files analyzed:** 14 new/modified (one existing file edited outside `.planning/`... two: `tests/suite_shards.json`, `tests/test_ems_v2_decision_reader_purity.py`)
**Analogs found:** 14 / 14 (1 role-match only: the staged JSON, whose byte form is anchored to `PINNED_APPLICABILITY_RECORDS.json`)

Interpreter for every command: `C:\temp\standars\hayes-verify\.venv\Scripts\python.exe` (`./.venv/Scripts/python.exe`), never bare `python`.
All excerpts below were read from the tree at HEAD `7594393b6d`. Line numbers are those of the analog file.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/ems_v2_run_records.py` | service (pure translator) + thin writer | transform (bytes-in/bytes-out), file-I/O only in writer | `src/hayes_verify/ems_v2_decision_reader.py` | exact (same pure-core + thin-loader shape, D61-04/05) |
| `docs/ems_v2/ems_v2_run_records_2_0_3.json` (staged, name is Claude's discretion; keep `ems_v2_` prefix) | data / generated artifact | batch (derived once, re-derived by a test) | `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` (byte form) | role-match |
| `tests/test_ems_v2_run_records.py` | test | transform + byte re-derivation | `tests/test_run_service_applicability_pin.py` (staged-bytes pin) + `tests/test_ems_v2_decision_reader.py` (in-memory inputs) | exact (composite) |
| `tests/test_ems_v2_run_records_purity.py` | test (purity / sweeps / hygiene) | static analysis | `tests/test_ems_v2_decision_reader_purity.py` | exact |
| `tests/test_ems_v2_decision_reader_purity.py` (one assertion, `:240`) | test (edit) | static analysis | itself | exact (R62-02 minimal widening) |
| `tests/suite_shards.json` (row adds, shard-3) | config / manifest | row-insert | commits `4b01d7bb52`, `e76eff2c36`, `75980ad9d9` (R59-01/R59-03 rows) | exact |
| `.planning/v6.5-DISPATCH-RULE.md` | planning record | governance | `.planning/v6.4-DISPATCH-RULE.md` | exact |
| `62-DISPATCH-CHECK.py.txt` | script (committed check, `.py.txt` so pytest/ruff skip it) | batch / git read | `59-DISPATCH-CHECK.py.txt` | exact (adapt D1, D2, D3, D4, D5, D7, D9) |
| `62-WREG-BASELINE-RUN.txt` | planning record | batch (pytest output captured) | `59-EREG-BASELINE-RUN.txt` | exact |
| `62-WREG-COMPARE.py.txt` (copy, own baseline pin) | script | batch compare | `59-EREG-COMPARE.py.txt` | exact |
| WREG phase-end run record + result md | planning record | batch | `59-EREG-PHASE-END-RUN.txt`, `59-EREG-RESULT.md` | exact |
| ROADMAP.md / REQUIREMENTS.md amendment inserts (D62-01, D62-03) | planning edit | byte-level insert | memory notes on CRLF; no code analog | no analog (use RESEARCH Pitfall 9) |
| plan files `62-NN-PLAN.md` `## Permitted paths (v6.5 dispatch rule)` section | planning record | governance | `59-0N-PLAN.md` sections per v6.4 rule | exact |

---

## Pattern Assignments

### `src/hayes_verify/ems_v2_run_records.py` (service, transform)

**Analog:** `src/hayes_verify/ems_v2_decision_reader.py` (1079 lines)

**Module docstring** (lines 1-18). The hygiene test pins the first line as `src/hayes_verify/<module>.py --`:
```python
"""
src/hayes_verify/ems_v2_decision_reader.py -- the EMS 2.0.3 decision reader (plan 61-01, EREAD-01).
...
The core is a pure function over bytes (D61-04); only `load_inputs` touches the filesystem. On any
shape problem the whole read is refused with every problem listed, and no row is returned (D61-05).
The module is not wired into any evaluator, profile, run service or CLI (Q8). It rules on nothing.
"""
```
Copy: first line `src/hayes_verify/ems_v2_run_records.py -- ...`, same "pure core, thin writer, refuses whole" sentences. Do not use the 4-letter bypass token or the discovery tokens (`applicability` + `_state`, `live_` + `evaluat`) anywhere in the text, even in prose.

**Imports and constants** (lines 20-34). Use only `__future__`, `hashlib`/`json`, `pathlib`, `typing`, `collections` plus the reader. No `run_service_*`, no `sys`, `os`, `argparse`, `print`, `open`:
```python
from __future__ import annotations

import hashlib
import json
from collections.abc import Callable
from pathlib import Path
from typing import Final, NamedTuple

AUTHORITY_PATH: Final[str] = "docs/ems_v2/ems_v2_applicability_authority_2_0_3.json"
```
Builder adds `from hayes_verify.ems_v2_decision_reader import (DecisionRead, DecisionReaderRefusal, ReaderInputs, blob_id, load_inputs, parse_inputs, read_decisions)` (the exact first-party import form; the purity test must expect closure `{ems_v2_decision_reader, ems_v2_run_records}`).

**Refusal-exception pattern** (lines 108-113). Copy for `RunRecordsRefusal(ValueError)` with `problems` tuple:
```python
class DecisionReaderRefusal(ValueError):
    """The read is refused; `problems` lists every problem found (D61-05)."""

    def __init__(self, problems: list[str] | tuple[str, ...]) -> None:
        super().__init__("; ".join(problems))
        self.problems: tuple[str, ...] = tuple(problems)
```

**Typed rows** (lines 116-155): `NamedTuple` for `ReaderInputs`, `Parsed`, `Decision`, `DecisionRead`. Builder consumes `Decision.control_id, decision_state, result, resolution_condition` and `DecisionRead.authority_blob`. `DecisionRead._replace(decisions=...)` is how tests build non-APPLICABLE inputs.

**Whole-input refusal, then read from one parse** (lines 965-1019, `read_decisions`):
```python
parsed, problems = _checked(inputs)
if problems or parsed is None:
    raise DecisionReaderRefusal(problems)
```
Builder: call `read_decisions(inputs)` first (it raises on any DR rule), then `parse_inputs(inputs)` (lines 259-286, returns `(Parsed | None, problems)`) for `Parsed.doc["controls"][i]["unresolved_reason"]` / `["required_non_repository_authority"]`. `parse_inputs` does not run DR rules, and the reader does not type-check those two fields, so the builder must itself refuse a non-str / empty value. Collect every problem, then raise once.

**Thin loader / writer** (lines 1070-1079): the only filesystem touch, pathlib only:
```python
def load_inputs(repo_root: Path) -> ReaderInputs:
    """The thin loader (D61-04): the four files' bytes, read through pathlib only."""
    return ReaderInputs(
        authority_bytes=(repo_root / AUTHORITY_PATH).read_bytes(),
```
Writer shape (RESEARCH Pitfalls 2 and "Append script truncates before encode"): encode fully first, refuse before touching the path, then `Path.write_bytes`. Entry: `if __name__ == "__main__": write_staged(Path(__file__).resolve().parents[2])`. No `EXIT_*` int constant (collected across all src by `test_run_service_entry_gates.py:303-321, :681-688`). A refusal raises, so the process exits non-zero on its own.

**Serialiser** (copy exactly; pinned equal to `run_service_request.canonical_text`, `src/hayes_verify/run_service_request.py:277-279`):
```python
def canonical_text(document: object) -> str:
    """`json.dumps(indent=2, sort_keys=True)` plus one LF: the form of `serialize_record`."""
    return json.dumps(document, indent=2, sort_keys=True) + "\n"
```
Builder local copy: `(json.dumps(records, indent=2, sort_keys=True) + "\n").encode("utf-8")`. Do not import `run_service_chain` or `run_service_request` (trips `_entry_reach` / `_entry_rebinding` sweeps). A test pins equality with both.

**Pre-registered ground truth for the plan** (RESEARCH Q1, measured independently): staged file 15340 bytes, sha256 `f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6`; 21 records; 18 x (`NO_RULE_WILL_BE_PUBLISHED`,`ALWAYS`), 3 x (`RULE_PUBLISHED`,`ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`) = `EMS-CTRL-030/-039/-052`; v1 vs 2.0.3 differ in exactly `applicability`, `applicability_rule_citations`, `code`, `resolution_basis`.

**Record shape to emit** (v1 record, `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, EMS-CTRL-009) with 2.0.3 values:
```json
"EMS-CTRL-009": {
  "applicability": "APPLICABLE",
  "applicability_rule_citations": [{"blob": "e8637ed0aa94f616be1edcb96edb65a4d5a6843e",
     "ems_commit": "1544dc19ba235d732c832d1651895550ed5a265d",
     "path": "registry/archive_assessment_applicability_authority_v2.json"}],
  "applicability_source": "EMS_AUTHORITY", "code": "RESOLVED_APPLICABLE",
  "control_id": "EMS-CTRL-009",
  "ems_required_non_repository_authority": "REPOSITORY_CONTENT_ONLY",
  "ems_unresolved_reason": "CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED",
  "resolution_basis": {"decision_state": "NO_RULE_WILL_BE_PUBLISHED", "resolution_condition": "ALWAYS"}
}
```
Gate 1 (`src/hayes_verify/demo3_control_evaluators.py:256-344`, byte-pinned, read only) accepts the 8-key set; it does not inspect `resolution_basis` or the two `ems_*` fields.

**Refusal guard as a named module-level function** so the disarm in the load-bearing test is a one-line setattr (RESEARCH Pattern 2): e.g. `_non_applicable_problems(decisions, ids) -> list[str]`, called by `translate`. Hold the two 40-hex constants (`EMS_COMMIT`, `EXPECTED_BLOB`) as the only hex literals.

---

### `tests/test_ems_v2_run_records_purity.py` (test, static analysis)

**Analog:** `tests/test_ems_v2_decision_reader_purity.py` (371 lines). Import its helpers rather than copying (`from test_ems_v2_decision_reader_purity import environment_reach, sweep_findings, ENV_NAMES, PLANTED_IMPORTS`), as that file itself does for `purity` and `crash`.

**Imports pattern** (lines 33-46):
```python
import ast, json, re, urllib.request
from pathlib import Path
from typing import Final
import pytest
import test_aa4_launcher_purity as purity
import test_run_service_crash_matrix as crash
import hayes_verify.ems_v2_decision_reader as reader
```

**Constants** (lines 48-54, 71-77) -- change `MOD`, `MOD_NAME`; `ALLOWED` must add `"hayes_verify"` because `import_closure` adds the top name whenever a first-party import exists:
```python
MOD: Final[str] = "src/hayes_verify/ems_v2_decision_reader.py"
ALLOWED: Final[frozenset[str]] = frozenset(
    {"__future__", "typing", "collections", "json", "hashlib", "pathlib", "jsonschema"}
)
```
Builder: `ALLOWED = {"__future__", "typing", "collections", "json", "hashlib", "pathlib", "jsonschema", "hayes_verify"}` plus a small helper (reuse `purity._targets`) asserting the first-party targets are exactly `{hayes_verify.ems_v2_decision_reader}` and a planted `import hayes_verify.run_service_chain` violator proving that leg load-bearing.

**Allowlist leg** (lines 84-92, 190-220): `allowlist_problems` via `purity.import_closure(source, module_name)`; planted violators written to `tmp_path`, each asserting exactly one problem and a regex.

**Environment-name leg** (lines 95-113, 223-235): `environment_reach(tree)` and its in-memory plants. Reuse unchanged.

**Crash-matrix sweep leg** (lines 131-151, 260-290): `sweep_findings(text)` over the module text and `PLANTED_SWEEPS` proving each helper fires. Run it pre-commit (the real tracked-src sweeps need the builder committed first, RESEARCH Pitfall 5).

**Hygiene leg** (lines 154-187, 292-314): copy `hygiene_problems` but write a builder-specific version. Differences: (1) first-line check uses the builder's `MOD`; (2) the `HEX40.search(text)` rule at :170-171 must become "exactly the two pinned literals" (the builder legitimately holds the commit and the blob); (3) keep token / symbol / ascii / cr / tab / length(100) / bypass. Load-bearing variants as in :296-314, one problem per kind.

**Not-wired leg: do not copy** `test_no_other_src_module_names_the_decision_reader` into the builder test. The builder instead gets an analogous "no other src file names `ems_v2_run_records`" test (not required by the plan; if added, same `rglob` shape as lines 116-128, with a tmp-tree load-bearing leg as 244-257).

**Test-source hygiene** (lines 367-371):
```python
def test_the_module_never_bypasses_a_check() -> None:
    source = Path(__file__).read_bytes().decode("utf-8")
    tokens = ("pytest." + "sk" + "ip", "sk" + "ipif", "importorsk" + "ip", "x" + "fail")
```
Write tokens split like this so the test file does not contain them.

---

### `tests/test_ems_v2_decision_reader_purity.py` (R62-02, one-assertion widening)

**Analog:** itself. Current lines 238-241:
```python
def test_no_other_src_module_names_the_decision_reader() -> None:
    hits, scanned = files_naming_the_reader(REPO_ROOT / "src")
    assert hits == [MOD], hits
    assert scanned >= 80, scanned
```
Ruled change (R62-02): only `hits == [MOD]` becomes an exact list `hits == [MOD, "src/hayes_verify/ems_v2_run_records.py"]` (sorted order: `ems_v2_decision_reader.py` < `ems_v2_run_records.py`). No prefix, no pattern, every other byte of the file stays. `test_the_not_wired_walk_is_load_bearing` (:244-257) plants a third importer and must still go red, so keep it untouched; it uses a tmp tree and already proves the exact-list shape. Commit with the builder (same commit as the file that causes the red) so no phase-end commit is red. Edit only this line; byte-compare before and after.

---

### `tests/test_ems_v2_run_records.py` (test, transform + byte re-derivation)

**Analog A:** `tests/test_run_service_applicability_pin.py` (lines 22-112) for the staged-bytes pin shape.

Imports and constants (lines 22-53):
```python
from __future__ import annotations
import copy, hashlib, json
from pathlib import Path
from typing import Final
import pytest
import hayes_verify.demo3_control_collectors as collectors
import hayes_verify.demo3_control_evaluators as evaluators
import hayes_verify.run_service_chain as chain
from hayes_verify import demo3_fixture_run, fixture_package_launcher
from hayes_verify.run_service_request import (APPROVED_CONTROL_IDS, ...)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PINNED_RECORDS_SHA256: Final[str] = (
    "149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d"
)
PINNED_RECORDS_LENGTH: Final[int] = 13711
```
(Tests may import `run_service_*`; only `src/ems_v2_run_records.py` may not. Check the crash-matrix test-side sweeps are src-only before relying on it; they are.)

Digest and byte-form test (lines 72-83) -- copy into `test_the_staged_records_equal_a_fresh_derivation` with `STAGED_SHA256 = "f1570977fa...ccc6"`, length 15340:
```python
data = _pinned_bytes()
assert hashlib.sha256(data).hexdigest() == PINNED_RECORDS_SHA256
assert chain.sha256_hex(data) == PINNED_RECORDS_SHA256
assert len(data) == PINNED_RECORDS_LENGTH
assert b"\r" not in data
assert chain.record_bytes(json.loads(data.decode("utf-8"))) == data
changed = bytearray(data); changed[len(changed) // 2] ^= 0x01     # in memory only
assert hashlib.sha256(bytes(changed)).hexdigest() != PINNED_RECORDS_SHA256
```
Citation/stamp/ids test (lines 86-108) -- copy with the 2.0.3 triple instead of `CONFIRMED_*`:
```python
assert len(records) == 21
assert sorted(records) == sorted(APPROVED_CONTROL_IDS)
assert list(records) == [binding[0] for binding in collectors.CONTROL_BINDINGS]
for control_id, record in records.items():
    assert record["applicability_source"] == evaluators.EMS_AUTHORITY, control_id
    assert record["applicability_rule_citations"] == wanted, control_id
assert demo3_fixture_run.document_kind_of(records) == demo3_fixture_run.PACKAGE_KIND
other = copy.deepcopy(records); other[first]["applicability_rule_citations"][0]["blob"] = "0" * 40
```
Do not copy `fixture_package_launcher._citations_bound(records) is True`: it is v1-bound (`resolution.CONFIRMED_EMS_PIN` 62a8955) and would be False for the 2.0.3 records (RESEARCH Pitfall 10). Do not copy the `resolved_records` fixture (reads sibling `../ems`, ~62 s); the re-derivation here is offline via `reader.load_inputs(REPO_ROOT)`.

**Analog B:** `tests/test_ems_v2_decision_reader.py` for building in-memory inputs. Reuse `_with_doc` / `_with_record` / `real_inputs` (lines 105-127), importing them or re-declaring them; they recompute the sidecar:
```python
def _with_doc(inputs: Inputs, edit: Edit) -> Inputs:
    """The copy edited in memory, re-serialised, with the sidecar recomputed for the new bytes."""
    doc = json.loads(inputs.authority_bytes)
    edit(doc)
    data = (json.dumps(doc, indent=2, sort_keys=True) + "\n").encode("utf-8")
    sidecar = (git_blob_id(data) + "\n").encode("ascii")
    return _with_bytes(inputs, authority_bytes=data, sidecar_bytes=sidecar)
```

**D62-02 load-bearing refusal leg** -- pattern from `tests/test_ems_v2_decision_reader_purity.py:357-364`:
```python
with monkeypatch.context() as patch:
    patch.setattr(reader, "_reference_problems", lambda schema: [])
    reader.reader_problems(remote)
    assert calls == [...]
problems = reader.reader_problems(remote)      # restored: refuses again
assert any(problem.startswith("DR15:") for problem in problems), problems
```
Apply as RESEARCH Pattern 2: `test_a_non_applicable_decision_never_yields_resolved_applicable` (armed refuses for each of `NOT_APPLICABLE`, `APPLICABILITY_UNRESOLVED`), `test_the_non_applicable_refusal_is_load_bearing` (disarm `_non_applicable_problems` in memory with `with monkeypatch.context() as patch:`; forbidden `RESOLVED_APPLICABLE` appears; restore refuses again). Never `as monkeypatch` (consumption-record sweep `test_demo1b_consumption_record.py:925, :960`), never an on-disk disarm.

**Other named tests the plan's threat_model should cite** (RESEARCH Security table): `test_the_staged_records_equal_a_fresh_derivation`, `test_the_pin_record_literals_match_the_builder_constants` (pins commit/path/blob against `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` bytes), a `resolution_basis` key-set test (`{"decision_state","resolution_condition"}`, counter equals the 18/3 pairs), serialiser equality (`rr bytes == chain.record_bytes(x) == request.canonical_text(x).encode()`), a Gate 1 predicates test (`_applicability_malformed/_unstamped/_not_resolved` all False for all 21), a writer-refuses-before-write test (tmp_path, nothing created on refusal), and a live-v1-file-untouched check.

Line length 100 (E501 gate `tests/test_lint_line_length_regression.py`); split hex literals across lines.

---

### `tests/suite_shards.json` (R62-01 row adds)

**Analog:** shard-3 rows added by 61-01, 61-02, 61-03 (`75980ad9d9`, `e76eff2c36`, `4b01d7bb52`); current lines 110-116:
```json
        "tests/test_ems_v2_decision_reader.py",
        "tests/test_ems_v2_decision_reader_purity.py",
        "tests/test_ems_v2_decision_view.py",
        "tests/test_ems_v2_pin_copy.py",
        "tests/test_ems_v2_target_classification.py",
        "tests/test_ems_v2_target_questions.py",
        "tests/test_ems_v2_verify_record.py",
```
Each new test file = exactly one added line at 8-space indent (`ROW_INDENT = "        "`), trailing comma, inserted at its sorted place in `shard-3`, in the same commit as the file, with no other byte changed. `tests/test_ems_v2_run_records.py` and `tests/test_ems_v2_run_records_purity.py` sort between `..._pin_copy.py` and `..._target_classification.py` (index 43; mid-list, so no previous-line comma change, avoiding the R59-03 end-of-list trap). Do not name a new test so it sorts after `tests/test_ems_v2_verify_record.py`. Insert helper to copy (check script, `59-DISPATCH-CHECK.py.txt:794-805`):
```python
def insert_row(raw: bytes, shard: str, row: str) -> bytes:
    lines = raw.split(b"\n")
    name_i = lines.index(f'      "name": "{shard}",'.encode("utf-8"))
    open_i = lines.index(b'      "files": [', name_i)
    close_i = lines.index(b"      ],", open_i)
    entries = [lines[i].strip().rstrip(b",").strip(b'"').decode("utf-8") for i in range(open_i + 1, close_i)]
    pos = sum(1 for e in entries if e < row)
    if pos >= len(entries):
        raise ValueError(f"sorted place of {row!r} is the end of {shard}")
```
Use it (or the same logic via byte-level Python) to write the edit; do not use the Edit tool on this file without verifying bytes. Companion tests: `tests/test_suite_shard_partition.py:338, :392, :407` and `:126` (sortedness), `test_suite_shard_completeness.py`.

---

### `.planning/v6.5-DISPATCH-RULE.md` (planning record)

**Analog:** `.planning/v6.4-DISPATCH-RULE.md` (113 lines). Same section order:
1. Title + provenance paragraph (lines 1-8): "Written <date> by an agent (plan 62-NN Task N, WGOV-01) from ... It records those rulings and adds none. It applies to milestone v6.5 only. `.planning/v6.4-DISPATCH-RULE.md` applies to v6.4 only and is not re-adopted. Every v6.5 executor dispatch prompt cites this file by its path."
2. One section per ruling, each `## <id> -- <title>` with `**Question as asked:**`, `Option selected (verbatim), with the description it was offered with:` and `Free-text notes: none` (lines 10-56). Rulings to quote: v6.5 start rulings Q2 and Q7 (from `.planning/v6.5-MILESTONE-START-RULINGS.md`), R62-01, R62-02, R62-03 (from `62-RULINGS-PLAN.md`; the question text is already verbatim there), and the D62-01 / D62-03 amendments citing `62-CONTEXT.md` (D62-03 requires the rule to record both).
3. `## The v6.5 rule` (lines 62-78): seam list from REQUIREMENTS.md "Seam", "new" defined against the v6.5 base `f46c390cc9...` (full sha from `git rev-parse f46c390cc9` at planning time; derivation: the opening commit by analogy with v6.4's `2237ab9d23`, verified no non-`.planning/` change since), new files carry an `ems_v2_` prefix, the six seam test files of R62-03, the R62-01 shard-row exception, `scripts/` never written, and a stop sentence modelled on :78.
4. `## Baseline` (lines 80-84): WREG-01 baseline measured and committed before the first non-`.planning/` add.
5. `## Plan section format` (lines 86-98): heading `## Permitted paths (v6.5 dispatch rule)` then six lines `- src/: `, `- schemas/: `, `- tests/: `, `- docs/: `, `- scripts/: ` (always `none`), `- .planning/ (only these): `; union equals frontmatter `files_modified`; plan cites the rule; check script path.
6. `## Agent reading, not a ruling` (lines 100-113): label agent readings as such (e.g. WREG Run B watchlist is an agent choice; protected-worktree undo is hand re-write only).

Edits to ROADMAP.md / REQUIREMENTS.md for the amendments are insert-only byte-level (CRLF plus two bare CRs in ROADMAP; `Edit` normalises LF lines). Write a Python script with the Write tool, compare raw bytes before/after.

---

### `62-DISPATCH-CHECK.py.txt` (committed check script)

**Analog:** `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt` (1426 lines). Copy the architecture, adapt constants and legs. Run as `./.venv/Scripts/python.exe -B <file> [--end <rev>] [--self-test]`; prints `PLANS n`, `PROBLEM ...`, `PROBLEMS k`, exits 0 only at zero.

**Constants to re-point** (lines 37-103):
```python
ROOT = Path(__file__).resolve().parents[3]
PH = ".planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file"
RULINGS = ".planning/v6.5-MILESTONE-START-RULINGS.md"
RULINGS_PLAN = PH + "/62-RULINGS-PLAN.md"
RULE = ".planning/v6.5-DISPATCH-RULE.md"
BASE = "<full sha of f46c390cc9>"
HEADING = "## Permitted paths (v6.5 dispatch rule)"
PLAN_RE = re.compile(r"^\.planning/phases/(62|63|64)-[^/]*/[0-9]{2}-[0-9]{2}-PLAN\.md$")
MANIFEST = "tests/suite_shards.json"
EMS_ROW_RE = re.compile(r"^tests/test_ems_v2_[a-z0-9_]+\.py$")
RULED_SHA256 = {...}  # pre-registered by the planner for Q2, Q7, R62-01, R62-02, R62-03 (+ amendments)
```
Keep `DIR_PREFIXES`, `PATH_LIST_RE`, `PATH_SEGMENT_RE`, `WHOLE_PATHSPEC`, `ROW_INDENT`, the `_g(off, sid)` sub-rule gate, `git()` helpers (env stripped of `GIT_*`), `show_at`, `blob_id`, and the strict self-test (armed / disarm that sub-rule only in memory / restore; COVERAGE requires a mutant for every sub-rule id in `SUBRULES`, `UNREACHABLE` documents the exceptions).

**Legs that change semantics for v6.5** (RESEARCH Q7, Pitfall 3):
- D1/D2: re-pin ruled text by sha256 (D1.pin) and the new rule contents; labels = the v6.5 option labels verbatim.
- D4/D5/D9: replace the v6.4 "new files only, `Q9_GLOBS`" logic with "an existing path may appear only if it is in the seam list (the three files, the six tests of R62-03, `tests/test_ems_v2_decision_reader_purity.py`, `tests/suite_shards.json` row-add only); a new path must carry an `ems_v2_` basename prefix". Check "every plan carries a permitted-paths section" and "every existing-file path listed lies inside the seam".
- D7 (manifest, R62-01): do NOT reuse `leg_d7` unchanged. Its stripping, lines 631-640, removes every row matching `EMS_ROW_RE`, but the v6.5 base manifest already holds the seven v6.4 `tests/test_ems_v2_*` rows, so the stripped manifest would differ from base:
  ```python
  for f in shard["files"]:
      if isinstance(f, str) and EMS_ROW_RE.match(f):
          removed.append((shard["name"], f))
  ```
  Adapt: `new_rows = rows(rev) - rows(base)`; each new row must match `EMS_ROW_RE`; strip only those; compare to base as parsed object, as `json.dumps` string, and line by line (kept: `D7.object`, `D7.lines`, `D7.rowline` one line at `ROW_INDENT`, `D7.shard` == shard-3, `D7.sorted`, `D7.facts`, `D7.in_tree`, `D7.add_commit`, `D7.at_add`, `D7.at_parent`).
- D8: baseline record commit must be a strict ancestor of the first non-`.planning/` add (SC1); point at `62-WREG-BASELINE-RUN.txt`.
- Entry point `main` (lines 1404-1426) copy verbatim.

Naming it `.py.txt` keeps it out of pytest collection, the lint gate, and `tests/suite_shards.json`.

---

### `62-WREG-BASELINE-RUN.txt` and `62-WREG-COMPARE.py.txt`

**Analog:** `59-EREG-BASELINE-RUN.txt` (header per run) and `59-EREG-COMPARE.py.txt` (555 lines).

Baseline record header (first 11 lines of `59-EREG-BASELINE-RUN.txt`):
```
# record: EREG-01 baseline (plan 59-02, Q11); written by code from pytest's own output; rules on nothing
# watchlist: run B is an agent choice (planner), not a ruling
# run: A
# command: ./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_run_service_pins.py ...
# run_commit: 4bb17d4313789856ac8ffb3ace0a8f7509944df5
# date: 2026-11-20
# window_utc: 2026-11-21T00:05:42Z 2026-11-21T00:15:56Z
# worktree_diff_names: 9 CLAUDE.md examples/pilot_request.json ...
# worktree_diff_sha256: d84eeab9...
# kernel_power_506_507: none
# pytest_exit: 0
PASSED tests/test_run_service_pins.py::test_the_pinned_set_is_enumerated_by_glob_and_is_not_vacuous
```
then one `OUTCOME nodeid` per node from `-rA`, then `# final:`. Run A = D62-05 minimum (all `tests/test_run_service_*.py`, `tests/test_run_service_pins.py`, `test_run_service_applicability_pin.py`, demo3 evaluator tests, the seven `tests/test_ems_v2_*.py`); Run B = sweep watchlist, labelled agent choice (RESEARCH Q9). Capture with the venv interpreter only, in the background (`run_in_background`), one pytest process at a time, check Kernel-Power 506/507 around the window, never pass `--basetemp` (guard hook denies it). Add the non-pytest WREG part: `git diff --quiet <base> -- 'src/hayes_verify/aa4_*.py' ... .gitignore` and its exit code in the record.

Compare script: copy, then edit only the pin (lines 59-62):
```python
PHASE59_PIN = {"runs": ("A", "B"), "uncompared": ("C",),
               "baseline_sha256": "a6e2926d17e58b3e8c35f8f875f78fabf69751a8860e9616f0f1b2bf0c7d93f7"}
```
-> `PHASE62_PIN` with the new baseline's sha256 (computed after the baseline is committed; the pin is a constant with "no option", see `parse_cli`, lines 503-529, which rejects any `--baseline-sha256`). CLI shape kept: `--baseline X --phase-end Y [--runs A,B] [--uncompared C]` or `--self-test`; exit 0 only for `CHANGES 0`. All findings per test go to the developer.

---

## Shared Patterns

### Pure core over bytes, thin filesystem edge
**Source:** `src/hayes_verify/ems_v2_decision_reader.py:1-18, :1070-1079`
**Apply to:** `ems_v2_run_records.py`
Only pathlib `read_bytes` / `write_bytes`; refuse the whole input listing every problem; no git, subprocess, env, network (SC4).

### Load-bearing leg, in memory
**Source:** `tests/test_ems_v2_decision_reader_purity.py:211-220, :227-235, :296-314, :317-364`
**Apply to:** every check in the two new test files
Plant a violator (tmp_path or `ast.parse` of a string), assert exactly one problem; disarm only the one rule via `with monkeypatch.context() as patch:`; restore and assert it refuses again. Never an on-disk disarm; never rebind `monkeypatch`.

### Crash-matrix and sweep avoidance (new `ems_v2_` module)
**Source:** RESEARCH Q5 table; `tests/test_run_service_crash_matrix.py:7830-7841, :8043-8067, :8862-8891`
**Apply to:** `ems_v2_run_records.py`, its tests, the staged JSON
No name/string `run_service_entry`, no `run_service_*` import; no `getattr/hasattr/setattr` with non-literal names, `globals()`, `__dict__`, string `builtins`, `inspect`; no `EXIT_*` int; no literal `applicability` + `_state`, `live_` + `evaluat`; no `demo3_*` tests-module stems and no `TEST_ONLY_` + `SEAM` string; lines <= 100; ASCII, LF only; do not give any new file an `aa4_/demo1a_/demo1b_/demo2_/demo3_` prefix (pinned set `test_run_service_pins.py:35-42, :103-107`). Staged file lives under `docs/ems_v2/`, never `schemas/`, `contracts/`, `generated/`.

### Serialisation
**Source:** `src/hayes_verify/run_service_request.py:277-279`, `run_service_chain.py:148-150`
`json.dumps(x, indent=2, sort_keys=True) + "\n"`, UTF-8, LF, one trailing LF.

### Threat-model rule (CLAUDE.md)
Every `mitigate` row in a plan's `<threat_model>` must name the enforcing test/command and the task that creates it. Suggested names are in RESEARCH "Security Domain" table; the not-wired row now cites R62-02's widened `test_no_other_src_module_names_the_decision_reader`. No `checkpoint:human-verify` is needed for D62-01..05, R62-01..03 (already given), but any new judgement (WREG outcome changes) goes to the developer per test.

### Environment invariants
**Source:** CLAUDE.md
Venv interpreter only; never `git clean/reset/stash/checkout --`; never `ruff check --fix` or repo-wide ruff (lint only edited files); commit with explicit paths (`gsd-sdk commit` with empty `--files` stages all of `.planning/`); `.gitignore` never edited; hand re-write is the only undo.

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| ROADMAP.md / REQUIREMENTS.md amendment text (D62-01 stamp, D62-03 stage-then-swap) | planning edit | byte-level insert | No code analog; follow RESEARCH Pitfall 9 (Python byte-level insert, raw-byte compare, CRLF and two bare CRs preserved). |
| Builder-specific hygiene function | test helper | static analysis | Reader's `hygiene_problems` hard-codes `MOD` and bans all 40-hex runs (:170); adapt per the purity section above. |
| `fixture_package_launcher._citations_bound` for 2.0.3 records | -- | -- | v1-bound and byte-pinned; do not use in Phase 62 tests (Phase 63 concern). |

## Metadata

**Analog search scope:** `src/hayes_verify/ems_v2_*.py`, `tests/test_ems_v2_*.py`, `tests/test_run_service_applicability_pin.py`, `tests/suite_shards.json`, `.planning/v6.4-DISPATCH-RULE.md`, phase 59 check/baseline/compare scripts, `src/hayes_verify/run_service_request.py`
**Files read directly:** 10 (plus RESEARCH.md's measured findings, cited, not re-measured)
**Pattern extraction date:** 2026-11-22
