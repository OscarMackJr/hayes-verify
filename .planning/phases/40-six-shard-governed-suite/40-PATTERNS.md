# Phase 40: Six-Shard Governed Suite - Pattern Map

**Mapped:** 2026-10-13
**Files analyzed:** 17 (6 new Python/JSON/Markdown artifacts, 5 existing files edited, 2 documents, 4 records)
**Analogs found:** 15 / 17 (two have only partial analogs, see "No Analog Found")

All excerpts were read from the files at HEAD `348735c1c9` in this session (line numbers are the file's own). Nothing was run under pytest. Where RESEARCH.md already inventories an edit (E1-E10), this document does not repeat the rationale; it supplies the code the planner copies from.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `scripts/suite_shard_tools.py` (edit: `_cmd_assign`, `main`; add functions) | utility / CLI | transform + batch | itself (`scripts/suite_shard_tools.py:82-108, 221-235, 259-332`) | exact |
| `tests/suite_shards.json` (edit: six shards) | config (manifest) | batch | itself, rewritten by `assign --write-manifest` (`:242-251, 272-274`) | exact |
| `tests/suite_estimates.json` (new) | config | batch | `tests/suite_shards.json` (shape discipline) + `RECORD_KEYS` closed-key-set pattern in `tests/test_demo3_debt_suite_measurement.py:49-84` | role-match |
| `tests/test_suite_shard_partition.py` (edit E1-E3) | test | request-response (predicate + planted control) | itself (`:34, 83-115, 320-335`) | exact |
| `tests/test_demo3_debt_pins.py` (edit E4) | test | blob-pin | itself (`:252-257`) | exact |
| `tests/test_demo3_debt_suite_measurement.py` (edit E5 + additive helper) | test | blob-read | itself (`:300-337, 482-485`) | exact |
| `tests/test_suite_shard_six_tools.py` (new) | test | transform | `tests/test_suite_shard_partition.py:419-484` (tool loaded by `runpy`, planted inputs) + `tests/test_demo3_debt_pins.py:302-339` (blob pin) | exact |
| `tests/test_suite_shard_signed_list.py` (new) | test | pub-sub of rulings (checkpoint record) + git-tree diff | `tests/test_demo3_debt_checkpoint.py` (record) + `tests/test_demo3_debt_pins.py:173-205` (tree diff) | role-match |
| `tests/test_suite_shard_six_measurement.py` (new, late) | test | record-judging | `tests/test_demo3_debt_suite_measurement.py` (whole file) | exact |
| `.planning/suite-runtime/SUITE-MEASURE-PHASE-40.json` (new) | record | transform (built by code) | `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` (via `RECORD_KEYS`/`SHARD_KEYS`, `canonical_problems`) | exact |
| `.planning/phases/40-.../40-CHECKPOINT-SHARD-EDITS.md` (new) | record | event-driven (human ruling) | `.planning/phases/39-address-tech-debt-33-38/39-CHECKPOINT-DEBT-ACCEPTANCE.md` (grammar defined by `tests/test_demo3_debt_checkpoint.py:58-310`) | exact |
| `.planning/phases/40-.../40-SHARD-SUPERSESSION.md` (new) | record | document | Phase 39 disposition record rows TD33-01..03 (read only through `tests/test_demo3_debt_records.py`; not re-read here) | partial |
| `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (edit E9) | document | procedure | itself (`:40-126`) | exact |
| `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` (optional E10) | document | procedure | itself | exact |
| byte-identical pins for three records (inside `test_suite_shard_six_tools.py`) | test | blob-pin | `record_unchanged_problems` `tests/test_demo3_debt_pins.py:302-339` | exact |
| completeness comparator (inside `test_suite_shard_signed_list.py`) | test | tree-diff | `shipped_record_problems` / `_phase_map` `tests/test_demo3_debt_pins.py:173-205` | role-match |
| estimates-file loader / refusal (tool) | utility | transform | `parse_run_output` / `RunOutputError` `scripts/suite_shard_tools.py:78-160` | role-match |

## Pattern Assignments

### `scripts/suite_shard_tools.py` (utility/CLI, transform) - additive changes + E6/E7

**Analog:** itself. The tool is already N-shard generic; add beside, never alter pinned signatures (`assign(table, 3)`, `file_seconds_from_xml` returns `{path: float}`, `KNOWN_FAILED_IDS` length 9).

**Imports** (`scripts/suite_shard_tools.py:10-15`), stdlib only; `hashlib` may be added if the record builder lives here:
```python
import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
```

**Refusal-style error class** (`:78-79`). Copy for `EstimateError`; the CLI converts it to `REFUSED ...` and exit 1 as `_cmd_summarize` does (`:278-285`):
```python
class RunOutputError(ValueError):
    """A run output or a junit file that cannot be read as a result."""
```
```python
def _cmd_summarize(args):
    try:
        parsed = parse_run_output(_read(args.run))
    except RunOutputError as exc:
        print(f"REFUSED {exc}")
        return 1
    print(json.dumps({"counts": parsed["counts"], "seconds": parsed["seconds"]}))
    return 0
```

**Assignment already takes the count** (`:82-91`); `--shards N` only threads the argument through:
```python
def assign(seconds_by_file, shard_count=3):
    """Longest-first to the least-loaded shard; ties by path, then lowest index."""
    loads = [0.0] * shard_count
    shards = [[] for _ in range(shard_count)]
    ordered = sorted(seconds_by_file.items(), key=lambda kv: (-kv[1], kv[0]))
    for path, secs in ordered:
        index = min(range(shard_count), key=lambda k: (loads[k], k))
        shards[index].append(path)
        loads[index] += secs
    return [sorted(shard) for shard in shards], loads
```

**Per-file seconds; copy the stem mapping for the sibling `file_case_counts_from_xml`** (`:94-108`):
```python
def file_seconds_from_xml(xml_text, known_files):
    """Sum junit testcase seconds per file; every known file is seeded at 0.0."""
    stems = {Path(path).stem: path for path in known_files}
    totals = {path: 0.0 for path in known_files}
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise RunOutputError(f"junit XML does not parse: {exc}") from exc
    for case in root.iter("testcase"):
        classname = case.get("classname") or ""
        stem = next((part for part in classname.split(".") if part in stems), None)
        if stem is None:
            raise RunOutputError(f"testcase maps to no known file: {classname!r}")
        totals[stems[stem]] += float(case.get("time") or 0.0)
    return totals
```

**Id-set check to reuse in the union-check command** (`:221-235`, N-shard generic) and the id reader and CLI shape (`:296-308`):
```python
def _ids(path):
    return [line.strip() for line in _read(path).splitlines() if "::" in line]


def _cmd_collect_check(args):
    whole = _ids(args.whole)
    shard_lists = [_ids(p) for p in args.shard]
    problems = collection_partition_problems(whole, shard_lists)
    for problem in problems:
        print(problem)
    print(f"whole {len(whole)} shards {[len(s) for s in shard_lists]}")
    print(f"PROBLEMS {len(problems)}")
    return 1 if problems else 0
```
The new union-check subcommand copies this print/`PROBLEMS N`/exit-1 shape and the "id in two shard runs" wording from `compare` (`:186-194`).

**E6 `_cmd_assign` (to be edited)** (`:259-275`). The edit replaces the single `--junit` read and `assign(seconds)` (default 3):
```python
def _cmd_assign(args):
    manifest = json.loads(_read(args.manifest))
    known = sorted({f for shard in manifest["shards"] for f in shard["files"]})
    seconds = file_seconds_from_xml(_read(args.junit), known)
    shards, loads = assign(seconds)
```
**E7 `main` argparse** (`:311-332`): `--junit` is `required=True` single; `--shard` in `compare`/`collect-check` already uses `action="append", required=True` (`:325, 329`), the pattern for a repeatable `--junit`:
```python
    p_cmp.add_argument("--shard", action="append", required=True)
```
Constraint: every new tool line must be at most 100 columns (pinned ungated E501 count in `scripts/`, RESEARCH § Governance Sweeps).

**Manifest writer** (`:242-251, 272-274`); the six-shard manifest must keep this exact serialization (`json.dumps(..., indent=2, ensure_ascii=True) + "\n"`, LF via `_write_text` `:254-256`).

---

### `tests/suite_shards.json` (config manifest, batch) - E8

**Analog:** itself. Produced only by `assign --write-manifest`; shape is enforced by `manifest_shape_problems` (`tests/test_suite_shard_partition.py:83-115`): keys `manifest_version, measured, unsharded_collected, shards`; shard keys `name, files, collected, seconds`; `measured:false` forces all numbers null; `measured:true` requires positive `unsharded_collected` and per-shard numbers. Rows sorted within a shard (`partition_problems` `:126-127`). The 13 untracked Wave 2D files (`tests/test_demo3_debt_suite_measurement.py:103-119`) must stay listed.

---

### `tests/test_suite_shard_partition.py` (test, E1-E3)

**Analog:** itself; D40-04 allows the smallest edit.

**E1, the constant** (`:34`):
```python
SHARD_NAMES = ["shard-1", "shard-2", "shard-3"]
```
**E2, the message and condition** (`:97-100`):
```python
    shards = manifest["shards"]
    if not isinstance(shards, list) or [s.get("name") for s in shards] != SHARD_NAMES:
        problems.append("shards are not exactly shard-1, shard-2, shard-3")
        return problems
```
**E3, the planted manifests** (`:320-335`); `* 3` becomes `* 6` and the wrong-count control `* 2, 6` becomes `* 5, 15`; the test name is kept (D40-07):
```python
def test_the_manifest_has_the_pinned_shape_and_three_shards():
    manifest = _load_manifest()
    assert manifest_shape_problems(manifest) == []
    assert [s["name"] for s in manifest["shards"]] == SHARD_NAMES
    good = _manifest(False, [([], None, None)] * 3, None)
    ...
    assert manifest_shape_problems(_manifest(True, [([], 3, 5.0)] * 3, 9)) == []
    assert manifest_shape_problems(_manifest(True, [([], 3, 5.0)] * 2, 6)) != []
```
The helper `_manifest(measured, shards, unsharded)` is at `:287-296`; `_run_text(passed, failed, skipped)` at `:307-313` builds a `-rA` output and should be reused (copied) in the new tools test.

Unedited, must stay green: the ceiling test (`:407-416`, judges real figures after D40-15), the count test (`:392-404`), `assign(table, 3)` test (`:463-484`), docs test (`:487-499`).

---

### `tests/test_demo3_debt_pins.py` (test, E4)

**Analog:** itself (`:252-257`). D40-02: keep the history half, remove the three working-tree lines (254, 256, 257):
```python
def test_the_manifest_recorded_figures_equal_the_base_blob() -> None:
    base = json.loads(rb.blob_bytes_at(BASE_COMMIT, MANIFEST_PATH, repository_root=REPO_ROOT))
    current = json.loads((REPO_ROOT / MANIFEST_PATH).read_bytes())
    assert recorded_figures(base) == RECORDED_FIGURES
    assert recorded_figures(current) == RECORDED_FIGURES
    assert recorded_figure_problems(base, current) == []
```
Line 257 uses `current`, so removing 254 and 256 forces removing 257 as well. `RECORDED_FIGURES` (`:54-59`) is untouched.

---

### `tests/test_demo3_debt_suite_measurement.py` (test, E5 plus helper)

**Analog:** itself. The two call sites (`:314`, `:332`) read the working tree through `_manifest()` (`:300-301`); the file's own blob reader returns only file lists (`:482-485`):
```python
def manifest_files_at(commit: str) -> dict[str, list[str]]:
    """Each shard's file list, as the manifest's blob at a commit holds it."""
    manifest = json.loads(rb.blob_bytes_at(commit, MANIFEST_RELATIVE).decode("utf-8"))
    return {shard["name"]: shard["files"] for shard in manifest["shards"]}
```
Add a sibling `manifest_at(commit)` returning the parsed dict (same `rb.blob_bytes_at` call). `RUN_COMMIT` is `:470`, `MANIFEST_RELATIVE` `:474`; both are module constants defined after the test (resolved at call time, so legal). `_manifest()` stays (still used at `:428`). Calls to change:
```python
    assert snapshot_problems(record, _manifest()) == []        # :314
    ...
    assert snapshot_problems(moved, _manifest())[0].startswith("manifest_snapshot {")   # :332
```
Pins that must not move: `len(TOOLS["KNOWN_FAILED_IDS"]) == 9` (`:409`), `_known_ids()` nine + two S13 (`:304-305`), the 13-file untracked pin (`:424-433`).

---

### `tests/test_suite_shard_six_tools.py` (new test, transform)

**Analog 1:** `tests/test_suite_shard_partition.py:419-484` for how tool functions are loaded and exercised with planted inputs.

**Tool loading:**
```python
TOOLS_PATH = ROOT / "scripts" / "suite_shard_tools.py"
TOOLS = runpy.run_path(str(TOOLS_PATH))     # :24, :28
```
**Planted-input exercise with exact refusals** (`:299-304, 440-451`):
```python
def _raises(function, *args):
    try:
        function(*args)
    except TOOLS["RunOutputError"]:
        return True
    return False
```
**Planted junit for per-file seconds / testcase counts** (`:474-484`); copy the XML shape for the "timed by testcase count" and "merged junit equals the sum" tests:
```python
    xml = (
        "<testsuites><testsuite>"
        '<testcase classname="tests.test_a" name="t1" time="0.5"/>'
        '<testcase classname="tests.test_a.TestX" name="t2" time="1.25"/>'
        "</testsuite></testsuite></testsuites>"
    )
```
(use the closing tags exactly as in `:475-480`: `</testsuite></testsuites>`.)

**Planted overlap/gap union control:** reuse `check(whole, [[...],[...]])` calls at `:454-460`, and `_run_text` (`:307-313`) to build the six run outputs for `union_problems`.

**Analog 2 (byte-identical record pins):** `record_unchanged_problems` and its test (`tests/test_demo3_debt_pins.py:302-339`). Copy the function verbatim and the four controls (untracked, changed blob, changed byte on disk, CRLF not reported):
```python
def record_unchanged_problems(
    path: str, head_blob: str | None, pinned_blob: str, committed: bytes, on_disk: bytes
) -> list[str]:
    """Empty when a tracked record has its pinned blob at HEAD and the same bytes on disk."""
    problems: list[str] = []
    if head_blob is None:
        problems.append(f"{path} is not tracked at HEAD")
    elif head_blob != pinned_blob:
        problems.append(f"{path} blob {head_blob} != pinned {pinned_blob}")
    if b"\r" not in committed:
        on_disk = on_disk.replace(b"\r\n", b"\n")
    if on_disk != committed:
        problems.append(f"{path} on disk differs from its blob at HEAD")
    return problems
```
```python
    head = _head()
    blobs = reader.walk_blobs(head, repository_root=REPO_ROOT)
    head_blob = blobs[AUDIT_PATH][1] if AUDIT_PATH in blobs else None
    committed = rb.blob_bytes_at(head, AUDIT_PATH, repository_root=REPO_ROOT)
    on_disk = (REPO_ROOT / AUDIT_PATH).read_bytes()
    assert record_unchanged_problems(AUDIT_PATH, head_blob, AUDIT_BLOB, committed, on_disk) == []
```
Pin the three blob ids RESEARCH records (`27e9acbc81a1215870d2e44e583b5b4d08fe14bf`, `1e8a21ccf2a8e2a7615c26a132be8c36b727bbe2`, `1a62803a69036396552b6aaf19e7f8d9ca25e650`); re-derive them with `git rev-parse` before pinning (RESEARCH cites them from its own command). Import style: `import demo3_run_request_ruling_builder as rb` and `from hayes_verify import demo1a_git_reader as reader` (`tests/test_demo3_debt_pins.py:30-33`); no `subprocess`.

**Governance-sweep cautions for this file:** no string constant containing the consumption/audit fragments (build from fragments as `tests/test_demo3_debt_pins.py:280`); `monkeypatch` only as a test parameter; no name with `aa4`, `demo3_`; lines at most 100 columns and no over-length single token.

---

### `tests/test_suite_shard_six_measurement.py` (new, late test, record-judging)

**Analog:** `tests/test_demo3_debt_suite_measurement.py`, nearly whole-file. Copy the structure, change only `SHARD_NAMES` (six), phase `"6"`-style fixed fields, the record path and the ceiling check (under 3600 instead of 7200).

**Key sets and constants** (`:45-98`):
```python
RECORD_KEYS: Final[frozenset[str]] = frozenset({"record_kind", "schema_version", "phase", "measured_on",
    "run_commit", "procedure", "limit_seconds", "resharding_threshold_seconds", "shards",
    "collected_total", "failed_ids", "known_failed_ids", "shards_over_resharding_threshold",
    "manifest_snapshot", "statements"})
SHARD_KEYS = frozenset({"name","files","collected","passed","failed","skipped","seconds","summary_line","output_sha256"})
_SHA40: Final = re.compile(r"^[0-9a-f]{40}$")
_SHA64: Final = re.compile(r"^[0-9a-f]{64}$")
_SUMMARY_SECONDS: Final = re.compile(r" in ([0-9]+(?:\.[0-9]+)?)s\b")
```
D40-13 adds record keys (collect-only source and sha256, `run_order`, the under-counted-files statement); add them to the closed key set rather than loosening it.

**Per-shard predicate** (`:138-168`) returns one message per defect; copy including `seconds == summary-line seconds` (guards the "figure adjusted after the run" threat) and `output_sha256` shape.

**Whole-record predicate** (`:171-224`): fixed fields, shard names exactly the list, `collected_total == sum`, `failed_ids` sorted/unique and count equals shards' failed, `known_failed_ids` length eleven.

**Canonical JSON** (`:263-270`):
```python
def canonical_problems(raw: bytes) -> list[str]:
    if b"\r" in raw:
        return ["the record holds a CR byte"]
    parsed = json.loads(raw.decode("utf-8"))
    if json.dumps(parsed, indent=2, sort_keys=True) + "\n" != raw.decode("utf-8"):
        return ["the record is not canonical JSON (sorted keys, two-space indent, one newline)"]
    return []
```
**Judging test with a planted control per limb** (`:308-337`): real record asserts, then in-memory `copy.deepcopy` edits each reported with its exact message.

**Run-commit binding** (`:467-546`): literal `RUN_COMMIT`, `tree_at`, `manifest_files_at`, `files_problems`, `run_commit_problems` (record and this test file absent from the measured tree; shard files equal the manifest blob at the run commit). Copy `:477-514` verbatim, swap the two relative-path constants. For the six-shard record the manifest at the frozen commit has `measured: false`, so the snapshot limb compares against the post-run manifest working tree (figures), not the blob.

**Eleven known ids:** `_known_ids()` (`:304-305`) and `S13_TIMEOUT_IDS` (`:85-94`). The new tool constant for the eleven must be asserted equal to this (RESEARCH Wave 0 test `test_the_eleven_expected_failed_ids_equal_the_measurement_tests_known_ids`); import it rather than duplicating the literal if the sweep allows, otherwise recompute.

**Summary-line parse** (`:549-588`): `_SUMMARY_LINE` requires `(H:MM:SS)`; copy `summary_problems` for each shard's counts/clock/failed-in-files.

Placement: a late file; count its `def test_` names before choosing a shard (AST-floor slack, RESEARCH Pitfall 3); its manifest row and estimates entry land in the same commit.

---

### `tests/test_suite_shard_signed_list.py` (new test; checkpoint record + completeness)

**Analog (record grammar):** `tests/test_demo3_debt_checkpoint.py`. Copy the pieces below, re-keyed to the Phase 40 groups (five D40-08 groups plus the manifest, the D40-06 bound option, the pre-checkpoint row-addition disclosure).

**Module header contract** (`:1-22`): "What this gate proves / What it does not prove" prose, reproduction command with `./.venv/Scripts/python.exe`.

**Status vocabulary and unruled markers** (`:57, 67-76`):
```python
STATUSES: Final[tuple[str, ...]] = ("NOT PERFORMED", "PARTLY PERFORMED", "PERFORMED")
OPTIONS_LINE: Final[str] = "`Accept`; `Not ruling now`"
NOT_YET_ASKED: Final[str] = "NOT YET ASKED"
NOT_YET_RULED: Final[str] = "NOT YET RULED"
SELECTIONS: Final[tuple[str, ...]] = ('"Accept"', '"Not ruling now"', "Other")
PROVENANCE: Final[str] = (
    "Asked by the orchestrator's own AskUserQuestion in the main session on {date}; "
    "not relayed through any subagent."
)
```
**Field labels in fixed order** (`:79-88`) and heading regex (`:90`); **parser** `parse_checkpoint` (`:121-196`); **derived status** (`:207-221`); **block all-unruled-or-all-filled rule** `block_problems` (`:237-262`); **whole-record problems** `checkpoint_problems` (`:265-309`) including "status differs from the derived"; **digest pins** `questions_digest` (`:312-318`) and the preamble digest (`:321-330`); **in-memory unruled form** `unruled_form` (`:604-633`) and `skeleton_problems` (`:646-659`) so planted cases keep working after the developer rules. Phase 39's heading regex is `G[1-7]` and `HEADERS` has seven entries; the Phase 40 clone must change both to the group count (`len(HEADERS)` is used in `derived_status`, `:219`, and `checkpoint_problems`, `:278`).

Rehearse the answered forms in memory (`record_answer`, `:675-`) before the checkpoint is asked (memory: Phase 39 had 19 of 40 fail once answered). Note the checkpoint test imports from `test_demo3_debt_records` (`:35`); do not import from a `demo3_`-named module in a new file unless it is already a helper module that the discovery-glob tests permit (names containing `demo3_run_request_`/`demo3_fixture_run_` are claimed; a plain import is fine).

**Analog (completeness test, committed trees only):** `tests/test_demo3_debt_pins.py:173-205`:
```python
def shipped_record_problems(
    base_map: dict[str, str], head_map: dict[str, str], allowed_additions: frozenset[str]
) -> list[str]:
    problems: list[str] = []
    for path, blob in sorted(base_map.items()):
        if path not in head_map:
            problems.append(f"shipped record removed: {path}")
        elif head_map[path] != blob:
            problems.append(f"shipped record edited in place: {path} {blob} -> {head_map[path]}")
    ...
def _phase_map(commit: str) -> dict[str, str]:
    blobs = reader.walk_blobs(commit, repository_root=REPO_ROOT)
    return {p: b for p, (_mode, b) in blobs.items() if p.startswith(PHASE_PREFIXES)}
```
Adapt: restrict `_phase_map` to the prefixes `tests/`, `scripts/`, `.planning/suite-runtime/`; report changed/removed pre-existing paths not on the signed list. The ancestry proof for the pinned opening commit is the `is_ancestor` assert at `:114, 198`. For single-commit facts (opening commit is one parent from HEAD etc.) copy `_single_file_facts` (`:357-364`) using `reader.read_commit(...)["parents"]` and `reader.diff_tree_blobs(parent, commit, repository_root=...)`. The node-level `ast.dump` comparator has no existing analog (see below).

---

### `tests/test_suite_shard_*` common test-module conventions

**Analog:** header of `tests/test_demo3_debt_pins.py:23-35` and `tests/test_suite_shard_partition.py:13-28`: `from __future__ import annotations`, `Final` constants, `ROOT = Path(__file__).resolve().parents[1]`, repository-relative strings, pure module-level predicates shared by the real assertion and planted controls, no `subprocess`, reads at commits through `rb.blob_bytes_at` / `reader.walk_blobs`.

---

### `.planning/suite-runtime/SUITE-MEASURE-PHASE-40.json` (record, built by code)

**Analog:** `.planning/suite-runtime/SUITE-MEASURE-PHASE-39.json` as judged by `tests/test_demo3_debt_suite_measurement.py` (canonical JSON `json.dumps(indent=2, sort_keys=True) + "\n"`, LF, `output_sha256` per shard output, `summary_line` verbatim, `run_commit` literal, `manifest_snapshot`). The record is written by code from the six output files and the whole-tree collect-only text; `unsharded_collected` comes from the collect-only count (D40-13), never the shard sum. It must not exist in the tree at `run_commit` (`run_commit_problems`, `:497-514`).

---

### `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` and `EXECUTOR-DISPATCH-TEMPLATE.md` (documents, E9/E10)

**Analog:** the procedure itself. Fenced-command constraints enforced by the docs test: first token `./.venv/Scripts/python.exe`; pytest tokens only from `ALLOWED_PYTEST_TOKENS` (`tests/test_suite_shard_partition.py:37-49`) or starting `--junitxml=` / `tests/`, or following `>`/`>>` (`:254-280`); at least 3 pytest commands in the procedure (`:492`). Existing command shapes to keep:
```
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml="$SP/shard-1.xml" -p tests.aa4_suite_netblock <FILES> > "$SP/shard-1.txt" 2>&1
```
(`SUITE-SHARD-PROCEDURE.md:100`), collection check (`:79-81`), file list print (`:93`), assign command (`:59`). Sections to rewrite: "The unsharded baseline" (`:40-52`), "Rebalance" (`:54-67`, uses `baseline.xml`), "Collection check" (`:73-86`, "shards 2 and 3"), "The three shards" (`:88-105`), "Compare" (`:107-115`, "nine known ids"), "Re-sharding rule" (`:117-120`, contradicts D40-14). The no-launcher rule at section "Purpose" (`:7`) stays.

---

## Shared Patterns

### Pure predicate + planted control
**Source:** `tests/test_suite_shard_partition.py:83-195` and `tests/test_demo3_debt_suite_measurement.py:171-260`
**Apply to:** every new check (tools, signed list, record judge). The real assertion and the plant call the same module-level function, so a disarmed predicate disarms both. Planted defects assert an exact message (`== [...]`) where the Phase 39 file does, and `!= []` where the partition file does.

### Read a committed tree or blob without `subprocess`
**Source:** `tests/test_demo3_debt_pins.py:30-33, 108-110, 357-364`
```python
import demo3_run_request_ruling_builder as rb
from hayes_verify import demo1a_git_reader as reader
def _head() -> str:
    return reader.resolve_head_commit(repository_root=REPO_ROOT)
```
**Apply to:** E5 helper, completeness test, byte-identical pins, run-commit binding. Raises `ValueError` from `rb.blob_bytes_at` when a path/commit cannot be resolved.

### Canonical JSON and LF discipline
**Source:** `tests/test_demo3_debt_suite_measurement.py:263-270`; tool writer `scripts/suite_shard_tools.py:254-256` (`newline="\n"`).
**Apply to:** the new record, the estimates file, the manifest. Check `git ls-files --eol` after any executor writes (RESEARCH Pitfall 10).

### Refusal (fail closed) with a printed reason and exit 1
**Source:** `scripts/suite_shard_tools.py:78-79, 278-285` and `parse_run_output` (`:121-160`, refuses cut-off or mismatched runs).
**Apply to:** estimate refusal, union-check, record builder.

### Pinned literals proven in history
**Source:** `tests/test_demo3_debt_suite_measurement.py:470-474` (`RUN_COMMIT`, `BASE_COMMIT`, relative-path constants) plus `reader.is_ancestor(commit, head, repository_root=ROOT)` (`:401-402`; `tests/test_demo3_debt_pins.py:114`).
**Apply to:** the signed-list opening commit (`409ceff8a261ff3277b10a16daf0138bcebef48b` per RESEARCH; verify before pinning), the frozen run commit, the byte-identical blob ids.

### Governance sweeps every new file meets
**Source:** RESEARCH § Governance Sweeps (read there; the tests were not re-read for this map). Key items: lines at most 100 columns and no single over-length token in `tests/` or `scripts/`; no `aa4_` / `demo3_` name; credential sweep reads untracked files too; consumption-record sweep forbids certain string constants (build from fragments as `tests/test_demo3_debt_pins.py:279-280`) and `with ... as monkeypatch:`; any JSON under `tests/` is parsed by two sweeps; run the line-length node only after the file is committed.

## No Analog Found

| File / part | Role | Data Flow | Reason |
|-------------|------|-----------|--------|
| Completeness node-level comparator (`ast.dump` of pre-existing top-level nodes, pseudo-nodes `<module docstring>`, `<imports>`) in `test_suite_shard_signed_list.py` | test | tree-diff | Existing tree diffs (`shipped_record_problems`) compare blobs only. Use RESEARCH § Code Examples "Completeness comparator" as the sketch; `ast.parse` usage can be copied from `tests/test_suite_shard_partition.py:171-177` (`ast_floor`). |
| `tests/suite_estimates.json` loader with closed key set (`path`, `seconds`, `summary_line`) and `seconds` equal to the `in S.SSs` figure | utility + config | transform | No estimates file exists. Copy the closed-key-set style of `RECORD_KEYS` / `SHARD_KEYS` (`tests/test_demo3_debt_suite_measurement.py:49-84`), the seconds-from-summary-line regex (`:98`, `summary_seconds` `:130-135`), and `_FINAL_RE` (`scripts/suite_shard_tools.py:61-63`). |
| `40-SHARD-SUPERSESSION.md` (supersedes TD33-01..03 and CARRIED_RESHARD going forward) | record | document | The form is Claude's discretion and no "supersedes" record of this kind exists; the rows are pinned in `tests/test_demo3_debt_records.py` and `tests/test_demo3_debt_suite_measurement.py:639-741` (sha256 of Evidence cells) and must not be rewritten. Prose record only; no test reads it unless the planner adds one. |
| Lightest-shard rule (D40-12) and union-check command | utility | transform | No prior function; they are small pure functions in the style of `assign` (`:82-91`) and `collection_partition_problems` (`:221-235`); RESEARCH § Code Examples gives sketches. |

## Metadata

**Analog search scope:** `scripts/suite_shard_tools.py`, `tests/test_suite_shard_partition.py`, `tests/test_demo3_debt_suite_measurement.py` (1-340, 400-600), `tests/test_demo3_debt_pins.py` (1-370), `tests/test_demo3_debt_checkpoint.py` (1-330, 595-690), `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` (36-126); `Grep` for `record_unchanged_problems` / skeleton builders across `tests/`.
**Files scanned:** 7 read, 2 grepped.
**Not re-read (cited via RESEARCH.md only):** `EXECUTOR-DISPATCH-TEMPLATE.md`, `SUITE-MEASURE-PHASE-39.json`, `39-CHECKPOINT-DEBT-ACCEPTANCE.md`, `39-DISPOSITION.md`, `tests/test_demo3_debt_records.py`, and the governance-sweep tests.
**Pattern extraction date:** 2026-10-13
