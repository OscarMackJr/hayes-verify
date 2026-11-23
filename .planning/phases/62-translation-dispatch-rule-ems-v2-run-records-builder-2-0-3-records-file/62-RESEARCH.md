# Phase 62: Translation -- Dispatch Rule, ems_v2_run_records Builder & 2.0.3 Records File - Research

**Researched:** 2026-11-22
**Domain:** Offline, pure bytes-in translation of the v6.4 EMS 2.0.3 decision reader's output into the run service's closed 8-key applicability record; governance (dispatch rule + committed check + WREG-01 baseline) inside a protected worktree.
**Confidence:** HIGH (every figure below was read from the tree or measured with `./.venv/Scripts/python.exe` at HEAD `e4a67c9e93`; the one design-level judgement calls are marked and routed)

<user_constraints>
## User Constraints (from CONTEXT.md and 62-RULINGS-PLAN.md)

### Locked Decisions
(copied verbatim from `62-CONTEXT.md` `<decisions>`; R62-01 from `62-RULINGS-PLAN.md`)

- **D62-01 (stamp):** "EMS_AUTHORITY (Recommended)". Every record carries `applicability_source: "EMS_AUTHORITY"`.
  - **Why:** `src/hayes_verify/demo3_control_evaluators.py:64-66` is byte-pinned and accepts only `EMS_AUTHORITY` or `TEST_ONLY_SEAM` (`_applicability_unstamped`, :321-325). A new stamp would stop all 21 records at `APPLICABILITY_SOURCE_UNSTAMPED`.
  - **WBLD-01 is amended by this ruling.** "a new `applicability_source` stamp" now reads "the existing `EMS_AUTHORITY` stamp". What tells a 2.0.3 record from a v1 record is the citation (1544dc1 / v2 path / e8637ed0aa), not the stamp.
- **D62-03 (stage, then swap):** "Stage in 62, swap in 63 (Recommended)".
  - Phase 62 commits the builder and its output as a new `ems_v2_`-prefixed file, re-derived byte-for-byte by a test.
  - Phase 63 copies those bytes over `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` in one atomic change, together with the sha pin (`run_service_entry.py:220-222`, `tests/test_run_service_applicability_pin.py`) and the binding switch.
  - Every phase end stays green.
  - **This ruling amends ROADMAP Phase 62's goal and SC3 and WREC-01** to "staged in 62, installed in 63". SC3's assertions (21 records, ids equal to `APPROVED_CONTROL_IDS`, uniform stamp, each with the 2.0.3 citation) apply to the staged file in 62. In 63 they apply to the installed file, by byte equality with the staged file.
  - The ROADMAP.md and REQUIREMENTS.md text has not yet been edited to carry this amendment or D62-01's. The plan that writes `.planning/v6.5-DISPATCH-RULE.md` should record both amendments, citing this CONTEXT. Any ROADMAP/REQUIREMENTS text edit is insert-only and byte-checked; see the memory notes on CRLF.
- **D62-04 (fields):** "Copy 2.0.3 fields; basis names decision (Recommended)".
  - `ems_unresolved_reason` and `ems_required_non_repository_authority` are copied verbatim from the 2.0.3 control entry's `unresolved_reason` and `required_non_repository_authority`. Those are present for all 80 controls: 80 unresolved_reason are `CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED`, and required_non_repository_authority values vary per control.
  - The builder parses the copy itself for these two fields, because the reader's `Decision` does not expose them and the reader is outside the seam. It may reuse the reader's public `parse_inputs`/`Parsed.doc`; it must not edit the reader.
  - `resolution_basis` is a small mapping that names the reader's `decision_state` and `resolution_condition`. Nothing is invented. The exact key names are the planner's to propose, and they must be fixed in a test.
- **D62-02 (mapping, SC2 ruling):** "Rule now; non-APPLICABLE refuses (Recommended)".
  - A decision with result `APPLICABLE` becomes `applicability: "APPLICABLE"` and `code: "RESOLVED_APPLICABLE"`.
  - If any of the 21 decisions is not APPLICABLE (NOT_APPLICABLE or APPLICABILITY_UNRESOLVED), the builder refuses to build and writes nothing. No code is assigned to a state that does not occur.
  - A test proves that no decision other than APPLICABLE yields `RESOLVED_APPLICABLE`. Its refusal leg must be load-bearing: disarm and restore in memory, per the classifier rule.
- **D62-05:** "Write context; planner defines set (Recommended)".
  - The planner/researcher proposes the WREG-01 baseline test set and records it with the baseline, before the first source edit. It must cover at least the `run_service_*` tests, `tests/test_run_service_pins.py`, the demo3 evaluator tests, `tests/test_run_service_applicability_pin.py` and the `tests/test_ems_v2_*` tests.
  - Every outcome change is ruled per test by the developer.
- **R62-01 (shard rows)**, question as asked (verbatim): "Phase 62 planning, R62-01 Shard rows: tests/suite_shards.json is outside the v6.5 seam (REQUIREMENTS.md 'Seam'), but each new tests/test_ems_v2_*.py file needs a row in it (suite_shards.json:110-116). v6.4 handled the same case with R59-01 (append rows only) and R59-03 (sorted insert in shard-3). How should v6.5 handle it?" Option selected (verbatim): "Allow row-append only (Recommended)" -- "Same as R59-01/R59-03, as a narrow v6.5 exception recorded in the dispatch rule. Each new tests/test_ems_v2_*.py path goes in as one added line at its sorted position in shard-3's files list, in the same commit as the file. No other byte of the manifest changes. A committed test checks that removing the v6.5 ems_v2 rows gives back the manifest at the v6.5 base. Any test the edit turns red comes to you." Not decided by that ruling: which commit is "the v6.5 base" (the planner proposes it and states the derivation).

### Claude's Discretion
- The staged file's exact name and directory, as long as it carries the `ems_v2_` prefix. Examples: `docs/ems_v2/ems_v2_run_records_2_0_3.json`, or an `ems_v2_`-prefixed file under `docs/run_service/`.
- The serialisation that makes the bytes match `PINNED_APPLICABILITY_RECORDS.json`'s existing form (key order, indent, trailing newline), so the Phase 63 swap is a straight byte copy.
- The `resolution_basis` key names (D62-04).
- How the builder is driven to write the staged file (a `__main__`, or a script under an `ems_v2_` name). The core stays pure bytes-in. Only a thin writer touches the filesystem, and no git, subprocess or environment access happens anywhere (SC4).

### Deferred Ideas (OUT OF SCOPE)
- Installing the staged file over `PINNED_APPLICABILITY_RECORDS.json`, moving the sha pin and switching the citation identity: Phase 63 (D62-03).
- Editing ROADMAP.md/REQUIREMENTS.md text to carry the D62-01/D62-03 amendments: recorded via the dispatch-rule plan (see D62-03), not done in this discussion.
- Not in this phase: any edit to `run_service_entry.py`, `run_service_request.py`, `PINNED_APPLICABILITY_RECORDS.json`, `tests/test_run_service_applicability_pin.py` or the not-wired gate (Phase 63, D62-03); any changed golden or expected output (Phase 64); any edit to `src/hayes_verify/ems_v2_decision_reader.py`; any run, run request, push, merge, dispatch or binding activation (CLAUDE.md Scope).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| WGOV-01 | `.planning/v6.5-DISPATCH-RULE.md` records the seam; a committed check asserts every v6.5 plan carries a permitted-paths section and every existing-file path it lists lies inside the seam; WREG-01 baseline measured before the first edit | Section "Q7 dispatch rule template", "Q8 base commit", "Q9 baseline set"; v6.4 check is `59-DISPATCH-CHECK.py.txt` (script with in-memory self-test, not a pytest) |
| WBLD-01 | New pure module `ems_v2_run_records.py`: reader decisions for the 21 `APPROVED_CONTROL_IDS` -> closed 8-key record; 2.0.3 citation; stamp (now `EMS_AUTHORITY`, D62-01); code mapped (D62-02) | Q1 record form, Q2 Gate 1 + basis keys, Q3 reader API, Q6 purity helpers |
| WREC-01 | Builder output committed as a staged `ems_v2_`-prefixed file (D62-03), re-derived byte-for-byte; 21 records, ids == `APPROVED_CONTROL_IDS`, uniform stamp, 2.0.3 citation | Q1 byte form (measured prototype: 15340 bytes), staged-file location advice |
| WREG-01 | Baseline before first edit; 45 pinned files + `demo1a_*`/`demo1b_*` + profile + `.gitignore` diff-quiet; `test_run_service_pins.py` passes; outcome changes ruled per test | Q9 baseline set, Q10 pins; one known red (Q4) routed to the developer |
</phase_requirements>

## Summary

The 2.0.3 translation is small and mechanical, and every ruling it needs is already on record (D62-01..05, R62-01). At HEAD `e4a67c9e93` the pre-registered ground truth reproduces exactly: the reader (`ems_v2_decision_reader.read_decisions(load_inputs(repo))`) returns 80 decisions and `authority_blob` `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`; the 21 `APPROVED_CONTROL_IDS` are all `APPLICABLE` -- 18 `NO_RULE_WILL_BE_PUBLISHED`/`ALWAYS`, 3 (`EMS-CTRL-030`, `-039`, `-052`) `RULE_PUBLISHED`/`ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`. [VERIFIED: measured with `./.venv/Scripts/python.exe`, 2026-11-22] No discrepancy to report.

A prototype of the builder, run from a scratch file outside the repo, shows that the 2.0.3 record differs from the v1 record in exactly four of the eight keys: `applicability`, `applicability_rule_citations`, `code` and `resolution_basis`. `applicability_source`, `control_id`, `ems_unresolved_reason` and `ems_required_non_repository_authority` come out byte-identical to v1 for all 21 controls. The serialisation is `json.dumps(records, indent=2, sort_keys=True) + "\n"` encoded UTF-8, which is exactly `run_service_request.canonical_text` (`run_service_request.py:277-279`) and `run_service_chain.record_bytes` (`run_service_chain.py:148-150`). Every record passes the byte-pinned Gate 1 predicates (`_applicability_malformed`, `_applicability_unstamped`, `_applicability_not_resolved`), which do not inspect `resolution_basis` or the two `ems_*` fields at all.

Two things need the developer, not the planner. (1) **A named existing test goes red in Phase 62 as soon as the builder imports the reader**: `tests/test_ems_v2_decision_reader_purity.py::test_no_other_src_module_names_the_decision_reader` asserts `hits == [MOD]` (:238-241) and the builder must name `ems_v2_decision_reader` (WGATE-01 anticipates exactly this and narrows the gate in Phase 63). That is a WREG-01 outcome change that D62-03 did not foresee. (2) The REQUIREMENTS "tests of those three files" seam item is not an enumerated list; the dispatch rule must enumerate it, and that enumeration is an agent reading until the developer confirms it.

**Primary recommendation:** Plan three waves -- (W1, `.planning/` only) dispatch rule + committed check script + WREG-01 baseline record, all committed before any non-`.planning/` edit; (W2) the builder + its tests + the staged file + the one shard row per new test file, all new `ems_v2_` paths; (W3) phase-end WREG-01 run compared with the baseline, plus the per-test findings put to the developer. Adopt `f46c390cc9` (the v6.5 opening commit, by exact analogy with v6.4's `2237ab9d23`) as "the v6.5 base". Do not reuse v6.4's `EMS_ROW_RE` manifest stripping unchanged -- it would strip the seven v6.4 rows that are already in the base manifest.

## Architectural Responsibility Map

This phase has no browser/SSR/API/CDN tiers; the equivalent tiers are build-time and test-time.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| decision -> 8-key record translation | Offline pure core (`ems_v2_run_records.py`, bytes-in/bytes-out) | -- | Q5: reader must stay out of the run-service closure; no run-time file reads |
| Filesystem read of the 4 reader inputs | Reader's `load_inputs` (existing, `ems_v2_decision_reader.py:1070-1079`) | -- | reuse, do not duplicate; the builder never opens a file in its core |
| Writing the staged file | Thin writer (same module `__main__`-guarded function, or a test-side script) | -- | the only filesystem write; encode fully before writing so a refusal writes nothing |
| Byte-for-byte re-derivation + 21-record assertions | Test tier (`tests/test_ems_v2_run_records.py`) | -- | WREC-01 / SC3 |
| Seam enforcement for v6.5 plans | Planning-record tier (`.planning/v6.5-DISPATCH-RULE.md` + check script) | git history | WGOV-01 |
| Gate 1 acceptance of the produced records | Existing byte-pinned `demo3_control_evaluators` (read only) | Test tier calls its predicates | proves the records are the form the run service already accepts |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib `json`, `hashlib`, `pathlib`, `typing`, `collections` | CPython 3.12 (the venv's launcher resolves to `Python312`) | serialisation, blob ids, file paths, types | the reader's own allowlist (`tests/test_ems_v2_decision_reader_purity.py:52-54`) |
| `hayes_verify.ems_v2_decision_reader` | in-tree, v6.4 | `ReaderInputs`, `load_inputs`, `parse_inputs`, `read_decisions`, `blob_id` | the one reader; builder consumes it, never re-implements it |
| `jsonschema` | already installed (reader imports it) | only transitively, through the reader | no new dependency |
| pytest | already installed; config `pyproject.toml:[tool.pytest.ini_options]` `addopts = "--basetemp=.pytest-temp"` | tests | existing framework |

### Supporting
| Library | Purpose | When to Use |
|---------|---------|-------------|
| `tests/test_aa4_launcher_purity.py::import_closure` (helper) | first-party import closure + forbidden-call scan | builder purity test (SC4); reader's own test uses it |
| `tests/test_ems_v2_decision_reader_purity.py` helpers `environment_reach`, `sweep_findings` | env/process/network name scan; the seven crash-matrix sweep helpers | reuse by import in the builder's purity test |
| `tests/test_ems_v2_decision_reader.py` helpers `_with_doc`, `_with_record`, `real_inputs` | in-memory edits of the authority copy (sidecar recomputed) and the record | building non-APPLICABLE inputs for the D62-02 refusal leg |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Builder imports `run_service_chain.record_bytes` | re-implement `json.dumps(..., indent=2, sort_keys=True) + "\n"` locally | importing any `run_service_*` module from a new module drags the run-service closure into the builder and trips the `entry_reach`/crash-matrix name lists; one line of local code is safer. A test pins equality with `run_service_request.canonical_text` |
| Builder imports `run_service_request.APPROVED_CONTROL_IDS` | take `control_ids` as a parameter; the tests pass `APPROVED_CONTROL_IDS` | same reason; the test, not the module, asserts ids == `APPROVED_CONTROL_IDS` (WREC-01 wording) |

**Installation:** none. No new external package is installed or recommended.

**Version verification:** not applicable (no registry packages). Interpreter: `./.venv/Scripts/python.exe` (bare `python` is denied by the project guard hook; the venv launcher resolves to `C:\Users\OMack\AppData\Local\Programs\Python\Python312\python.exe`). [VERIFIED: error text from a failed probe]

## Package Legitimacy Audit

No external package is recommended or installed in this phase; every import is stdlib, in-tree, or `jsonschema` (already imported by the shipped reader). Audit table intentionally empty.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | -- | -- | -- | -- | not run (nothing to check) | n/a |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
 vendored copy (docs/ems_v2/ems_v2_applicability_authority_2_0_3.json + .git-blob)
 classification record (docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json)
 schema (schemas/ems_v2_target_classification.schema.json)
            |  load_inputs(repo_root)   [reader's thin loader; only filesystem READ]
            v
      ReaderInputs (bytes + 2 paths)
            |
            +--> read_decisions(inputs) --> DecisionRead (80 Decision; authority_blob)   [reader: DR01..DR22, refuses whole input]
            |
            +--> parse_inputs(inputs)  --> Parsed.doc["controls"] (unresolved_reason,
            |                               required_non_repository_authority per control)
            v
   ems_v2_run_records.build (PURE)            control_ids (param; tests pass APPROVED_CONTROL_IDS)
     1. ids present exactly once in decisions?  -- else REFUSE (nothing written)
     2. every selected decision.result == "APPLICABLE"? -- else REFUSE (nothing written)   [D62-02]
     3. per control: 8-key record, stamp EMS_AUTHORITY, code RESOLVED_APPLICABLE,
        citation {ems_commit 1544dc1.., path registry/..._v2.json, blob == read.authority_blob},
        resolution_basis {decision_state, resolution_condition}
     4. bytes = (json.dumps(records, indent=2, sort_keys=True) + "\n").encode("utf-8")
            |
            v
   thin writer (encode first, then Path.write_bytes)  -->  docs/ems_v2/ems_v2_run_records_2_0_3.json   (STAGED; nothing reads it in 62)
            |
            v   (Phase 63, not here) byte copy over docs/run_service/PINNED_APPLICABILITY_RECORDS.json
   tests/test_ems_v2_run_records.py: re-derive == staged bytes; 21 ids == APPROVED_CONTROL_IDS;
        uniform stamp; citation triple; Gate 1 predicates accept; refusal leg load-bearing; purity/hygiene
```

### Recommended Project Structure
```
src/hayes_verify/ems_v2_run_records.py          # new; pure core + thin __main__ writer (pathlib only)
docs/ems_v2/ems_v2_run_records_2_0_3.json       # new; staged output (docs/ems_v2/ already carries 5 v6.4 files with no sweep fallout)
tests/test_ems_v2_run_records.py                # new; derivation, mapping, citation, Gate 1, refusal
tests/test_ems_v2_run_records_purity.py         # new (or fold into the above); import closure / env names / sweeps / hygiene
tests/suite_shards.json                         # existing; R62-01: one added line per new test file, shard-3, sorted place
.planning/v6.5-DISPATCH-RULE.md                 # new
.planning/phases/62-.../62-DISPATCH-CHECK.py.txt# new; committed check (script with --self-test), v6.4 precedent
.planning/phases/62-.../62-WREG-BASELINE-RUN.txt# new; baseline record
```
Do **not** place the staged file under `schemas/`, `contracts/` or `generated/`: `demo0_component_discovery` signatures 11, 12, 14 and 15 walk those directories (`demo0_component_discovery.py:328-406`). `docs/ems_v2/` has no walker in `tests/` (grep: no non-`test_ems_v2_*` test names `docs/ems_v2`).

### Pattern 1: Pure builder over a `DecisionRead` (recommended signature)
**What:** split the core so the refusal leg can be driven without tampering with the authority bytes.
**When to use:** always; it keeps the D62-02 leg a direct in-memory test.
```python
# Source: derived from ems_v2_decision_reader.py:132-155 (Decision/DecisionRead) and run_service_request.py:277-279
def translate(read: DecisionRead, controls: dict[str, dict], control_ids: tuple[str, ...]) -> dict[str, dict]:
    """21 records or DecisionRunRecordsRefusal(problems); never a partial result."""
def build_records_bytes(inputs: ReaderInputs, control_ids: tuple[str, ...]) -> bytes:
    read = read_decisions(inputs)                       # raises DecisionReaderRefusal on any DR rule
    parsed, problems = parse_inputs(inputs)             # for unresolved_reason / required_non_repository_authority
    records = translate(read, {c["control_id"]: c for c in parsed.doc["controls"]}, control_ids)
    return (json.dumps(records, indent=2, sort_keys=True) + "\n").encode("utf-8")
```
The three constants the module must hold (the commit is not in the vendored copy, only in `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`): `EMS_COMMIT = "1544dc19ba235d732c832d1651895550ed5a265d"`, `AUTHORITY_PATH_IN_EMS = "registry/archive_assessment_applicability_authority_v2.json"`, and the blob taken from `read.authority_blob` (not a literal), with the builder refusing if `blob_id(inputs.authority_bytes) != EXPECTED_BLOB` where `EXPECTED_BLOB = "e8637ed0aa94f616be1edcb96edb65a4d5a6843e"`. A test pins the two literals against the pin record file bytes.

### Pattern 2: In-memory load-bearing refusal leg (D62-02, SC2)
**What:** the repo's established shape (`tests/test_ems_v2_decision_reader_purity.py:317-364`): armed -> refuses; disarm the guard in memory with `with monkeypatch.context() as patch:` -> the bad record is produced; restored -> refuses again. Never on disk.
```python
# Source: tests/test_ems_v2_decision_reader_purity.py:357-364 (pattern), memory note on the consumption-record sweep
def test_a_non_applicable_decision_never_yields_resolved_applicable(monkeypatch):
    for bad in ("NOT_APPLICABLE", "APPLICABILITY_UNRESOLVED"):
        mutant = read._replace(decisions=_with_result(read.decisions, "EMS-CTRL-030", bad))
        with pytest.raises(rr.RunRecordsRefusal):
            rr.translate(mutant, controls, IDS)
    with monkeypatch.context() as patch:                 # NOT `as monkeypatch` (see Pitfall 6)
        patch.setattr(rr, "_non_applicable_problems", lambda decisions, ids: [])
        produced = rr.translate(mutant, controls, IDS)   # disarmed: the forbidden mapping appears
        assert produced["EMS-CTRL-030"]["code"] == "RESOLVED_APPLICABLE"
    with pytest.raises(rr.RunRecordsRefusal):            # restored
        rr.translate(mutant, controls, IDS)
```
The guard must be a named module-level function so the disarm is a one-line setattr. The test file must not contain the four bypass tokens (`test_ems_v2_decision_reader_purity.py:367-371` pattern).

### Anti-Patterns to Avoid
- **Importing or naming any `run_service_*` module from the builder** (also not in a string): `_entry_rebinding` flags any non-docstring string containing `run_service_entry` (`test_run_service_crash_matrix.py:7830-7841`); `_entry_reach` flags the name/attribute/import (:8862-8891).
- **A module-level `EXIT_*` int constant in the builder** (e.g. in a CLI wrapper): `test_run_service_entry_gates.py:303-321, :681-688` collects every `EXIT_*` int across all other `src/hayes_verify/*.py` and requires the set to equal `{0, 2..14, 20..27}` exactly.
- **`print`, `open`, `sys`, `os`, `argparse`, `getattr`, `globals()`, `__dict__`, `inspect`, the string `"builtins"`** in the builder: forbidden by `FORBIDDEN_CALLS` (`test_aa4_launcher_purity.py:51-62`), the closure allowlist, and the crash-matrix sweeps. A `__main__` that needs no argv: `if __name__ == "__main__": write_staged(Path(__file__).resolve().parents[2])`.
- **Parsing the reader's rendered view** instead of `Decision`/`Parsed.doc`.
- **Writing in place / partial writes**: encode the whole payload first, refuse before touching the path (memory: "Append script truncates before encode").

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Reading the vendored copy, DR rules, blob check | a second parser/validator | `ems_v2_decision_reader.load_inputs/read_decisions/parse_inputs/blob_id` | DR01..DR22 refuse the whole input with every problem; reimplementing drifts |
| Canonical record bytes | a new serialiser | the 1-line `json.dumps(..., indent=2, sort_keys=True) + "\n"` pinned equal to `run_service_request.canonical_text` | the run service re-derives bytes with exactly this; Phase 63 swap must be a straight copy |
| Import-closure / forbidden-call scan | own AST walker | `test_aa4_launcher_purity.import_closure` | exact helper the reader's gate uses |
| Env/process/network name scan, crash-matrix sweep helpers | copies | import `environment_reach`, `sweep_findings` from `test_ems_v2_decision_reader_purity` | already the tested versions |
| Non-APPLICABLE test inputs | hand-edited bytes | `DecisionRead._replace(decisions=...)` (core) and `_with_doc/_with_record` (end-to-end) | sidecar recomputation already handled |
| Dispatch check | new framework | adapt `59-DISPATCH-CHECK.py.txt` (legs D1-D9, strict self-test) | proven; but see Pitfall 3 on D7 |
| Baseline comparison | new comparer | `59-EREG-COMPARE.py.txt` | note its baseline sha pin is a constant (`PHASE59_PIN`); a v6.5 baseline needs its own copy/pin |

**Key insight:** every behaviour here already has a shipped, tested analogue in v6.4 (reader purity, dispatch check, baseline compare, shard-row exception). The work is adaptation plus one new pure function; the risk is in the sweeps that read all of `src/` and `tests/`, not in the translation.

## Findings by question

### Q1. Exact byte form of `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` and v1 vs 2.0.3 field differences
[VERIFIED: read and re-serialised with `./.venv/Scripts/python.exe`]
- 13711 bytes, 338 LF, 0 CR, last 3 bytes `}\n` + preceding `}`; sha256 `149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d` (matches `tests/test_run_service_applicability_pin.py:50-53`).
- Top level: one JSON object keyed by control id, 21 keys, ascending (`list(d) == sorted(d)`, and equals `APPROVED_CONTROL_IDS` order, `EMS-CTRL-009` .. `EMS-CTRL-079`; the pin test also asserts `list(records) == [b[0] for b in collectors.CONTROL_BINDINGS]`, `test_run_service_applicability_pin.py:90`). Inside each record the 8 keys are alphabetical (`applicability, applicability_rule_citations, applicability_source, code, control_id, ems_required_non_repository_authority, ems_unresolved_reason, resolution_basis`).
- Indent 2 spaces, default separators with `indent` (`,` at line end, `": "`), no BOM, LF only, exactly one trailing LF, `ensure_ascii` irrelevant (all ASCII; both settings reproduce the bytes). All four combinations of `sort_keys`/`ensure_ascii` reproduce the file because keys are already sorted. Use `sort_keys=True` and the default `ensure_ascii` so the call is literally `canonical_text` (`run_service_request.py:277-279`: `json.dumps(document, indent=2, sort_keys=True) + "\n"`; `run_service_chain.py:148-150` `record_bytes` = that text `.encode("utf-8")`). `tests/test_run_service_applicability_pin.py:78` asserts `chain.record_bytes(json.loads(data)) == data`.
- Repo line endings: `git config core.autocrlf` = `false`; `git ls-files --eol` shows `i/lf w/lf` for the v1 file and the v6.4 `docs/ems_v2` files. A new `docs/ems_v2/*.json` written with `Path.write_bytes` keeps LF.

The v1 record for one control (verbatim from the file):
```json
  "EMS-CTRL-009": {
    "applicability": "APPLICABILITY_UNRESOLVED",
    "applicability_rule_citations": [
      {
        "blob": "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b",
        "ems_commit": "62a8955dc28d9458cd1167fad314926e057c31fc",
        "path": "registry/archive_assessment_applicability_authority.json"
      }
    ],
    "applicability_source": "EMS_AUTHORITY",
    "code": "EMS_NOT_APPLICABLE_RULE_ABSENT",
    "control_id": "EMS-CTRL-009",
    "ems_required_non_repository_authority": "REPOSITORY_CONTENT_ONLY",
    "ems_unresolved_reason": "CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED",
    "resolution_basis": null
  },
```
All 21 v1 records: `('APPLICABILITY_UNRESOLVED','EMS_NOT_APPLICABLE_RULE_ABSENT','EMS_AUTHORITY', resolution_basis None)`; `ems_unresolved_reason` is `CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED` for all 21; `ems_required_non_repository_authority` counts: REPOSITORY_CONTENT_ONLY 15, PLATFORM 2, SERVICE 1, ORGANIZATION 1, APPLICATION 1, EMS 1.

**Prototype 2.0.3 record** (same control; measured from a scratch script, `--` not in the repo):
```json
  "EMS-CTRL-009": {
    "applicability": "APPLICABLE",
    "applicability_rule_citations": [
      {"blob": "e8637ed0aa94f616be1edcb96edb65a4d5a6843e", "ems_commit": "1544dc19ba235d732c832d1651895550ed5a265d", "path": "registry/archive_assessment_applicability_authority_v2.json"}
    ],
    "applicability_source": "EMS_AUTHORITY",
    "code": "RESOLVED_APPLICABLE",
    "control_id": "EMS-CTRL-009",
    "ems_required_non_repository_authority": "REPOSITORY_CONTENT_ONLY",
    "ems_unresolved_reason": "CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED",
    "resolution_basis": {"decision_state": "NO_RULE_WILL_BE_PUBLISHED", "resolution_condition": "ALWAYS"}
  }
```
(the real output is indent-2 expanded; compressed here for reading). Fields that differ v1 -> 2.0.3 across all 21: `applicability`, `applicability_rule_citations`, `code`, `resolution_basis`. Fields identical for all 21: `applicability_source`, `control_id`, `ems_required_non_repository_authority`, `ems_unresolved_reason` (verified by per-field comparison). Prototype total: **15340 bytes, sha256 `f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6`** with basis keys `decision_state`/`resolution_condition`. Per the "pre-register ground truth" practice the planner should pre-register these two figures in the plan before dispatch (measured by this researcher, independent of any executor). Note: v1's `resolution_basis` for a resolving record, when it exists at all, is `{"rule_kind","authority_kind","authority_ref"}` (`demo1a_applicability_resolution.py:1287-1299`); the pinned v1 file never carries one (null for all 21).

### Q2. v1 `resolution_basis` shape, Gate 1, and proposed basis keys
- v1 resolving branch: `demo1a_applicability_resolution.py:1411-1441` builds `RESOLVED_APPLICABLE`/`RESOLVED_NOT_APPLICABLE` with `basis=_resolution_basis(entry)` (:1287-1299 -> `{"rule_kind","authority_kind","authority_ref"}`); the unresolved branch (:1400-1409) passes `basis=None`. `_resolution_record` (:428-448) emits the seven keys; `applicability_source` is added later by the stamper.
- Gate 1 (`demo3_control_evaluators.py:256-344`), first match wins, in order: `_applicability_absent` (None), `_applicability_malformed`, `_applicability_unstamped`, `_applicability_not_resolved`. **None inspects `resolution_basis`, `ems_unresolved_reason` or `ems_required_non_repository_authority`.**
  - malformed (:292-308): not a dict; `set(record) <= _APPLICABILITY_RECORD_KEYS` (the 8 keys, :76-87) violated; `applicability` not a non-empty str; `code` not 3..64 chars, first `A-Z`, rest `A-Z0-9_` (:260-267); citations not a list/tuple or any citation not exactly `{ems_commit, path, blob}` with both ids 40 lower-hex and path 1..400 chars of `A-Za-z0-9._-` segments (:270-289).
  - unstamped (:321-325): `applicability_source` not in `(EMS_AUTHORITY, TEST_ONLY_SEAM)` (:64-66).
  - not resolved (:328-335): not (`applicability == "APPLICABLE"` and `code == "RESOLVED_APPLICABLE"`).
  - The run-service side `_applicability_bound` (`run_service_entry.py:567-598`) additionally needs each record's citation list to equal the manifest pin triple and `fixture_run.document_kind_of(records) == PACKAGE_KIND` (all 21 stamped `EMS_AUTHORITY`, `demo3_fixture_run.py:264-279`). Both are Phase 63's concern; the staged file passes the stamp half now.
- Measured: the 21 prototype records pass all three Gate 1 predicates (`any(malformed or unstamped or not_resolved)` is False).
- **Proposed `resolution_basis` keys (D62-04, planner may adopt): exactly `decision_state` and `resolution_condition`**, values copied from the reader's `Decision.decision_state` / `Decision.resolution_condition` (the reader's own field names, `ems_v2_decision_reader.py:132-139`). Observed value pairs: `("NO_RULE_WILL_BE_PUBLISHED","ALWAYS")` x18, `("RULE_PUBLISHED","ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET")` x3. Fix in a test: the key set equals `{"decision_state","resolution_condition"}` for all 21, the values equal the reader's, and the counter equals the two pairs above. No other consumer reads `resolution_basis` (grep: only `demo1a_applicability_resolution.py`, `demo3_control_evaluators.py:84` key-set entry, the v1 pinned file, `test_demo1a_applicability_resolution.py`, one line in `test_demo3_pregate_refusals.py`).

### Q3. The reader's public API (`src/hayes_verify/ems_v2_decision_reader.py`)
- `load_inputs(repo_root: Path) -> ReaderInputs` (:1070-1079): reads `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`, its `.git-blob`, `docs/ems_v2/ems_v2_target_classification_riskmvp_42aa362c.json`, `schemas/ems_v2_target_classification.schema.json` through pathlib only.
- `ReaderInputs(authority_bytes, sidecar_bytes, record_bytes, schema_bytes, authority_path, record_path)` NamedTuple (:116-122); `Parsed(inputs, doc, record, schema)` (:125-129).
- `parse_inputs(inputs) -> tuple[Parsed | None, list[str]]` (:259-286): container/type checks, strict UTF-8 JSON-object parse (duplicate keys and NaN refused, depth <= 32). It does **not** run DR01..DR22; only `read_decisions` does (`_checked`, :927-936). So call `read_decisions` first (it raises `DecisionReaderRefusal(problems)` on any problem), then `parse_inputs` for the two copied fields.
- `read_decisions(inputs) -> DecisionRead` (:965-1019). `Decision(control_id, control_name, decision_state, result, resolution_condition, not_applicable_rule, default_applicability_result)` (:132-139). `DecisionRead(authority_path, authority_blob, authority_id, authority_version, record_path, target_repository, target_commit, facts, prerequisites, unknown_treatment, state_counts, result_counts, decisions)` (:142-155); `authority_blob = sidecar_bytes[:40].decode("ascii")` (:1007). Measured: `authority_version == "2.0.3"`, `authority_id == "EMS-AA3-ARCHIVE-APPLICABILITY-AUTHORITY-2.0.3"`, 80 decisions.
- `blob_id(data: bytes) -> str` (:158-160): `sha1(b"blob %d\0" % len(data) + data)`. Measured `blob_id(authority_bytes) == e8637ed0aa94f616be1edcb96edb65a4d5a6843e` (DR18 enforces sidecar == this).
- **Where the two copied fields live:** `Parsed.doc["controls"][i]` is an object with keys `archive_evidence_capability, archive_population_membership, assessment_semantics, catalog_scope, classification_prerequisites, classification_unknown_treatment, control_id, control_name, decision_ids, default_applicability_result, not_applicable_authority, not_applicable_decision_state, not_applicable_rule, required_non_repository_authority, target_type, unresolved_reason`. So `unresolved_reason` and `required_non_repository_authority` are plain top-level keys of each control object. The reader does not type-check them (DR04 checks only the seven `CONTROL_FIELDS`, :53-61), so the builder must itself refuse a control whose value is not a non-empty `str`.
- The reader needs the classification record and schema to resolve `RULE_PUBLISHED` controls (`condition_key`, :950-962); the builder gets them through the same `ReaderInputs`.

### Q4. Does the not-wired gate (`tests/test_ems_v2_decision_reader_purity.py`) go red in Phase 62?
**Yes, deterministically**, the moment `src/hayes_verify/ems_v2_run_records.py` contains the substring `ems_v2_decision_reader` anywhere (import, docstring, comment or string; any use of the reader requires it).
- Assertion: `test_no_other_src_module_names_the_decision_reader` (`tests/test_ems_v2_decision_reader_purity.py:238-241`):
  ```python
  hits, scanned = files_naming_the_reader(REPO_ROOT / "src")
  assert hits == [MOD], hits
  assert scanned >= 80, scanned
  ```
  `files_naming_the_reader` (:116-128) reads every `src/**/*.py` (skipping `__pycache__`) and records any file whose bytes contain `READER_TOKEN = "ems_v2_decision_reader"` (:71). `hits` would be `['src/hayes_verify/ems_v2_decision_reader.py', 'src/hayes_verify/ems_v2_run_records.py']`, not `[MOD]`. [VERIFIED by reading the code; not run, since running would need the file to exist.]
- The other legs of that file are unaffected: `test_the_not_wired_walk_is_load_bearing` (:244-257) uses a copied tmp tree.
- Cannot be avoided by design: WBLD-01 requires the builder to consume the reader's decisions, and WGATE-01 (Phase 63) is written to allow exactly this ("`ems_v2_decision_reader` may be named only by `ems_v2_run_records.py` and its tests"). D62-03 says Phase 62 does not edit the not-wired gate, and D62-03/CONTEXT say to report, not decide.
- **This is a WREG-01 item for the developer, per test** (REQUIREMENTS WREG-01 permits an outcome change only for "a test named by a WBIND/WGATE/WOUT plan, or a golden accepted under WOUT-01"; this test is a WGATE-named test but the change lands one phase early). Options to put to the developer (the planner must not choose): (a) accept the red at Phase 62 end as a ruled known failure and fix it in Phase 63 (WGATE-01); (b) a minimal Phase 62 edit of `tests/test_ems_v2_decision_reader_purity.py:240` (the file is inside the seam, `Seam` bullet 4) widening the expected set to include the builder, with the full WGATE-01 narrowing still in 63; (c) a design where no src file names the reader (a duck-typed builder fed by test/writer code outside `src/`) -- contradicts the intent of Q5/WGATE-01 and is not recommended. The plan should schedule the phase-end run so the red is *observed and recorded* before any ruling is requested, and should keep builder commits separate from any edit to that gate test.
- Related, same file: `test_the_module_passes_the_crash_matrix_sweeps` / `test_the_module_hygiene_holds` act on the reader module only, so they are not affected.

### Q5. Sweeps that may reach `src/hayes_verify/ems_v2_run_records.py`, the staged JSON, or the new tests
Legend: FIRES = would fail/report if the builder is written naively; SAFE = reaches the file but passes as designed; NO = does not reach.

| Sweep (file:line) | Reach | Verdict and what to avoid |
|---|---|---|
| Crash-matrix `run_service_*` module-name lists (`test_run_service_crash_matrix.py:4805-4813, :5416-5423, :8043-8067`; `RUN_SERVICE_MODULE_NAMES`, `TRACKED_RUN_SERVICE_FILES`) | files matching `run_service_*.py` only (`path.match("run_service_*.py")`, :8050) | NO: the `ems_v2_` prefix is outside. FIRES only if someone names a new module `run_service_*` (memory: R45-04) |
| Crash-matrix tracked-src sweeps (13 tests, e.g. `test_no_tracked_src_module_has_unlisted_dynamic_name_access` :6450, `..._reaches_the_builtins_unlisted` :6604, `..._has_dynamic_resolution_reach` :7798, `..._rebinds_an_entry_global` :7904, `..._reaches_entry_or_stores_its_globals` :8919, `..._introspects_frames` :9215, `test_no_swept_src_file_holds_a_cr_after_crlf_stripping` :9322, `test_every_swept_src_file_matches_its_head_blob` :8779, `test_the_run_service_import_closure_holds_only_tracked_src` :7996) | every **tracked** `.py` under `src/` via `git ls-files -z -- src` (:6430-6447); untracked files are not swept | SAFE if the builder has no `getattr/hasattr/setattr` with non-literal names, no `globals()`, `__dict__`, `__globals__`, `.modules`, no string `builtins`/`__builtins__`/`run_service_entry`, no `inspect/pkgutil/pydoc`, no frame access, no `_seal`/`_first_refusal` names, LF only. **Hazard (docstring :8786-8788): `test_every_swept_src_file_matches_its_head_blob` fails if any tracked src file differs from HEAD, so commit the builder before running these.** The reader's own purity test already runs the same seven helpers on one module (`sweep_findings`, :131-151) -- reuse it for the builder so violations are caught pre-commit |
| `CONTROL_OUTCOMES` string-constant ban (`test_run_service_gates.py:29, :42, :61-71`, `OUTCOME_NAMES`) | `run_service_*.py` only; also `test_demo3_module_surface.py:143-156` (demo3 comparison/collector modules), `test_run_service_entry_gates.py:672-676` (entry only) | NO for `ems_v2_run_records.py`. The builder may use `"APPLICABLE"`/`"NOT_APPLICABLE"` strings. Do not copy them into any `run_service_*` module (not planned) |
| `KNOWN_TRUE`/`KNOWN_FALSE` ban (`tests/demo3_w1_builder.py:94-101`, `LIVE_PATH_GLOBS` :86-92 = `src/hayes_verify/demo2_*.py`, `demo3_*.py`, `docs/demo3/*`, `tests/fixtures/demo2|demo3/**`; test at `test_demo3_w1_reach.py:123-134`) | demo2/demo3 paths only | NO for `ems_v2_*` module and `docs/ems_v2/`. (Also `\bKNOWN_TRUE\b` would not match `ALL_NAMED_FIELDS_KNOWN_AND_NOT_ALL_CONDITIONS_MET`.) |
| Credential sweep (`test_aa4_suite_credential_sweep.py:144-146`: `gh[pousr]_[A-Za-z0-9]{36,}`, `github_pat_...{40,}`, PEM pair) over `git ls-files` plus untracked | whole repo | SAFE: 40-hex commit/blob strings do not match any pattern (the v1 file and the v6.4 vendored copy already contain 40-hex ids) |
| demo0 discovery-token classifier (`test_demo0_control_support_matrix.py:1057-1086` `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`; `demo0_component_discovery.py:220-241` token `applicability_state` over `src/hayes_verify/**/*.py`; `:292-313` `live_evaluat`; symbol definers `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence` :206, :246, :266) | all of `src/hayes_verify/` | **FIRES if** the builder contains the literal `applicability_state` (e.g. a variable/field so named) or `live_evaluat`, or defines those symbols. The builder will talk about `applicability` and `decision_state` constantly -- keep the compound `applicability_state` out. Reader precedent: `hygiene_problems` (:154-187) bans exactly these. Reuse that check in the builder's hygiene test |
| Activation-fact call-site guard (`test_demo0_authority_record.py:1250-1264`, `:1312-1328`) | all `src/hayes_verify/*.py` | SAFE unless the builder passes keyword args `activation_record`/`activation_record_git_state`/`record_git_state` or imports `classify_from_git_state` |
| demo3 seam isolation (`test_demo3_seam_isolation.py:198-206, :263-267`; `test_demo3_debt_seam_and_schema.py:123-130`) | `src/**/*.py` rglob | **FIRES if** a src file spells a tests-side demo3 module stem (`SEAM_MODULE_NAMES`, every `tests/demo3_*.py` stem, e.g. `demo3_design_gate`) in an import/name/constant, or the literal `TEST_ONLY_` + `SEAM` (`MARKER`, :53; allowed only in `demo3_control_evaluators.py`). The builder must not spell either; it uses `EMS_AUTHORITY` only |
| `EXIT_*` disjointness (`test_run_service_entry_gates.py:303-321, :681-688`) | all other `src/hayes_verify/*.py` | **FIRES if** the builder has a module-level `EXIT_x = <int>` (value set must equal `{0,2..14,20..27}`). Avoid exit-code constants |
| AA4 suite offline / lint (`test_aa4_suite_offline.py:524-556`, `test_aa4_suite_lint.py:135-152`) | filenames starting `aa4_`/`test_aa4_` or under `tests/fixtures/aa4_*` | NO (prefix `ems_v2_`) |
| Pinned-set test (`test_run_service_pins.py:103-107, :35-42`) | `src/hayes_verify/` entries with prefixes `aa4_ demo1a_ demo1b_ demo2_ demo3_` plus two named | NO: `ems_v2_run_records.py` is outside the glob. FIRES only if a new file is given one of those prefixes |
| demo1a adoption manifest byte-copy scan (`test_demo1a_adoption_manifest.py:530-543`, globs `src/hayes_verify/*.py`, `tests/test_*.py`, `schemas/*.json`) | those globs | SAFE (a byte copy of an origin population blob would be needed); `docs/` is outside both glob sets (:462-470) |
| Line-length/E501 regression gate (`tests/test_lint_line_length_regression.py`; ruff `line-length = 100`, `extend-select = ["E501"]`, `pyproject.toml:25-33`) | every **tracked** `.py` under `src/` and `tests/` (surface from `git ls-files`) | FIRES for any line > 100 columns in the builder or its tests. Hex literals: split or keep the line short |
| Shard manifest tests (`tests/test_suite_shard_partition.py:338` `test_every_test_file_is_assigned_to_exactly_one_shard`, `:392` counts/floor, `:407` 60-min ceiling; also `test_suite_shard_completeness.py`, `test_suite_shard_signed_list.py`) | `tests/test_*.py` on disk vs `tests/suite_shards.json` | FIRES until the R62-01 row is added in the same commit as each new `tests/test_ems_v2_*.py`. New file `tests/test_ems_v2_run_records.py` sorts at index 43 of shard-3's 58 entries (before `tests/test_ems_v2_target_classification.py`), i.e. mid-list: no neighbouring comma change (measured). Shard-3 is sorted (`files == sorted(files)` measured; the check is at `test_suite_shard_partition.py:126` per R59-03) |
| consumption-record test-source sweep (`test_demo1b_consumption_record.py:1172-1189, :925, :960`) | every `.py` under `tests/` at any depth | FIRES if a new test rebinds `monkeypatch` (`with ... as monkeypatch:`) or uses `monkeypatch.undo`, or names `demo1b_run` outside its homes. Use `with monkeypatch.context() as patch:` |
| Any whole-repo walker over `docs/` | -- | NO found: `tests/` names `docs/demo3`, `docs/run_service/*` (three files, exact paths) and `docs/*.md` records only; no test names `docs/ems_v2` except the `test_ems_v2_*` family |
| `.gitignore` | not edited | pinned population path (memory): do not touch |

### Q6. Existing purity / import-closure test pattern to reuse for SC4
- Helper: `tests/test_aa4_launcher_purity.py::import_closure(source: Path, module_name: str) -> (tops, dynamic_sites)` (:104-141) and `assert_pure` (:144-155); `FORBIDDEN_CALLS` = `__import__ import_module eval exec compile open print input breakpoint` (:51-62); it follows only first-party `hayes_verify.*` targets (`_spec_path`, :76-86) and adds the top name `hayes_verify` to `tops` whenever a first-party import is present.
- The reader's gate (`tests/test_ems_v2_decision_reader_purity.py`) is the template: `ALLOWED` (:52-54), `allowlist_problems` (:84-92), `PLANTED_IMPORTS` + `test_the_import_allowlist_is_load_bearing` (:198-220, planted violators written under `tmp_path`), `environment_reach` + `ENV_NAMES` (:55-70, :95-113) with `test_the_environment_name_check_is_load_bearing` (:227-235, in-memory `ast.parse` plants), `sweep_findings` (:131-151) with `PLANTED_SWEEPS` (:275-289), `hygiene_problems` (:154-187) with `test_the_module_hygiene_check_is_load_bearing` (:296-314), and the in-memory disarm/restore in `test_the_schema_reference_check_is_load_bearing` (:317-364, uses `with monkeypatch.context() as patch:`).
- **What must differ for the builder:** (1) its allowlist must add `hayes_verify` to `ALLOWED` (the reader's has none) **and** assert the first-party closure is exactly `{ems_v2_decision_reader, ems_v2_run_records}` -- `import_closure` returns only top names, so add a tiny helper that lists first-party `hayes_verify.*` import targets (reuse `purity._targets`). Add a planted `import hayes_verify.run_service_chain` violator to prove the closure leg is load-bearing. (2) `hygiene_problems` hard-codes `MOD` for the docstring-first-line rule and bans a 40-hex literal (:170); the builder legitimately holds two 40-hex constants, so write a builder-specific hygiene function (keep: token/symbol/ascii/cr/tab/length/bypass bans, the first line `src/hayes_verify/ems_v2_run_records.py --`; drop or invert the hex rule to "exactly the two pinned literals"). (3) `ENV_NAMES` reuse as is.
- Test-file naming for new tests: `tests/test_ems_v2_*.py` (the R62-01 row regex and the dispatch rule key off this prefix).

### Q7. v6.4 dispatch rule and its committed check (template for WGOV-01)
- Rule document: `.planning/v6.4-DISPATCH-RULE.md` (114 lines): quotes the rulings verbatim (Q9, Q11, R59-01, R59-03; each with the question as asked and the selected option), then "The v6.4 rule" (new-path globs; "new" = absent at base `2237ab9d23c4115551ed270b0f9a3774a4490020`; the one existing-file exception `tests/suite_shards.json`; the stop sentence), "Q11 baseline", "Plan section format" (a single heading `## Permitted paths (v6.4 dispatch rule)` then exactly six lines `- src/: `, `- schemas/: `, `- tests/: `, `- docs/: `, `- scripts/: ` (always `none`), `- .planning/ (only these): `, each `none` or backticked paths joined by `, `; union == frontmatter `files_modified`; plan cites the rule path), and a labelled "Agent reading, not a ruling" section.
- **The committed check is not a pytest.** It is `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt` (1427 lines, stdlib only, run as `./.venv/Scripts/python.exe -B <file> [--end <rev>] [--self-test]`, exits non-zero on any problem; Phase 61 result: `PLANS 36 / PROBLEMS 0`, `61-EREG-RESULT.md:55-58`). Legs D1 (ruling text pinned by sha256 and quoted verbatim in the rule), D2 (rule contents), D3 (plan census), D4 (per-plan section shape and paths), D5 (existing-path MDRT diff since base), D6 (no CR), D7 (manifest rows), D8 (add order: baseline before first non-`.planning/` add), D9 (whole tree outside `.planning/` since base). Its strict self-test arms a mutant per sub-rule, disarms only that sub-rule in memory, restores (COVERAGE check requires a mutant for every sid). `.py.txt` keeps it out of pytest collection and out of the lint gate; it is not in `tests/suite_shards.json`.
- **Recommended for v6.5:** the same arrangement -- `.planning/v6.5-DISPATCH-RULE.md` + `.planning/phases/62-.../62-DISPATCH-CHECK.py.txt` -- adapted as follows: heading `## Permitted paths (v6.5 dispatch rule)`; plan census regex over phases 62-64; the six-line section; the seam as the allowed-existing-path set instead of the v6.4 "new files only" globs; "new" = absent at the v6.5 base (Q8) and must carry an `ems_v2_` basename prefix (REQUIREMENTS "Seam": "New files carry an `ems_v2_` prefix"); D1 re-pinned to the v6.5 rulings (Q2, Q7, R62-01 plus the two amendments D62-01, D62-03 from `62-CONTEXT.md`); D7 re-written (Pitfall 3).
- **Seam as REQUIREMENTS states it** ("These paths may be edited"):
  - `src/hayes_verify/run_service_entry.py`, `src/hayes_verify/run_service_request.py`
  - `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`
  - "the tests of those three files" -- **not enumerated in the requirement.** Agent reading to put to the developer: `tests/test_run_service_entry.py`, `tests/test_run_service_entry_gates.py`, `tests/test_run_service_entry_sources.py`, `tests/test_run_service_request.py`, `tests/test_run_service_request_gates.py`, `tests/test_run_service_applicability_pin.py`. (Phase 62 edits none of them.) `tests/test_run_service_command.py:720-724` and the crash matrix also pin the entry's sha/path constants and may turn red in 63; whether they are "tests of" the entry is exactly the ambiguity the developer should settle before Phase 63 plans.
  - `tests/test_ems_v2_decision_reader_purity.py`
  - the expected and golden outputs that change, each accepted under WOUT-01
  - plus R62-01: `tests/suite_shards.json`, row-add only.
  - Never: the 45 byte-pinned files (`aa4_*`, `demo1a_*`, `demo1b_*`, `demo2_*`, `demo3_*` src files + `fixture_package_launcher.py` + the AA4 sealed-record schema, measured count 45), any `demo1a_*`/`demo1b_*` module, `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `.gitignore`.
- **Phase 62's permitted-paths content:** the only existing non-`.planning/` file is `tests/suite_shards.json` (R62-01). Everything else is new: `src/hayes_verify/ems_v2_run_records.py`, `docs/ems_v2/ems_v2_run_records_2_0_3.json`, `tests/test_ems_v2_run_records*.py`, and the `.planning/` files. `scripts/` stays `none`. The amendments to ROADMAP.md / REQUIREMENTS.md are `.planning/` edits: insert-only, byte-checked, with CRLF and the two bare CRs preserved (memory: ROADMAP edits corrupt line endings; use a Python byte-level insert and compare raw bytes before and after).

### Q8. The manifest check and the v6.5 base commit
- The v6.4 "R59-01 manifest check" is **leg D7 of `59-DISPATCH-CHECK.py.txt`** (`leg_d7`, sub-rules `D7.object`, `D7.lines`, `D7.rowline`, `D7.shard`, `D7.sorted`, `D7.facts`, `D7.in_tree`, `D7.add_commit`, `D7.at_add`, `D7.at_parent`): the manifest minus the ems_v2 rows equals the manifest at base as a parsed object, as a `json.dumps` string and line by line; each row is its own line at 8-space indent in shard-3 at its sorted place, present at its file's add commit and absent at that commit's first parent. The pytest-side companions are `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` (:338), the sortedness check (:126), the counts/floor test (:392), and `tests/test_suite_shard_completeness.py`.
- **Base-commit derivation.** v6.4's base `2237ab9d23` is the commit "open milestone v6.4 ..." (`git log`: `2237ab9d23 docs(v6.4): open milestone v6.4 EMS 2.0.3 Decision Reader`). The exact analogue is `f46c390cc9` = "docs(v6.5): open milestone v6.5 EMS 2.0.3 Wiring". Measured: `git diff --name-only f46c390cc9 e4a67c9e93 -- . ':!.planning'` is empty, so no non-`.planning/` byte differs between the opening commit and today's HEAD, and the two candidates yield identical checks; `tests/suite_shards.json` last changed at `4b01d7bb52` (Phase 61), before both. **Recommend `f46c390cc9` (full sha `f46c390cc9...` to be taken from `git rev-parse f46c390cc9` at planning time and pinned in the rule), derivation: "the v6.5 opening commit, as v6.4 used its opening commit; verified no non-`.planning/` change since".** `e4a67c9e93` (current HEAD) is the safe alternative; it is not recommended because it moves with every planning commit unless pinned, and it is not the natural named commit. State the derivation in the plan, as R62-01 requires.
- **Both candidates already contain the seven v6.4 rows** `tests/test_ems_v2_{decision_reader, decision_reader_purity, decision_view, pin_copy, target_classification, target_questions, verify_record}.py` (`tests/suite_shards.json:110-116`).

### Q9. WREG-01 baseline test set (D62-05) and how v6.4 recorded it
- v6.4 precedent (`59-EREG-BASELINE-RUN.txt`): two runs recorded as text, `# run: A` / `# run: B`, each with `# command`, `# run_commit`, `# date`, `# window_utc`, `# worktree_diff_names`, `# worktree_diff_sha256`, `# kernel_power_506_507`, `# pytest_exit`, then one `PASSED|FAILED|... <nodeid>` line per node from `pytest -q -rA`, then `# final:`. Run A (1089 passed, 613 s): `tests/test_run_service_pins.py tests/test_demo1a_applicability_resolution.py tests/test_run_service_applicability_pin.py tests/test_demo3_w1_reach.py tests/test_demo1a_w1_diagnosis.py tests/test_run_service_crash_matrix.py tests/test_demo1a_target_allowlist_pins.py tests/test_demo3_debt_pins.py tests/test_demo1a_certification.py tests/test_v62_closing_packet.py`. Run B (348 passed, 335 s; the agent-chosen watchlist of sweep/gate tests): `tests/test_suite_shard_partition.py tests/test_demo2_fixture_sweep.py tests/test_aa4_suite_credential_sweep.py tests/test_lint_line_length_regression.py tests/test_demo1b_consumption_record.py tests/test_demo1b_acceptance_gate_record.py tests/test_aa4_suite_lint.py tests/test_suite_shard_completeness.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_six_tools.py tests/test_v61_closing_packet.py tests/test_demo3_debt_suite_measurement.py`. The compare script is `59-EREG-COMPARE.py.txt` (`--baseline X --phase-end Y --runs A,B --uncompared C,D`; exit 0 only for `CHANGES 0`; the baseline's sha256 is pinned in the script's `PHASE59_PIN` and "has no option", so a v6.5 baseline needs a copy of the script with its own pin).
- **Proposed v6.5 baseline set (D62-05 minimum plus the sweeps this phase actually touches).** Command shape for every run: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <files>` (the `--basetemp` is already in `pyproject.toml` addopts; do not pass it; guard hook denies it). Background only (executor watchdog kills 600 s silence; memory), one pytest process at a time, check Kernel-Power 506/507 around each window.
  - **Run A (D62-05 minimum):** all 50 `tests/test_run_service_*.py` files (enumerated by glob at baseline time; includes `test_run_service_pins.py`, `test_run_service_applicability_pin.py` -- its module fixture resolves via the sibling `../ems` checkout, ~62 s, and its outcome is whatever it is at baseline -- and the crash matrix), `tests/test_demo3_control_evaluators.py`, `tests/test_demo3_evaluator_output.py`, and the seven `tests/test_ems_v2_*.py`.
  - **Run B (sweeps the new module/tests can reach, agent choice, not a ruling):** `tests/test_demo3_module_surface.py tests/test_demo3_seam_isolation.py tests/test_demo3_debt_seam_and_schema.py tests/test_demo3_w1_reach.py tests/test_demo0_authority_record.py tests/test_demo0_control_support_matrix.py tests/test_demo1a_adoption_manifest.py tests/test_demo1b_consumption_record.py tests/test_aa4_suite_credential_sweep.py tests/test_lint_line_length_regression.py tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py tests/test_suite_shard_signed_list.py tests/test_demo3_debt_pins.py tests/test_v62_closing_packet.py`. (Add any `test_demo0_*component*` file that names `demo0_component_discovery`; the test at `test_demo0_control_support_matrix.py:1057` is the one that exercises it.)
  - **Also a non-pytest part of WREG-01:** `git diff --quiet <base> -- 'src/hayes_verify/aa4_*.py' 'src/hayes_verify/demo1a_*.py' 'src/hayes_verify/demo1b_*.py' 'src/hayes_verify/demo2_*.py' 'src/hayes_verify/demo3_*.py' src/hayes_verify/fixture_package_launcher.py schemas/aa4_sealed_run_record.schema.json docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json .gitignore` -- measured exit 0 both working-tree-vs-`f46c390cc9` and `f46c390cc9`-vs-HEAD at research time; `git ls-files` over the first seven globs returns 45 paths. Record this command and its exit code in the baseline record.
- Time: v6.4's two runs took ~15 min combined; the 49 additional run_service files are unmeasured, so the planner should schedule baseline measurement as its own task, background, with the elapsed time recorded. [ASSUMED: total under ~1 h; not measured]
- Order constraint (SC1, D8-style): the baseline record commit must be a strict ancestor of the first commit that adds a non-`.planning/` file. The adapted check should assert this (v6.4 leg D8).

### Q10. The 45 byte-pinned files of `tests/test_run_service_pins.py`
- The pinned set is every `src/hayes_verify/<prefix>*.py` directly in that directory for prefixes `aa4_`, `demo1a_`, `demo1b_`, `demo2_`, `demo3_`, plus `schemas/aa4_sealed_run_record.schema.json` and `src/hayes_verify/fixture_package_launcher.py`; `PINNED_COUNT = 45`, opening commit `ba327723bc234c68ba6e935f6d896cd445424098` (`test_run_service_pins.py:11-14, :35-42, :194`). Measured at HEAD: `git ls-files` over those patterns returns exactly 45 paths.
- Phase 62's plan surface (new `ems_v2_*` src/tests/docs paths, one existing `tests/suite_shards.json` row, `.planning/` files) names **none** of them, and none of the new files carries a pinned prefix, so `test_the_glob_set_equals_the_set_at_the_v6_opening_commit` stays green. Read-only dependencies on pinned files (the builder's tests call `demo3_control_evaluators` predicates and `demo3_fixture_run.document_kind_of`) do not edit them. [VERIFIED]

## Common Pitfalls

### Pitfall 1: The not-wired gate goes red as soon as the builder exists (Q4)
**What goes wrong:** `test_no_other_src_module_names_the_decision_reader` fails (`hits == [MOD]`).
**Why:** the builder must name the reader; WGATE-01 (Phase 63) is the planned narrowing.
**How to avoid:** do not "fix" it in Phase 62 without the developer; run the file at baseline (green), then at phase end (expected red, one node), and put that node to the developer. Keep the builder's reader import in one commit that is easy to describe.
**Warning signs:** a plan task that edits `tests/test_ems_v2_decision_reader_purity.py` without a ruling.

### Pitfall 2: `EXIT_*`, `print`, `sys`, `os`, `argparse` in the writer
**What goes wrong:** `test_the_entry_exit_codes_are_disjoint_from_every_other_module` (`test_run_service_entry_gates.py:681-688`) or the purity closure fires; a `print` is a `FORBIDDEN_CALLS` member.
**How to avoid:** the writer is `if __name__ == "__main__": write_staged(Path(__file__).resolve().parents[2])`, pathlib only, no output, no exit constant. A refusal raises, so the process exits non-zero by itself.

### Pitfall 3: Reusing v6.4's D7 unchanged
**What goes wrong:** `leg_d7` strips every row matching `EMS_ROW_RE = ^tests/test_ems_v2_[a-z0-9_]+\.py$` (`59-DISPATCH-CHECK.py.txt:67, :636`) and then requires the result to equal the **base** manifest. At the v6.5 base the manifest already holds seven such rows, so the stripped manifest differs from base and D7 fails even with no v6.5 row.
**How to avoid:** compute `new_rows = rows(rev) - rows(base)`; require each to match the ems_v2 test regex; strip only those; compare to base as object, `json.dumps` and bytes line-by-line. Also adapt D9/D4 `base_exists` probing and D8 to the v6.5 base. Keep the strict self-test pattern (armed / disarmed / restored per sub-rule) and pre-register the ruled-section sha256 values in the check (D1.pin), not in the plan text only.

### Pitfall 4: A sort position at the end of shard-3
**What goes wrong:** a row whose sorted place is the end of the list makes the previous line gain a comma, so "no existing line changes" (R59-03) is unsatisfiable and the case "comes back to the developer" (`59-RULINGS-PLAN.md` correction).
**How to avoid:** name new test files so they sort mid-list. Measured positions in shard-3 (58 entries): `tests/test_ems_v2_run_records.py`, `tests/test_ems_v2_run_records_purity.py` and `tests/test_ems_v2_staged_records.py` all sort at index 43 (before `tests/test_ems_v2_target_classification.py`); `tests/test_ems_v2_dispatch_rule.py` at 42. Do not name a test `tests/test_ems_v2_z...` or anything sorting after `tests/test_ems_v2_verify_record.py` unless another entry follows.

### Pitfall 5: A tracked-src sweep run before the builder is committed (or after it is only staged)
**What goes wrong:** `test_every_swept_src_file_matches_its_head_blob` (`test_run_service_crash_matrix.py:8779-8797`) compares the index list with HEAD's; a staged-but-uncommitted add fails it, and its docstring says "commit src before running the crash matrix".
**How to avoid:** the plan commits the builder (with its row) first, then runs the crash matrix; use the builder's own `sweep_findings` test pre-commit.

### Pitfall 6: Test hygiene sweeps over `tests/`
**What goes wrong:** `with monkeypatch.context() as monkeypatch:` or any rebinding of `monkeypatch` fails the full-suite-only consumption-record sweep (`test_demo1b_consumption_record.py:925, :960`); bypass tokens are banned by the reader-style test (`test_the_module_never_bypasses_a_check`, :367-371); in-repo `--basetemp` trips the credential sweep (config already sets `.pytest-temp`; never add a second).
**How to avoid:** `with monkeypatch.context() as patch:`; never write `pytest.sk` + `ip`, `xfa` + `il` style tokens.

### Pitfall 7: Hand-pinned figures chosen from the executor's own output
**What goes wrong:** circular evidence (memory: "pre-register ground truth before dispatch").
**How to avoid:** the plan pre-registers 15340 bytes and sha256 `f1570977...ccc6` (measured here, independent), the 21/18/3 split, the three RULE_PUBLISHED ids, and the 4-field difference set; the test asserts them as constants plus re-derivation.

### Pitfall 8: Putting the staged file where a later phase's swap or a walker would collide
**What goes wrong:** a file named `docs/run_service/ems_v2_*.json` sits in the directory `test_run_service_command.py:75`/`replay` read; or any path under `schemas/contracts/generated` is walked by the component-discovery signatures.
**How to avoid:** `docs/ems_v2/ems_v2_run_records_2_0_3.json` (CONTEXT's own example; five v6.4 files already live there without sweep fallout).

### Pitfall 9: ROADMAP/REQUIREMENTS amendment edits
**What goes wrong:** the Edit tool normalises LF lines in mixed-ending files; ROADMAP has CRLF plus two bare CRs (memory; commit `dcf21385f0` message). `roadmap.update-plan-progress` corrupts endings.
**How to avoid:** insert-only, by a Python byte-level script; compare raw bytes before/after; write tracking by hand; commit with explicit paths (`gsd-sdk commit` with empty `--files` stages all of `.planning/`).

### Pitfall 10: `fixture_package_launcher._citations_bound` is v1-bound and byte-pinned
Observation for Phase 63 planning only (not Phase 62): `fixture_package_launcher._citations_bound` (`fixture_package_launcher.py:75-91`) compares each record's citation to `resolution.CONFIRMED_EMS_PIN` (62a8955). It is in the 45-file pinned set and cannot change; any 63 plan that routes 2.0.3 records through it will refuse. The run service has its own copy (`run_service_entry._applicability_bound`, :567-598) that takes the triple from the manifest pin. The staged file is not read by either in Phase 62.

## Code Examples

### The serialiser (pin equality is itself a test)
```python
# Source: src/hayes_verify/run_service_request.py:277-279 and run_service_chain.py:148-150
def canonical_bytes(records: dict) -> bytes:
    return (json.dumps(records, indent=2, sort_keys=True) + "\n").encode("utf-8")
# test: canonical_bytes(x) == chain.record_bytes(x) == request_contract.canonical_text(x).encode("utf-8")
```

### Re-derivation test skeleton (WREC-01 / SC3)
```python
# Source: pattern of tests/test_run_service_applicability_pin.py:72-112 and tests/test_ems_v2_decision_reader.py
def test_the_staged_records_equal_a_fresh_derivation() -> None:
    inputs = reader.load_inputs(REPO_ROOT)
    fresh = rr.build_records_bytes(inputs, APPROVED_CONTROL_IDS)
    staged = STAGED_PATH.read_bytes()
    assert fresh == staged and len(staged) == 15340 and sha256(staged) == STAGED_SHA256
    records = json.loads(staged)
    assert sorted(records) == sorted(APPROVED_CONTROL_IDS) and len(records) == 21
    assert {r["applicability_source"] for r in records.values()} == {"EMS_AUTHORITY"}
    wanted = [{"blob": "e8637ed0aa94f616be1edcb96edb65a4d5a6843e",
               "ems_commit": "1544dc19ba235d732c832d1651895550ed5a265d",
               "path": "registry/archive_assessment_applicability_authority_v2.json"}]
    assert all(r["applicability_rule_citations"] == wanted for r in records.values())
    assert demo3_fixture_run.document_kind_of(records) == demo3_fixture_run.PACKAGE_KIND
    assert not any(ev._applicability_malformed(r) or ev._applicability_unstamped(r)
                   or ev._applicability_not_resolved(r) for r in records.values())
```
(Calling underscore predicates of a byte-pinned module from a test is read-only and is how `test_demo3_*` tests already exercise Gate 1; the planner may instead drive `evaluate_every_control`, as `test_demo3_seam_isolation.py:274-277` does.)

## Runtime State Inventory

Not a rename/refactor/migration phase (new files only; the install over the v1 file is Phase 63). Stated explicitly for the one adjacent item:
- Stored data: none -- the staged file is not read at run time in Phase 62.
- Live service config / OS-registered state / secrets: none -- no run, no service, no credential (CLAUDE.md Scope).
- Build artifacts: none; `__pycache__` is ignored by the sweeps that matter (`files_naming_the_reader` skips it, :122-124).

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| v1 chain resolves live from `../ems` at 62a8955; all 21 `APPLICABILITY_UNRESOLVED` / `EMS_NOT_APPLICABLE_RULE_ABSENT` | 2.0.3 vendored copy + target classification record, read offline by a bytes-in reader; all 21 `APPLICABLE` | v6.4 shipped 2026-11-22 (`b44670ea8d`) | evaluators run for the first time once Phase 63/64 land; Phase 62 only produces the file |
| v6.4 "new files only" rule (Q9) | v6.5 seam: existing edits allowed only on the Q2/Q7 list | v6.5 Q7 | the dispatch check inverts its D4/D5/D9 logic from "no existing change" to "existing change only inside the seam" |

**Deprecated/outdated:** nothing in this phase's stack.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The REQUIREMENTS phrase "the tests of those three files" means the six files listed in Q7 | Q7 | If the developer means a narrower/wider set, the dispatch rule's seam list and the Phase 63 plans must follow; Phase 62 is unaffected (it edits none) |
| A2 | Total wall time of the proposed WREG-01 runs is about an hour or less | Q9 | The 49 run_service files beyond the crash matrix are unmeasured; a longer run only changes scheduling, not correctness |
| A3 | `f46c390cc9` is the better "v6.5 base" (opening-commit analogue); `e4a67c9e93` is an equivalent alternative today | Q8 | Neither changes any check outcome now (no non-`.planning/` change between them); only the pinned text differs. The planner states the derivation, as R62-01 asks |
| A4 | The `resolution_basis` keys `decision_state`/`resolution_condition` are acceptable to the developer | Q2 | D62-04 leaves the names to the planner and requires only that a test fix them; low risk, trivially renamed before commit |
| A5 | The builder's `__main__` writer needs no `sys` import and can live in `ems_v2_run_records.py` | Architecture | If a CLI with arguments is wanted, the allowlist must grow or the writer must move outside `src/` (a `tests/` helper or a `.planning` script) |

## Open Questions (RESOLVED)

1. **The red not-wired gate in Phase 62 (Q4).**
   - Known: `test_no_other_src_module_names_the_decision_reader` (`tests/test_ems_v2_decision_reader_purity.py:238-241`) fails once the builder names the reader; D62-03 says Phase 62 does not edit the gate; WGATE-01 narrows it in 63.
   - Unclear: whether the developer accepts one known red node at the Phase 62 end (option a) or wants a minimal widening edit now (option b).
   - Recommendation: put it to the developer per test at the phase-end WREG-01 step, with the observed failure text; do not edit the file before the ruling. **RESOLVED** by developer ruling R62-02 (62-RULINGS-PLAN.md): minimal exact-list widening in 62, in the builder commit (plan 62-03).
2. **What "the tests of those three files" are (Q7).** Planner proposes the six-file list; the developer confirms or corrects before the dispatch rule is committed (or the rule records it as "agent reading, not a ruling", as v6.4 did). **RESOLVED** by developer ruling R62-03: exactly those six files.
3. **Baseline set and run split.** Planner proposes Q9's A/B; developer is not required to rule (D62-05 delegates), but the plan should label Run B an agent choice. **RESOLVED** by plan 62-02: Run A is the D62-05 minimum; Runs B and C are labelled an agent choice.
4. **Whether the dispatch check should also assert the D62-01/D62-03 amendments** (the ROADMAP/REQUIREMENTS text is not yet edited). Recommendation: the rule records both amendments citing `62-CONTEXT.md` (D62-03 asks for this); the check pins the amendment text's sha256 as D1.pin does for the rulings. **RESOLVED** by plan 62-01: the rule quotes both blocks and legs D1.amend_pin / D1.amend_quote pin them.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | CPython 3.12 (launcher -> `Python312`) | none needed; bare `python` is hook-denied |
| pytest + `-p tests.aa4_suite_netblock` | tests | yes (existing config) | per venv | -- |
| `git` read-only verbs | dispatch check, baseline, diffs | yes | -- | -- |
| Sibling `../ems` checkout | `test_run_service_applicability_pin.py::resolved_records` fixture (existing test; read by the test, not by this phase) | present at `C:\temp\standars\ems` | -- | its outcome is recorded at baseline whatever it is |
| Git Bash | shell | flaky: exited 5 (`add_item`) intermittently during this research and recovered on retry | -- | PowerShell; confirm output files exist after a start-up crash (memory) |
| slopcheck / registry | -- | not needed (no packages) | -- | -- |

**Missing dependencies with no fallback:** none. **With fallback:** Git Bash start-up crash -> retry or PowerShell.

## Validation Architecture

`.planning/config.json` has no `nyquist_validation` key, so it is treated as enabled.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (venv), plus a stdlib script check for governance |
| Config file | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`, ruff `line-length = 100`, `E501`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_run_records.py tests/test_ems_v2_run_records_purity.py` |
| Full suite command | not run in this phase (Q12: once, at Phase 64, background, ~5.5 h). Phase-end targeted runs are Q9's Run A and Run B |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| WGOV-01 | every v6.5 plan has a permitted-paths section; every existing-file path listed is in the seam; manifest minus new rows == base | script check (+ self-test) | `./.venv/Scripts/python.exe -B .planning/phases/62-.../62-DISPATCH-CHECK.py.txt --end HEAD` (exit 0, `PROBLEMS 0`) and `... --self-test` | Wave 0 (new) |
| WGOV-01 | baseline measured and committed before the first non-`.planning/` add | script check leg (D8 analogue) | same command | Wave 0 (new) |
| WBLD-01 | 8-key record, stamp `EMS_AUTHORITY`, code `RESOLVED_APPLICABLE`, citation triple, basis keys | unit | `... pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_run_records.py` | Wave 0 (new) |
| WBLD-01 | no decision other than APPLICABLE yields RESOLVED_APPLICABLE; non-APPLICABLE refuses and writes nothing (load-bearing leg) | unit, in-memory disarm/restore | same file, `test_a_non_applicable_decision_never_yields_resolved_applicable`, `test_the_non_applicable_refusal_is_load_bearing` | Wave 0 (new) |
| WBLD-01 (SC4) | builder pure: import closure allowlisted, no env/process/network names, sweeps clean, hygiene | unit | `... tests/test_ems_v2_run_records_purity.py` | Wave 0 (new) |
| WREC-01 | staged file == fresh derivation byte-for-byte; 21 ids == `APPROVED_CONTROL_IDS`; uniform stamp; triple; Gate 1 accepts; serialiser == `canonical_text` | unit | `... tests/test_ems_v2_run_records.py::test_the_staged_records_equal_a_fresh_derivation` | Wave 0 (new) |
| WREC-01 | the live v1 file is untouched in Phase 62 | git + existing test | `git diff --quiet f46c390cc9 -- docs/run_service/PINNED_APPLICABILITY_RECORDS.json` (exit 0) and `tests/test_run_service_applicability_pin.py::test_the_pinned_file_digest_is_the_constant` | existing |
| WREG-01 | 45 pinned + `demo1a_*`/`demo1b_*` + profile + `.gitignore` diff-quiet | git | the `git diff --quiet <base> -- <paths>` command in Q9 (exit 0) | n/a (command) |
| WREG-01 | pins test passes | existing | `... tests/test_run_service_pins.py` | existing |
| WREG-01 | baseline vs phase-end node-by-node | script | `59-EREG-COMPARE.py.txt` copy pinned to the v6.5 baseline sha256 (`CHANGES 0` or findings to the developer) | Wave 0 (copy) |
| shard rows (R62-01) | each new `tests/test_ems_v2_*.py` has exactly one added shard-3 line | pytest + script | `... tests/test_suite_shard_partition.py tests/test_suite_shard_completeness.py` and dispatch check leg D7' | existing + Wave 0 |

### Sampling Rate
- **Per task commit:** the quick run command above (plus `ruff check <only the files the task edited>` -- never repo-wide, never `--fix`).
- **Per wave merge:** Run B subset that the wave could affect (`test_ems_v2_decision_reader_purity.py`, `test_suite_shard_partition.py`, `test_lint_line_length_regression.py`, `test_demo3_seam_isolation.py`, `test_run_service_entry_gates.py::test_the_entry_exit_codes_are_disjoint_from_every_other_module`), after the builder commit.
- **Phase gate:** Run A and Run B in the background, compared with the baseline; dispatch check `--end HEAD` and `--self-test`; the `git diff --quiet` command; every outcome change listed per test for the developer (expected: the one node in Q4) before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `.planning/v6.5-DISPATCH-RULE.md`, `62-DISPATCH-CHECK.py.txt` (adapted from the v6.4 check), `62-WREG-BASELINE-RUN.txt`, a v6.5 copy of the compare script with its own baseline sha pin -- all `.planning/`, all before the first source edit.
- [ ] `tests/test_ems_v2_run_records.py`, `tests/test_ems_v2_run_records_purity.py` (or one file) + their shard-3 rows.
- [ ] No framework install needed.

## Security Domain

`security_enforcement` is not set to false in config, so this section applies.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no credential, no run, no GitHub App use in this phase (CLAUDE.md Scope) |
| V3 Session Management | no | -- |
| V4 Access Control | partial | the seam itself is an access control on which paths a plan may edit: the dispatch check |
| V5 Input Validation | yes | the reader's DR00..DR22 refusal rules; builder refuses a missing/duplicate control id, a non-str copied field, any non-APPLICABLE result |
| V6 Cryptography | no hand-rolled crypto | git blob id via the reader's `blob_id`; sha256 via `hashlib` in tests only |
| V10/V14 supply chain & integrity | yes | byte-for-byte re-derivation of the committed artifact; byte pins untouched |

### Known Threat Patterns for this phase
CLAUDE.md requires each `mitigate` row to name its enforcing check. The checks below are existing or created by the named task of the Phase 62 plans; the planner should name them in the plan's `<threat_model>` and say which task creates each new one.

| Pattern | STRIDE | Standard Mitigation (named enforcing check) |
|---------|--------|---------------------|
| A non-APPLICABLE decision is recorded as `RESOLVED_APPLICABLE` | Tampering / Spoofing | `test_a_non_applicable_decision_never_yields_resolved_applicable` with in-memory leg `test_the_non_applicable_refusal_is_load_bearing` (new, builder-test task) |
| Staged file drifts from the builder or is hand-edited | Tampering | `test_the_staged_records_equal_a_fresh_derivation` (byte equality + pinned length and sha256) (new) |
| Records cite the wrong authority (v1 triple, wrong blob) | Spoofing | the citation assertions in the same test, plus `test_the_pin_record_literals_match_the_builder_constants` pinning commit/path/blob against `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` bytes (new) |
| Builder gains git/subprocess/env/network or dynamic-call reach | Elevation / Info disclosure | `test_the_builder_import_closure_is_allowlisted` (+ `_is_load_bearing` with planted violators incl. `run_service_chain`), `test_the_builder_names_no_environment_process_or_network_access` (+ load-bearing), `test_the_builder_passes_the_crash_matrix_sweeps` (all new, purity-test task) |
| Reader leaks into the run-service closure early | Tampering | existing `test_no_other_src_module_names_the_decision_reader` (will go red for the builder itself -- ruled by the developer, Q4); `run_service_*` closure unchanged is guarded by existing `test_the_run_service_import_closure_holds_only_tracked_src` |
| A plan edits a file outside the seam or lists no permitted-paths section | Tampering | `62-DISPATCH-CHECK.py.txt --end HEAD` exits 0 (`PROBLEMS 0`) and `--self-test` passes (new, Wave-0 task) |
| A byte-pinned file, profile or `.gitignore` is touched | Tampering | `git diff --quiet f46c390cc9 -- <the 45 + profile + .gitignore>` exits 0, and `tests/test_run_service_pins.py` (existing) |
| The live v1 records file is overwritten before the Phase 63 swap | Tampering | `git diff --quiet f46c390cc9 -- docs/run_service/PINNED_APPLICABILITY_RECORDS.json` exits 0; `test_the_pinned_file_digest_is_the_constant` (existing) |
| Shard manifest changed beyond the R62-01 rows | Tampering | dispatch-check D7' (new rows only, one line each, sorted, same-commit; stripped == base) and `tests/test_suite_shard_partition.py` (existing) |
| An agent records a ruling the developer did not give (cf. T-1-07) | Repudiation | every ruling in the dispatch rule is quoted verbatim and sha256-pinned by D1.pin of the check; the rule labels agent readings; no `checkpoint:human-verify` is needed in 62 because D62-01..05 and R62-01 are already given at the main session -- but any new judgement (Q4 options, Q7 enumeration) goes to the developer, never auto-approved |
| Wrong interpreter (T-1-28) / destructive git verb (T-1-11) | Elevation | existing hook `scripts/claude_hooks/guard.py` (denies bare `python`, `git clean/reset/stash/checkout --`, `--basetemp`, concurrent pytest); dispatch prompts name the hand-revert path |

## Sources

### Primary (HIGH confidence)
- Repository files read in this session (paths and lines cited inline): `src/hayes_verify/ems_v2_decision_reader.py`, `demo3_control_evaluators.py`, `demo1a_applicability_resolution.py`, `run_service_entry.py`, `run_service_request.py`, `run_service_chain.py`, `demo3_fixture_run.py`, `fixture_package_launcher.py`, `demo0_component_discovery.py`; `tests/test_ems_v2_decision_reader_purity.py`, `test_aa4_launcher_purity.py`, `test_run_service_applicability_pin.py`, `test_run_service_pins.py`, `test_run_service_crash_matrix.py`, `test_run_service_entry_gates.py`, `test_run_service_gates.py`, `test_demo3_seam_isolation.py`, `test_demo3_debt_seam_and_schema.py`, `demo3_w1_builder.py`, `test_demo0_authority_record.py`, `test_demo0_control_support_matrix.py`, `test_demo1b_consumption_record.py`, `test_suite_shard_partition.py`, `suite_shards.json`; `.planning/v6.4-DISPATCH-RULE.md`, `59-DISPATCH-CHECK.py.txt`, `59-EREG-COMPARE.py.txt`, `59-EREG-BASELINE-RUN.txt`, `61-EREG-RESULT.md`, `v6.5-MILESTONE-START-RULINGS.md`, `REQUIREMENTS.md`, `ROADMAP.md:2824-2847`, `62-CONTEXT.md`, `62-RULINGS-PLAN.md`; `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md`.
- Measurements (venv interpreter, scratch scripts outside the repo): reader outputs, record byte form, prototype build, Gate 1 acceptance, shard-3 sort positions, `git diff --quiet` exits, `git ls-files` pinned count, `git ls-files --eol`, `git config core.autocrlf`.

### Secondary / Tertiary
- none (no web sources were needed; no Context7 lookup applies to in-tree code).

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- stdlib plus the shipped reader; no new packages.
- Architecture: HIGH -- prototype produced the 21 records, all pass Gate 1; only the choice of `resolution_basis` names and the writer's placement are judgement.
- Pitfalls / sweeps: HIGH for the named files and lines (read directly); MEDIUM on completeness of the whole-repo sweep list -- the tracked-src and `tests/` walkers were enumerated by grep, but not executed against a real builder, so the plan must keep the post-commit targeted runs (Q9 Run B) as the catch-all.
- Q4 (the red gate): HIGH by code reading; not executed.

**Research date:** 2026-11-22
**Valid until:** the next commit that touches `src/`, `tests/` sweeps or `tests/suite_shards.json` (check `git diff --name-only f46c390cc9 HEAD -- . ':!.planning'` is still empty); otherwise 30 days.
