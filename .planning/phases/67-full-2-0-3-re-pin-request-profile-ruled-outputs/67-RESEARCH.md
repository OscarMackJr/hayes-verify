# Phase 67: Full 2.0.3 Re-pin -- Request, Profile & Ruled Outputs - Research

**Researched:** 2026-11-29
**Domain:** run-service request contract, manifest/journal schemas, approved-profile digest, output-regeneration harness (Python 3.12, fixture-only)
**Confidence:** HIGH on code facts (each claim is a file:line read or an in-memory measurement made this session); MEDIUM on the pre-registered node set (measured with a placeholder profile digest, so the SET of reds is measured, their final values are not)

Claim tags: **[MEASURED]** read from the tree or produced by an in-memory rehearsal this session. **[INFERRED]** derived by reading, not executed. **[CITED]** taken from a committed record. **[ASSUMED]** needs the developer. Nothing here is a ruling: every "recommended" is an agent recommendation the orchestrator must put to the developer.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

- **D67-01 -- Two profile checkpoints.** Checkpoint 1, early: the file choice only (new profile file, leaving `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` and the 45 pinned src files untouched, or an edit of that profile). A plan then builds the 2.0.3 profile in the chosen form and measures its digest. Checkpoint 2: the digest approval, shown with the profile diff. No regeneration starts before checkpoint 2. [Selected: "Two checkpoints (Recommended)"]
- **D67-02 -- Output rulings at their own, later checkpoint.** After the digest is approved and the regen script has run, a separate blocking `checkpoint:human-verify` shows every regenerated output's before/after diff, one ruling per file (mirrors Phase 64's WOUT checkpoint). [Selected: "Separate, after digest (Recommended)"]
- **D67-03 -- A rejection stops the phase.** If the digest is rejected, or an output file is ruled not accepted, that file stays unchanged, the phase pauses, and the developer is asked how to proceed; the answer routes to a gap plan. Nothing downstream of the rejected item lands. [Selected: "Stop and gap-plan (Recommended)"]
- All three checkpoints are orchestrator-run, blocking, never auto-approved; agent-prepared options only, agent text never rules (CLAUDE.md § Human checkpoints).
- **D67-04 -- One constant set plus a refused superseded set.** One 2.0.3 constant set in `src/hayes_verify/run_service_request.py` is used by both the request check and applicability (today: `CONFIRMED_*` :93-94 and `APPLICABILITY_*` :95-99, the WSPLIT-01 pair). The 62a8955 / 26197f68 values survive only as a named superseded set that the stop refuses. The byte-pinned DEMO-1A constants (`demo1a_applicability_resolution.CONFIRMED_EMS_PIN`, `fixture_package_launcher.BOUND_AUTHORITY_BLOB`) stay 62a8955 as DEMO-1A history, and `test_injected_constants_equal_their_sources` (tests/test_run_service_request.py:661-675) is restructured rather than having its values swapped. [Selected: "One set + refused old set (Recommended)"]
- **D67-05 -- A new named stop for the superseded pin.** `SVC_EMS_PIN_SUPERSEDED` refuses a request citing the known old commit or blob, checked before the generic comparison; any other wrong pin keeps `SVC_EMS_PIN_MISMATCH`. The committed negative control (DPIN-01 / SC1) asserts the new stop. The researcher finds every pinned stop / exit-code table and crash-matrix name list this moves (grep before planning) and the plan names each. [Selected: "New named stop (Recommended)"]
- **D67-06 -- The manifest re-pins too.** `schemas/run_service_manifest.schema.json` (consts :64 blob, :76 commit, :106 `profile_document_sha256`) and the checks in `src/hayes_verify/run_service_chain.py:356-372` move to the 2.0.3 triple and the new profile digest, so one pin holds everywhere. Both files join the Phase 67 seam by ruling. [Selected: "Yes, manifest too (Recommended)"]
- SC3: a committed record states that WSPLIT-01 is retired, and a named test with a load-bearing leg proves the one pin governs both control selection and applicability (today `test_each_pin_is_checked_in_its_own_place`, tests/test_run_service_entry_sources.py:428-554, asserts the opposite and must be replaced by ruling).

### Agent picks recorded in CONTEXT (not rulings; the planner may propose otherwise only by putting it to the developer)

- **D67-07 -- Extend the existing regen harness.** `tests/test_ems_v2_output_regen.py` stays the committed regeneration script (DOUT-01). Phase 67 adds its own edits file under the Phase 67 directory (`64-WOUT-EDITS.json` is never edited) and `ADMISSION_CHAIN` rows for each ruled commit (D65.1-01). A ruling is one per changed file: each whole golden (W01 `docs/ems_v2/ems_v2_run_service_package_golden.json`, W02 `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, any other changed golden) and each test module whose inline digest/length sites change. The planner may propose a different granularity only by putting it to the developer.
- **D67-08 -- Dated history stays as written.** Records that describe DEMO-1A or v6.5 as they were (the DEMO-1A certification and acceptance docs, the demo3 run-request and design docs, `docs/ems_v2/ems_v2_pin_split_record.md`) are not rewritten; the WSPLIT-01 retirement is a new record. Any file that a test reads as live state and that changes with the re-pin (for example the 3 `tests/fixtures/demo1a/golden/phase26-*/package.json` goldens, `scripts/preflight.ps1:39`, `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` feeding W01's `bindings.ems_pin`) is not "history": it is regenerated or edited only under a DOUT-01 per-file ruling, or left unchanged with the reason recorded.

### Claude's Discretion

- File names of the retirement record, the Phase 67 edits file and the new profile (if a new file is chosen).
- Wave split and plan count, within the D67-01..03 order: seam + pre-registration first; checkpoint 1; profile build; checkpoint 2; constants/schema/stop re-pin; regen; output checkpoint; phase-end targeted compare vs BASE65 (as D66-06).

### Deferred Ideas (OUT OF SCOPE)

- Phase 66 code-review debt WR66-01..11 and IN66-01..03 (R66-E8) and the full governed six-shard suite stay at Phase 69.
- The fetch command (Phase 68) and the run package / owner approval / go-no-go (Phase 69) are out of scope here.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| DPIN-01 | Request carries only the 2.0.3 authority in the schema and `run_service_request.py`; a request citing 62a8955 / blob 26197f68 is refused by a named stop with a committed negative control | § 3 (the stop), § 2 (seam), § 9 OQ4 (a full old triple is refused at stage 1 by `SVC_EMS_AUTHORITY_PATH_INVALID` before stage 2 can name it) |
| DPIN-02 | Approved profile pins 2.0.3, new digest approved at a blocking checkpoint; new-file-or-edit choice recorded verbatim; WSPLIT-01 retired by record; a named test proves one pin governs both | § 7 (digest mechanics), § 2.3 (what each checkpoint-1 option implies), § 9 OQ2, OQ3, OQ5 |
| DOUT-01 | Every changed expected/golden output regenerated by a committed script, before/after diff, one verbatim ruling per file | § 5 (regen surface and the harness conflict), § 6 (nodes), § 9 OQ6 |
</phase_requirements>

## Summary

Phase 67 is larger than CONTEXT's canonical refs suggest. Moving the 2.0.3 triple and a new profile digest into `run_service_request.py` changes the request identity, because `request_digest` hashes `ems_authority_pin` and `profile_digest` (run_service_request.py:287-317). That moves `run_id`, the manifest bytes and every terminal record. A real regeneration with placeholder constants moved **20 of the 49 harness sites (all `terminal_sha256`) and the W02 terminal golden, and left the other 29 sites and the W01 package golden byte-identical** [MEASURED, § 5.2]. The harness does not cover everything that moves: 8 hard-coded `SVC-fce1b7ea...` run-id lines in 6 test files, 4 `33d553fe...` manifest-sha lines, `tests/test_run_service_terminal.py:84`, and about 36 further blocked/failed terminal digests in `tests/test_run_service_crash_matrix.py` are derived literals no producer regenerates today (175 of its 696 nodes stayed red in a rehearsal, § 5.4).

The seam is therefore not the six files CONTEXT names. It also needs `schemas/run_service_journal_entry.schema.json` (the new stop is in two enums), the manifest schema's `authority_path` const (:72, omitted from D67-06), `tests/suite_shards.json` (R66-D13), eight byte-pinned candidate test modules, the harness file itself, and the new profile, test and record paths. Two structural conflicts need developer rulings before plan 01. First, the harness derives its expected bytes from a fresh regeneration, so once the constants move it cannot express "one ruling per file", and `--apply` refuses on drift (§ 5.3). Second, a request citing the whole old triple is refused at stage 1 by the path check, so a stage-2 `SVC_EMS_PIN_SUPERSEDED` is reachable only by a request citing the old commit or blob with the new path (§ 3.2).

For checkpoint 1: an in-place edit of the DEMO-1A profile cannot coexist with the seam rules. Its blob and canonical sha are pinned in the never-edited `docs/demo1a/DEMO_1A_CERTIFICATION.json:61-63` and cited by docs/demo1b and docs/demo3 records, while a new file under `docs/run_service/` touches none of them. `scripts/preflight.ps1` needs no edit under the new-file option, because it measures the DEMO-1A profile, which stays.

**Primary recommendation:** Put the seam to the developer as a maximal seam whose `new:` line carries the new-file branch of checkpoint 1 (§ 2.4). Keep the existing constant NAMES, deriving `CONFIRMED_*` and `APPLICABILITY_*` from one 2.0.3 source so `run_service_entry.py` and `run_service_chain.py` need no edit. Extend the regen harness so every changed literal comes from a producer and none is typed by hand.

## Architectural Responsibility Map

| Capability | Primary owner | Secondary | Rationale |
|------------|---------------|-----------|-----------|
| 2.0.3 triple, profile digest, superseded set, new stop | `src/hayes_verify/run_service_request.py` | request, manifest and journal schemas | The one injected-constants site; chain and entry read it by reference (run_service_chain.py:366-372, run_service_entry.py:589-591, :887-889) |
| Stage-1 shape agrees with the request schema | `check_request` and `schemas/run_service_request.schema.json` | `test_hand_checks_agree_with_the_request_schema` | Stage 1 and the schema must agree on every JSON-native value (tests/test_run_service_request.py:386-412) |
| Journaled stop vocabulary | `PROFILE_REFUSAL_CODES` feeding `run_service_chain.STAGE_OF_CODE` | `schemas/run_service_journal_entry.schema.json` enums | The enum is pinned equal to the tuple order (tests/test_run_service_store_journal.py:204) |
| Approved profile and its digest | the profile file plus the `APPROVED_PROFILE_DIGEST` constant | two tying tests | The run service never reads the profile file; it compares the constant |
| Output regeneration and per-file rulings | `tests/test_ems_v2_output_regen.py` plus Phase 67 edits and rulings records | `ADMISSION_CHAIN` byte pins | Candidate files are byte-pinned to E63 bytes plus admitted edits |

## Standard Stack

No external package is installed or recommended; the phase edits repository files with the project's own tooling. *Package Legitimacy Audit: not applicable (no package recommended, so no slopcheck run). Packages removed: none. Flagged: none.*

| Tool | Version | Purpose | Source |
|------|---------|---------|--------|
| `./.venv/Scripts/python.exe` | Python 3.12 (pyc tags `cpython-312`) | every command; never bare `python` | [CITED: CLAUDE.md § Environment invariants, T-1-28] |
| pytest with `-p tests.aa4_suite_netblock` | 8.4.2 (pyc tags `pytest-8.4.2`) | tests; `addopts = "--basetemp=.pytest-temp"` is already in pyproject.toml:28 | [MEASURED] |
| jsonschema `Draft202012Validator` | already imported by the tests | schema checks | [MEASURED: tests/test_run_service_request.py:37] |
| `.planning/v6.6-DISPATCH-CHECK.py.txt` (CHECK66) | repo file | permitted-paths gate, run as `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` | [MEASURED: `PLANS 22`, `PROBLEMS 0`] |

## 1. Measured baseline facts

| Fact | Value | Source |
|------|-------|--------|
| V66BASE is an ancestor of HEAD | `git rev-list HEAD` piped to `grep -cx fdd84a4be90902d9365e6bfad4857f6ca974ddb8` printed `1` | [MEASURED] |
| CHECK66 over the 22 existing plans | `PLANS 22`, `PROBLEMS 0` | [MEASURED] |
| `git diff --name-only fdd84a4be9 HEAD -- . ':!.planning'` | 12 paths (the Phase 65-66 edits). The rule's "prints nothing" was true at 65-01 time; the check judges existence at the base, never HEAD, so this does not matter now | [MEASURED] [CITED: v6.6-DISPATCH-RULE.md:76-82] |
| Working tree | 268 porcelain lines before; 269 after (the only new path is this RESEARCH.md). Rehearsal scripts live in the scratchpad | [MEASURED] |
| DEMO-1A profile | raw sha256 equals canonical `document_sha256`, `347364b827a0f602...`, 8107 bytes, no CR | [MEASURED] |
| `23-CHECKPOINT-PROFILE-REVIEW.md` sha256 | `b8aeaaa9974bd674...` (matches tests/test_run_service_request.py:898-900) | [MEASURED] |
| BASE65 | `.planning/phases/65-*/65-WREG-BASELINE.txt`, 9409 lines, node lines `PASSED path::node` | [MEASURED] |

How the rehearsals were made (so the planner can repeat them with the real tooling): a scratch pytest plugin (`-p repin_plugin`, in the scratchpad, not in the repo) rebinds `AUTHORITY_PATH`, `CONFIRMED_EMS_COMMIT`, `CONFIRMED_AUTHORITY_BLOB` and `APPROVED_PROFILE_DIGEST` on `hayes_verify.run_service_request` to the 2.0.3 values and a placeholder digest (sha256 of a fixed string). A second plugin also re-points module-level `RUN_ID`/`BASELINE_RUN_ID` attributes to the new request digest. The regen harness was also run as a script (`tests/test_ems_v2_output_regen.py --work <dir> --out <dir>`, directories outside the repo) with and without the plugin and the two `regen.json` reports compared. Schemas on disk were NOT moved in any rehearsal, so schema-driven reds are labelled as such. No repository file was edited.

## 2. Seam inventory (D65-07: the developer rules this verbatim before plan 01)

"Existing" is judged against V66BASE `fdd84a4be9`, never HEAD [CITED: v6.6-DISPATCH-RULE.md:81-82]. A seam path is a ceiling, not an instruction: each plan lists only the files its ruled work edits [CITED: v6.6-DISPATCH-RULE.md:230-234, R66-01].

### 2.1 Existing files outside `.planning/` that Phase 67 edits

| # | Path | What changes (file:line) | Serves | Never-edited? |
|---|------|--------------------------|--------|---------------|
| E1 | `src/hayes_verify/run_service_request.py` | `AUTHORITY_PATH` :64 to the v2 path; `APPROVED_PROFILE_DIGEST` :67-69 to the new digest; `CONFIRMED_EMS_COMMIT` and `CONFIRMED_AUTHORITY_BLOB` :93-94 to 2.0.3; add the named superseded set, `SVC_EMS_PIN_SUPERSEDED` (beside :115-117), its predicate, and its row in `_PROFILE_CHECKS` :243-247 | D67-04, D67-05, SC1 | No (`run_service_*`, not one of the 45; not a new module) |
| E2 | `schemas/run_service_request.schema.json` | `authority_path` const :36-39 to the v2 path | SC1 | No |
| E3 | `schemas/run_service_manifest.schema.json` | `authority_blob` const :64, **`authority_path` const :72 (omitted from CONTEXT and D67-06)**, `ems_commit` const :76, `profile_document_sha256` const :106 | D67-06 | No |
| E4 | `schemas/run_service_journal_entry.schema.json` | add `SVC_EMS_PIN_SUPERSEDED` to the stage-2 `if` enum (the list holding `SVC_EMS_PIN_MISMATCH`, :43) and to the `reason_code` enum (:121), in tuple order, between `SVC_CONTROL_SET_MISMATCH` and `SVC_EMS_PIN_MISMATCH`. **Not in CONTEXT.** | D67-05 | No |
| E5 | `docs/run_service/TERMINAL_RECORD_GOLDEN.json` (W02) | `manifest_sha256` :200, `request_digest` :204, `run_id` :205 change; `package_sha256` :201 and the 7374-byte length do not | DOUT-01, D67-07 | No |
| E6 | 8 candidate test modules (byte-pinned by the harness) | the 20 `terminal_sha256` sites (§ 5.2) plus the § 5.4 literals: `test_run_service_entry.py`, `_replay.py`, `_resume.py`, `_crash_matrix.py`, `_retained_seal.py`, `_command.py`, `_duplicate.py`, `_ledger.py` | DOUT-01 | No |
| E7 | non-candidate test modules with derived literals or old-pin assertions | `test_run_service_request.py` (:661-675, :889-909), `_authorization.py` (:459-466, :708-715), `_entry_sources.py` (:373-407, :428-617; also a candidate through N02-N05), `_applicability_pin.py` (:158-178, :226-233), `_store_journal.py` (:194-205), `_identity.py` (:44-45, :91, :214-217), `_single_use.py` (:53), `_store_sealed.py` (:65), `_terminal.py` (:84); `_chain.py` only if its schema-pin tests need more than the schema edit | D67-04..06, SC1, SC3 | No |
| E8 | `tests/test_ems_v2_output_regen.py` | `ADMISSION_CHAIN` rows (:97-101), the hard-coded chain expectations (:1506, :1509-1519), and the extension of § 5.3 | D67-07 | No (Phase 65.1 seam only; needs a Phase 67 entry) |
| E9 | `tests/suite_shards.json` | re-record the six shard counts and add the new test file's row in the same commit (R66-D13 standing rule; enforced by `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`, the ruled red #13) | R66-D13 | No |
| E10 | `src/hayes_verify/run_service_chain.py` | **no edit needed** if the constant names survive: :366 and :370-372 read `request_contract.*` by reference, :93-100 derive from the tuples. D67-06 lists it; keep it in the seam only as a ceiling | D67-06 | No |
| E11 | `src/hayes_verify/run_service_entry.py` | **no edit needed** if the names survive (:589-591, :887-889 cite `APPLICABILITY_*`; `tests/test_run_service_applicability_pin.py:217-223` pins exactly two cites of each and zero of `CONFIRMED_*` or `AUTHORITY_PATH`). Edit only if D67-04 is done by renaming | D67-04 | No |

Not in the seam, with the reason: `docs/ems_v2/ems_v2_run_service_package_golden.json` (W01 is byte-identical after the re-pin [MEASURED]); `tests/test_run_service_retained_gaps.py`, `_gaps_two.py`, `_recovery.py`, `_retained_entry.py` (their 5 sites are unchanged [MEASURED]); `tests/test_run_service_consumption.py` (its `RUN_ID` and `MANIFEST_SHA256` are synthetic: the file stayed green in two rehearsals [MEASURED]); `scripts/preflight.ps1`; the three phase26 goldens; every `docs/demo*/**` file.

### 2.2 New paths

| # | Path (the name is Claude's discretion) | Why | Seam line |
|---|----------------------------------------|-----|-----------|
| N1 | the 2.0.3 profile, e.g. `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json`, only under the new-file option; must sit outside `docs/demo1a/**` | DPIN-02 | `new:` |
| N2 | a new test file, e.g. `tests/test_v67_repin.py` (SC1 control, SC3 one-pin test with its load-bearing leg, profile-digest ties, rulings-record test) plus its `suite_shards.json` row | SC1, SC3, DPIN-02, DOUT-01 | `new:` |
| N3 | the WSPLIT-01 retirement record: a new `docs/ems_v2/...md` (needs `new:`) or a `.planning/` path (no seam cost; tests already read `.planning` records, e.g. tests/test_run_service_request.py:891-896) | SC3 | `new:` or none |
| N4 | `.planning/phases/67-*/` plans, rulings records, the Phase 67 edits file, pre-registration record | D67-02, D67-07 | none (a new `.planning` path is allowed [CITED: v6.6-DISPATCH-RULE.md:91]) |
| N5 | no new `src/hayes_verify/run_service_*.py` (R45-04); `scripts/` is never written | rule | none |

### 2.3 Conflicts with the never-edited set and the rules

| # | Conflict | Evidence | What each checkpoint-1 option implies |
|---|----------|----------|----------------------------------------|
| C1 | **Editing the DEMO-1A profile in place** edits `docs/demo1a/**` (never-edited). It also breaks pins the rule does not list: `docs/demo1a/DEMO_1A_CERTIFICATION.json:61-63` pins that profile's `git_blob` `8c0d2f42...` and canonical sha `347364b8...`; the same digest is cited by `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.*`, `DEMO_1B_W1_PREDICTION.json`, and `docs/demo3/PER_CONTROL_DESIGN_RECORD.*`, `RUN_AUTHORIZATION_REQUEST.*`, `FIELD_LENGTH_MEASUREMENT.*` [MEASURED: grep of docs/]. The approval gate (byte-pinned) refuses a profile whose `ems_pin.ems_commit` is not 62a8955 (`demo1a_profile_approval_gate.py:518`) | **Edit option:** needs a developer ruling lifting R65-02 for one file, a seam entry for it, edits to every pin above, and an edit to `scripts/preflight.ps1:36, :40` (scripts/ is never written, so a second lift). It cannot be done inside the current rules. **New-file option:** none of these are touched. |
| C2 | `scripts/preflight.ps1:36` (`EmsPin`), `:39` (`ProfilePath`), `:40` (`ProfileSha256`), `:41` (`ProfileBytes 8107`) | scripts/ is never written [CITED: v6.6-DISPATCH-RULE.md:93]. No test reads the script (grep of tests/ found only unrelated "preflight" prose) [MEASURED] | **New-file option:** it measures the DEMO-1A profile, which stays 8107 bytes and 347364b8, so it stays true; record "left unchanged, reason" under D67-08. **Edit option:** it goes stale and cannot be edited (see C1). |
| C3 | the 3 `tests/fixtures/demo1a/golden/phase26-*/package.json` carry 62a8955 and `347364b8` (45, 45, 3 hits) | `docs/demo1a/DEMO_1A_CERTIFICATION.json:105-117` pins their `git_blob` and canonical sha; byte-pinned `demo1a_*` code at 62a8955 produces them | Under either option they must not change. Suggested D67-08 disposition: "left unchanged, reason recorded". |
| C4 | `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` feeds W01 `bindings.ems_pin` (golden :17, via byte-pinned `demo3_fixture_run.py:491`); the record is sha-pinned in the golden's own bindings (:10) and the demo3 gates | [MEASURED] a regeneration with the new pin leaves W01 byte-identical (`500a8e73d6b0`, 28818 bytes) | The re-pin does not touch W01 or the design record. Moving `bindings.ems_pin` to 2.0.3 is a separate, larger change. Suggested: out of scope, "left unchanged, reason recorded". |
| C5 | the harness derives expected bytes from a fresh regeneration | § 5.3 | independent of checkpoint 1 |
| C6 | CLAUDE.md is refused in any plan | R65-03 | none |

### 2.4 Proposed seam text (agent-prepared; the developer rules it verbatim, plan 01 appends it)

Machine form [CITED: v6.6-DISPATCH-RULE.md:129-136]:

```
## Seam -- Phase 67
- existing: `src/hayes_verify/run_service_request.py`, `schemas/run_service_request.schema.json`, `schemas/run_service_manifest.schema.json`, `schemas/run_service_journal_entry.schema.json`, `src/hayes_verify/run_service_chain.py`, `src/hayes_verify/run_service_entry.py`, `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `tests/suite_shards.json`, `tests/test_ems_v2_output_regen.py`, `tests/test_run_service_request.py`, `tests/test_run_service_authorization.py`, `tests/test_run_service_chain.py`, `tests/test_run_service_entry_sources.py`, `tests/test_run_service_applicability_pin.py`, `tests/test_run_service_store_journal.py`, `tests/test_run_service_identity.py`, `tests/test_run_service_single_use.py`, `tests/test_run_service_store_sealed.py`, `tests/test_run_service_terminal.py`, `tests/test_run_service_entry.py`, `tests/test_run_service_replay.py`, `tests/test_run_service_resume.py`, `tests/test_run_service_crash_matrix.py`, `tests/test_run_service_retained_seal.py`, `tests/test_run_service_command.py`, `tests/test_run_service_duplicate.py`, `tests/test_run_service_ledger.py`
- new: `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json`, `tests/test_v67_repin.py`, `docs/ems_v2/ems_v2_pin_split_retired_record.md`
```

Option A (maximal now, recommended; the Phase 66 precedent R66-01) is the text above. Option B (minimal now) lists only E1-E5, E8, E9 and N1-N3 and amends the existing line by an in-place append once the regen set is ruled (the R65.1-02 / R66-10 pattern). Option C is a seam after checkpoint 1, which delays plan 01's plans. If the developer picks "edit existing" at checkpoint 1, the seam is amended first and the C1 lift is a separate ruling.

CHECK66 handles Phase 67 unchanged: `PLAN_RE` accepts phases `6[5-9]` [MEASURED: .planning/v6.6-DISPATCH-CHECK.py.txt:33-35], and R66-02 made its self-test choose a free phase id. The planner should still rehearse `--self-test` in memory with a stand-in Phase 67 seam appended before plan 01 commits it (the 66-research seam-probe pattern) [CITED: 66-PLAN-RULINGS.md R66-02].

## 3. The new stop `SVC_EMS_PIN_SUPERSEDED` (D67-05)

### 3.1 Shape

Stage 2 is a first-match chain `_PROFILE_CHECKS` of `(CODE, predicate_name)` pairs looked up by name in `globals()` at call time (run_service_request.py:243-257). The new row goes before `SVC_EMS_PIN_MISMATCH`, after the digest and control-set rows (which stay first). The predicate is total: a non-`str` commit or blob is not "superseded" and falls through to `_ems_pin_matches` (:211-224). Tuple order is load-bearing, because the journal schema enum must equal `list(codes)` in order (tests/test_run_service_store_journal.py:204).

### 3.2 Reachability (needs a ruling, OQ4)

A request citing the whole old triple carries the old `authority_path`. Stage 1 checks the path first (`_ems_authority_path_ok`, :184-186, row :237), and after E1 `AUTHORITY_PATH` is the v2 path, so such a request is refused at stage 1 by `SVC_EMS_AUTHORITY_PATH_INVALID` and never reaches stage 2 [INFERRED from :227-248; today's `test_each_pin_is_checked_in_its_own_place` shows the same logic in reverse at tests/test_run_service_entry_sources.py:579-582]. `SVC_EMS_PIN_SUPERSEDED` fires only for a request citing the old commit and/or old blob together with the new path. SC1 still holds ("refused with a named stop"), but the committed negative control must say which request shapes it drives.

### 3.3 Everything the new stop moves

| Where | Today | After | Evidence |
|-------|-------|-------|----------|
| `PROFILE_REFUSAL_CODES` | 3 | 4 | run_service_request.py:248 |
| `REFUSAL_CODES` | 21 | 22 | run_service_request.py:449-451; tests/test_run_service_authorization.py:708-715 (`== 21`, `len(set) == 21`) |
| `JOURNAL_REASON_CODES`, `STAGE_OF_CODE` | 20 codes, stage counts 12/3/5 | 21 codes, 12/4/5 | run_service_chain.py:93-101 derive from the tuples; pinned by tests/test_run_service_store_journal.py:194-205 (`20`, `(12, 3)`, `Counter {1:12, 2:3, 3:5}`; the test name says "twenty") |
| `schemas/run_service_journal_entry.schema.json` | the enums list 3 stage-2 codes | add one, in tuple order | :43 (stage-2 `if` enum), :121 (`reason_code` enum) |
| `tests/test_run_service_request.py` | 15-code and 3-code asserts | 16 and 4 | :649-651 (`len(codes) == 15`), :686-688 (set of 3, `len == 3`), :288-306 (`_stage_two_cases`), :540 (driver-table row per code), :611 (`reached == REQUEST + PROFILE`); BASE65 shows one parametrised node per code for `test_each_request_check_is_load_bearing[<CODE>]`, so a new code adds a node |
| `tests/test_v6_closing_packet.py:1658-1660` `SERVICE_FIGURES` (`refusal_codes` 21, `profile_refusal_codes` 3) | pinned | expected unchanged: `_code_value` reads K's own tree once the ledger records a freeze (`_freeze()` :2477-2479, `_code_value` :538-548) [INFERRED, not rehearsed; the planner must run the file after the stop lands] | |
| Exit code | n/a | no new exit: a journaled request refusal returns `EXIT_REQUEST_JOURNALED` = **32** (run_service_entry.py:1876-1877; any `evaluate_request` code is journaled: :1148, :1849-1853) [INFERRED from reading] | |
| `tests/test_run_service_terminal.py:468`, `tests/test_run_service_entry.py:1479` (disjointness of other code families from the refusal codes) | pass | pass, a new `SVC_` name is disjoint [INFERRED] | |

### 3.4 Crash-matrix and module-name lists

No new `run_service_*.py` module is created, so the module-name lists do not move: `TRACKED_RUN_SERVICE_FILES` is the eight existing files (tests/test_run_service_crash_matrix.py:8059-8068) and `FIRST_REFUSAL_OWN_DEFINITIONS` already names `run_service_request.py` (:6753-6756). The crash matrix has no stop-code list containing `SVC_EMS_PIN_MISMATCH`, `SVC_PROFILE_DIGEST_MISMATCH` or `SVC_CONTROL_SET_MISMATCH` [MEASURED: grep]. The new predicate must keep the `globals()`-by-name lookup, because the gates at :5961 and :6447 pin the `_first_refusal` AST.

## 4. Old-pin assertions across the tree

Searched `62a8955`, `26197f68`, `347364b8` over src, schemas, scripts, tests (python and fixtures) and docs (367 hits in 58 files, `.planning/` excluded); `SVC_EMS_PIN_MISMATCH`, `CONFIRMED_*`, `APPLICABILITY_*` and `WSPLIT` were searched separately. Classes: **CHANGE** (Phase 67 edits it), **KEEP-code** (byte-pinned or v1-chain code that stays 62a8955), **KEEP-history** (D67-08), **KEEP-pinned** (a test or certification pins its bytes).

### 4.1 src, schemas, scripts

| Path:line | Value | Class | Reason |
|-----------|-------|-------|--------|
| `src/hayes_verify/run_service_request.py:64` | old authority path | CHANGE | E1 |
| `run_service_request.py:67-69` | `347364b8...` | CHANGE | E1; new digest after checkpoint 2 |
| `run_service_request.py:93-94` | 62a8955, 26197f68 | CHANGE | E1: they become the superseded set; the live names take 2.0.3 |
| `src/hayes_verify/demo1a_applicability_resolution.py:97` | 62a8955 | KEEP-code | byte-pinned (one of the 45); D67-04 |
| `src/hayes_verify/fixture_package_launcher.py:45` | 26197f68 | KEEP-code | byte-pinned; D67-04 |
| `src/hayes_verify/demo0_git_reader.py:197` `RECORDED_EMS_PIN` | 62a8955 | KEEP-code | not in the 45 (`demo0_`), but `tests/test_ems_v2_pin_copy.py:543-545` asserts it equals 62a8955 and `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` says it stays |
| `schemas/run_service_manifest.schema.json:64, :76, :106` (path :72) | 26197f68, 62a8955, 347364b8, old path | CHANGE | E3 |
| `schemas/run_service_request.schema.json:37` | old path | CHANGE | E2 |
| `schemas/demo0_authority_record.schema.json:52` | 62a8955 const | KEEP-history | DEMO-0 record schema, not run-service |
| `scripts/preflight.ps1:36, :40` | 62a8955, 347364b8 | KEEP | scripts/ never written; it measures the DEMO-1A profile (C2) |

### 4.2 tests (python)

| Path:line | Class | What the plan must do |
|-----------|-------|----------------------|
| `tests/test_run_service_request.py:661-675` (`test_injected_constants_equal_their_sources`) | CHANGE | restructure per D67-04: the profile digest against the new profile file; the 2.0.3 constants against the vendored 2.0.3 pin record; the superseded set against `CONFIRMED_EMS_PIN`, `BOUND_AUTHORITY_BLOB` and the `COUNTS_PATH` basis (which stays 62a8955); the schema const check at :675 stays |
| `tests/test_run_service_request.py:889-909` (`RULING_RECORD_*`, `test_the_approved_profile_is_byte_unchanged`) | CHANGE | the DEMO-1A assertions stay true as literals (raw sha 347364b8, record sha b8aeaaa9) but must stop equating them to `APPROVED_PROFILE_DIGEST`; the comment at :889 names WSPLIT-01 |
| `tests/test_run_service_authorization.py:459-466` | CHANGE | `basis["ems_pin"] == CONFIRMED_EMS_COMMIT` reads `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` (62a8955); compare to the superseded commit |
| `tests/test_run_service_entry_sources.py:373-407` | CHANGE | the launcher agreement compares `launcher.resolution.CONFIRMED_EMS_PIN` to `CONFIRMED_EMS_COMMIT`; use the superseded set |
| `tests/test_run_service_entry_sources.py:428-617` (split-record tests and `test_each_pin_is_checked_in_its_own_place`; "WSPLIT-01" at :428 and :555) | CHANGE | the three `test_the_pin_split_record_*` tests build the record's required lines from live constants (:459-477) and would go red against the unedited history record; rebuild them from literals. `test_each_pin_is_checked_in_its_own_place` asserts the opposite of SC3; replace it by ruling |
| `tests/test_run_service_applicability_pin.py:158-178, :226-233` | CHANGE | `_v1_citation()` is built from `CONFIRMED_*` and `AUTHORITY_PATH`; the three `!=` asserts at :231-233 become false; point both at the superseded set |
| `tests/test_demo1a_applicability_resolution.py:65`, `tests/test_demo1a_profile_conditions.py:672, 736-738, 908, 1077`, `tests/test_demo1a_profile_consumption_gate.py:300, 655`, `tests/test_demo1a_supported_control_profile_schema.py:139, 281`, `tests/test_demo1a_target_contract_schema.py:146`, `tests/test_demo1a_w1_gate_record.py:116` | KEEP-code | they test byte-pinned DEMO-1A code at 62a8955 |
| `tests/test_demo0_authority_record_schema.py:49-50`, `tests/demo3_design_gate.py:94, 101`, `tests/test_demo3_design_gate.py:38, 44` | KEEP-history | DEMO-0 schema fixture and demo3 design-gate question text |
| `tests/test_ems_v2_pin_copy.py:35, 543` | KEEP-code | asserts the v1 chain keeps 62a8955 |
| `tests/fixtures/demo1a/golden/phase26-*/package.json` (45, 45, 3 hits) | KEEP-pinned | C3 |

### 4.3 docs

| Files (hits) | Class |
|--------------|-------|
| `docs/demo1a/**` (profile 1; certification json 1 and md 1; requests md 9; candidate 2; condition map 82; crosscheck 2) and `docs/demo1b/**` (diagnosis 2; prediction json 2 and md 1; acceptance packet json 6 and md 4) | never-edited |
| `docs/demo3/*` (design ruling record 2 and schema 2; expected counts and post-criteria 2+2+2+2; field length 2+1; fixture run package 43; test-only artifact 1; per-control design record 4+4; run authorization request 1+1; w1 not-applicable request 1+1+1) | KEEP-pinned (sha-pinned by the demo3 gates; D67-08 history) |
| `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` (2) | KEEP-history |
| `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` (2), `ems_v2_applicability_authority_2_0_3.json` (2), `ems_v2_pin_split_record.md` (4), `ems_v2_run_records_v1_negative_control.json` (42; sha-pinned `149c4187...` at tests/test_run_service_applicability_pin.py:152), `ems_v2_run_service_package_golden.json:17` | KEEP-history; the split record is read by three tests that must keep passing (E7) |

`WSPLIT` occurs outside `.planning/` only in three comments/docstrings: tests/test_run_service_entry_sources.py:428 and :555, tests/test_run_service_request.py:889 [MEASURED]. `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md:16` still says the v1 chain includes "the approved profile, the goldens and `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`" resolve at 62a8955; that prose becomes stale for the run service after Phase 67, but `tests/test_ems_v2_pin_copy.py` checks only the demo1a/demo0 constants against it (:530-545), so it stays unedited as history and the retirement record supersedes it.

## 5. Regen surface (DOUT-01, D67-07)

### 5.1 How `tests/test_ems_v2_output_regen.py` works [MEASURED, file read]

- **Baseline.** `START_COMMIT` = `11d7e413cd` (E63; :71). All site line numbers are E63 line numbers; the working tree has shifted since (the ruled N and R65 edits), so a site must be compared by value, not by line (without the plugin, 15 of 49 sites already differ by line number at HEAD [MEASURED]).
- **Producers.** 28 producers (`PRODUCERS`, :800-835) drive `run_service_entry.run` or `main` offline through the test-side builders of the module that asserts the value (D64-02); `regenerate` (:854-899) runs each in its own directory and returns the candidate bytes of every output, the per-site list and the whole-file facts. An AST test forbids reading a site constant or a failing assertion (`test_the_generator_reads_no_site_constant`, :1756).
- **Outputs.** `OUTPUTS` is 49 sites in 12 modules (:170-277), `WHOLE_OUTPUTS` is W01 and W02 (:279-282); `SAME_LITERAL_EXCLUDED` (:285-289) names `test_run_service_retained.py`, `_terminal.py` and `test_demo3_run_request.py` (same hex, different meaning).
- **Expected tree.** `expected_tree` (:957-960) = E63 bytes + the admitted ids' edits, where W edits come from the fresh regeneration and N (logic) edits from `64-WOUT-EDITS.json` (:931-939); `committed_admission` reads the Phase 64 rulings record and edits table at HEAD (:1096-1103; 21 ids admitted: W01-W14, N01-N07; P01 "Keep old").
- **Byte pins on candidate files.** `candidate_paths` (:950-954) = the two golden paths, the 12 site modules, `tests/test_run_service_entry_sources.py`, and every path in the edits table. `test_every_admitted_output_equals_a_fresh_regeneration` (:1474-1480) compares the working tree to `expected_tree` carried through `ADMISSION_CHAIN` (:963-995).
- **`ADMISSION_CHAIN`** (:97-101) has two rows: crash matrix `edc3132a4c` (R65-01) and ledger `7b4c3b05ab` (R65.1-E4). A row is `(path, 40-hex commit, ruling id)`; the ruling id must match `R[0-9]+(?:\.[0-9]+)?-E?[0-9]+` (:973); the commit's parent bytes must equal the previous row's bytes for that path, else the path's expected bytes (:979-985). Rows are added after the ruled commit exists. Several rows per path across commits are supported (`previous`).
- **`--apply`** (D64-07) writes only ids admitted by the committed record and refuses on drift (`table_drift`, :1124-1143; `apply_plan`, :1160-1184).
- **`64-WOUT-EDITS.json`**: version 1, `start_commit` `11d7e413cd`, 22 questions. Edit paths: W03 entry (5 edits), W04 replay (4), W05 resume (2), W06 gaps (1), W07 crash matrix (22), W08 seal (3), W09 command (5), W10 recovery (1), W11 retained_entry (2), W12 duplicate (2), W13 ledger (1), W14 gaps_two (1), N01 entry (1), N02-N05 entry_sources (2 each), N06 replay (1), N07 resume (1); W01 and W02 carry a `whole` entry and no edits; P01 none [MEASURED]. It is never edited (D67-07).

### 5.2 What changes under the re-pin [MEASURED by running the harness as a script with and without the plugin and comparing the two reports]

(a), (b) and (c) are not independent causes in the code: the identity text hashes the pin and the profile digest (run_service_request.py:296-308) and the manifest embeds both (run_service_chain.py:366, :369-373), so changing the request pin alone, or the profile digest alone, already moves `request_digest`, `run_id` and `manifest_sha256`, and so every terminal record [INFERRED from the code, consistent with the measured combined run; the two single-constant runs were not executed]. The manifest schema constants (c) enter no digest; they only change which schema tests pass. `terminal_length` (9862) is unchanged, as the sites at W03 :67 and W04 :61 show.

| Id | Path | Sites that change (E63 lines) | Sites unchanged |
|----|------|------------------------------|-----------------|
| W03 | `tests/test_run_service_entry.py` | 66 (`TERMINAL_SHA256`) | 56 (re-point), 67 (length), 912 (`A2_PACKAGE_SHA256`), 917 (`DISARMED_PACKAGE_SHA256`) |
| W04 | `tests/test_run_service_replay.py` | 62 | 61 (length), 64, 523 |
| W05 | `tests/test_run_service_resume.py` | 82 | 83 |
| W06 | `tests/test_run_service_retained_gaps.py` | none | 80 |
| W07 | `tests/test_run_service_crash_matrix.py` | 456, 1567, 1571, 1967, 3891, 3959, 3986, 4040, 4046, 4052, 4058, 4064 (12) | 1574, 1968, 3892, 3960, 3987, 4041, 4047, 4053, 4059, 4065 (10 package digests) |
| W08 | `tests/test_run_service_retained_seal.py` | 58 | 54, 56 |
| W09 | `tests/test_run_service_command.py` | 527, 1226 | 530, 761, 1229 |
| W10, W11, W14 | `_retained_recovery.py`, `_retained_entry.py`, `_retained_gaps_two.py` | none | all |
| W12 | `tests/test_run_service_duplicate.py` | 179 | 184 |
| W13 | `tests/test_run_service_ledger.py` | 496 | none |
| W01 | `docs/ems_v2/ems_v2_run_service_package_golden.json` | **unchanged** (`500a8e73d6b0`, 28818 bytes) | the package carries no request, manifest or profile field (top-level keys are `bindings`, `controls`, `fixture_statement`, `record_kind`, `schema_version`; golden :2-839) |
| W02 | `docs/run_service/TERMINAL_RECORD_GOLDEN.json` | changes (fresh `30182812f35b`, same 7374 bytes; the lines are :200, :204, :205) | |

Total: **20 changed sites in 8 modules, 29 unchanged sites, 1 changed golden (W02), 1 unchanged golden (W01)**. The new digests are not pre-registerable until checkpoint 2 fixes the profile digest; the placeholder run only fixes which sites move. After checkpoint 2 the planner must re-run this comparison with the real digest and commit the result as the pre-registration before any regeneration is applied ("a figure you measured first is evidence").

### 5.3 The harness conflict (needs a ruling, OQ6)

After E1 the fresh regeneration yields new terminal digests while the tree still holds the Phase 64 values. Measured with the plugin: `test_every_admitted_output_equals_a_fresh_regeneration`, `test_the_admission_chain_is_load_bearing` and `test_the_regeneration_does_not_depend_on_the_helper_modules_edits` go red (3 of 18 nodes; the first reports `tests/test_run_service_crash_matrix.py: row R65-01 parent 419580 B sha256 78cc8cd01e1a7c9b is not 419580 B sha256 550d75ada06794e9`).

- Because W edits are taken from the fresh regeneration for every id admitted in Phase 64, the harness now expects every admitted file to hold the new digests. It has no way to express a Phase 67 "Keep old" for any of them, so such a ruling would leave `test_every_admitted_output_equals_a_fresh_regeneration` red.
- `--apply` cannot be used with the Phase 64 table: `table_drift` compares the table's recorded `new` values to the fresh ones and stops (`ApplyRefused`, :1173-1175).
- The first ADMISSION_CHAIN row Phase 67 adds for a candidate path must have, as parent bytes, the bytes `expected_tree` computes for that path. If a Phase 67 commit changes both a digest site and a hand-edited literal in one candidate file, its parent (old digests) differs from `expected` (new digests) and the chain reports a problem. The sequence has to be: apply the digest-site edits alone so the tree equals `expected_tree`, then commit each hand edit with its own row.
- `test_the_admission_chain_is_load_bearing` hard-codes the current two-row chain (:1506 `{CRASH, LEDGER}`, :1509-1519 the duplicate-row problem strings with byte sizes), so every row added needs that test edited.

So "extend the harness" (D67-07) is not just "add rows". Options for the developer are in OQ6.

### 5.4 Derived literals no producer regenerates today (sizing finding)

These move under the re-pin and are not among the 49 sites. Counts are lines [MEASURED by grep and rehearsal unless marked].

| Family | Where | Evidence |
|--------|-------|----------|
| Baseline run id `SVC-fce1b7ea877b...` | `test_run_service_crash_matrix.py:52`, `_identity.py:44, :91, :214` (and :217 `SVC-c4605e79ae3e...`, the second fixture run id), `_ledger.py:63`, `_replay.py:65`, `_resume.py:79`, `_single_use.py:53` (and the W02 golden :205). `_consumption.py:55` is a synthetic id: green in both rehearsals, no edit | with the id patched in memory, most of the 696 crash-matrix nodes and the resume nodes go green; without it, 44 of 104 nodes in resume/command/retained_seal/retained_entry/store_sealed and all of identity's end-to-end nodes were red |
| Baseline manifest sha `33d553febbae...` | `_identity.py:45`, `_ledger.py:65`, `_replay.py:63`, `_store_sealed.py:65` (`CLEAN_MANIFEST_LENGTH` 1513 stays) | `test_the_production_identity_is_load_bearing_end_to_end` asserted `8d4f11bb...` against `33d553fe...` |
| Unit-test sealed record | `tests/test_run_service_terminal.py:84` `SEALED_RECORD_SHA256` (`991ca255...`, the same hex as W03 `TERMINAL_SHA256`, but built from the test's own manifest; `SEALED_RECORD_LENGTH` 9862 :85) | `test_the_rows_follow_the_profile_and_number_exactly_21` red |
| Crash-matrix terminal tables | the matrix holds 62 hex lines in 22 distinct values; 10 are the unchanged package sha, 4 are non-digest ids, 12 are harness `terminal_sha256` sites, leaving about **36 more terminal-record digests** in `FRESH_FAILED_RESEALED_SHA256` (:2796-2802), `SEAL_ENVELOPES`/`SEAL_RESEALED_SHA256` (:1935-1980), `EXTRA_SEAL_ENVELOPES` (:3895-3990), the verify rows (:3436, :2758-2790) and the blocks at :4004-4100 [count INFERRED: 62 - 10 - 4 - 12] | with the run id re-pointed, **175 of 696 nodes** still red, in 24 test functions: `test_extra_seal_matrix_rows` (21), `..._with_the_tree_checked` (21), `test_fresh_failed_matrix_rows` (20), `test_fresh_failed_rows_hold_with_the_tree_checked` (20), `test_fresh_failed_rows_hold_over_a_restored_case_tree` (20), `test_seal_matrix_rows` (18), `test_each_sited_seal_plant_fires_at_its_own_call_site_only` (10), `test_each_earlier_sited_plant_leaves_the_clean_recovery_and_verify_sources_unchanged` (10), the four `..._completeness_check_fires_when_the_seal_gains_a_publish` families (5+5+4+1), `test_verify_matrix_rows` (4), `test_each_moved_run_opened_seal_site_is_load_bearing` (4), `test_crash_matrix_rows` (3), and eight single-node boundary and plant tests |
| Terminal golden | W02 | covered by the harness already |

Each family needs a producer (D64-02: the value comes from driving `run`, never from an assertion or by hand) or a ruling that a hand derivation is acceptable. The residual red set after these literals are corrected is not known; it has to be measured in plan 01 or 02 by repeating the rehearsal with the real tooling.

### 5.5 Which files need an ADMISSION_CHAIN row

A hand edit of a candidate path (the 12 site modules, `test_run_service_entry_sources.py`, the paths in the edits table) needs a row; the Phase 67 candidates are `entry`, `replay`, `resume`, `crash_matrix`, `retained_seal`, `command`, `duplicate`, `ledger` and `entry_sources`. Non-candidate edits (request, authorization, identity, single_use, store_sealed, terminal, store_journal, applicability_pin, journal and request schemas) need no row but are still per-file rulings under D67-07. Rows carry ruling ids of the form `R67-E<n>` or `R67-<n>` (the regex at :973 allows both).

## 6. Tests whose outcome changes against BASE65 (SC5)

All names below are node ids as they appear in BASE65. "Rehearsal" = measured with constants moved and a placeholder digest, schemas unmoved. Counts of red nodes: request..store_sealed group 52 of 214; replay/ledger/duplicate/entry/consumption/terminal 12 of 119; resume/command/retained_seal/retained_entry/store_sealed 44 of 104; crash matrix 175 of 696 (run id re-pointed); regen harness 3 of 18.

### 6.1 Needs a semantic edit (the plan names each; D67-04/05/06, SC3)

| Node | Why |
|------|-----|
| `tests/test_run_service_request.py::test_injected_constants_equal_their_sources` | D67-04 restructure |
| `tests/test_run_service_request.py::test_the_approved_profile_is_byte_unchanged` | the digest no longer equals the DEMO-1A profile's |
| `tests/test_run_service_authorization.py::test_ems_authority_supplied_as_the_authorization_is_refused` | `COUNTS_PATH` basis is 62a8955 |
| `tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original`, `::test_the_pin_split_record_states_the_ruled_split`, `::test_the_pin_split_record_check_is_load_bearing`, `::test_the_pin_split_record_names_both_pin_checks` | launcher and history-record lines built from live constants |
| `tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place` | asserts the split; GONE vs BASE65, replaced by the SC3 test (NEW) |
| `tests/test_run_service_applicability_pin.py::test_the_run_service_triple_equals_the_builder_triple`, `::test_the_v1_negative_control_is_the_real_v1_bytes`, `::test_a_v1_citing_records_file_is_refused_by_the_citation_check` | `_v1_citation()` and the `!=` asserts |
| `tests/test_run_service_store_journal.py::test_the_journal_stage_map_is_exactly_the_twenty_refusal_codes` | 20 to 21, `(12,3)` to `(12,4)`; renaming it is GONE plus NEW, so keep the name or rule the rename |
| `tests/test_run_service_authorization.py` code-count test at :708-715; `tests/test_run_service_request.py` at :649-651 and :686-688 and the new-code driver rows | 22 and 16 codes |
| `tests/test_run_service_request.py::test_each_request_check_is_load_bearing[SVC_EMS_PIN_SUPERSEDED]` | NEW node |

### 6.2 Heals with the schema edits (E2, E3) with no test edit expected [INFERRED from the rehearsal cause]

`tests/test_run_service_request.py::test_an_unknown_field_is_refused_by_the_closed_schema`, `::test_hand_checks_agree_with_the_request_schema`; `tests/test_run_service_chain.py::test_the_manifest_builder_agrees_with_its_schema`, `::test_the_manifest_schema_pins_the_control_set_and_the_ems_commit`, `::test_the_manifest_schema_pins_the_authority_blob`, `::test_the_run_id_digest_binding_is_hand_stricter_than_the_schema`, `::test_the_manifest_binds_a_retained_set_digest_or_null`. These were red only because the on-disk schemas were not moved in the rehearsal; confirm by rerunning after E2/E3.

### 6.3 Derived-literal reds (regen or ruled hand edit, § 5.2 and § 5.4)

- `test_run_service_identity.py`: `test_each_bound_field_changes_the_identity_end_to_end`, `test_the_identity_is_the_same_across_two_submissions_at_different_times`, `test_the_production_identity_is_load_bearing_end_to_end`, `test_fixture_run_ids_do_not_move_under_the_target_rule` (this one pins "49-PREREGISTRATION" run ids; its invariant, that the `.git` target rule moves no run id, needs a recomputation form, not new literals); `test_a_planted_volatile_identity_member_is_detected` was red in the first rehearsal only.
- `test_run_service_single_use.py::test_a_failed_run_spends_its_authorization_and_a_further_attempt_is_a_new_request`, `::test_a_new_authorization_is_a_new_identity`.
- `test_run_service_store_sealed.py::test_the_manifest_binds_the_injected_fixture_corpus_digest`, `::test_an_opened_run_binds_the_corpus_digest_in_its_manifest`.
- `test_run_service_terminal.py::test_the_rows_follow_the_profile_and_number_exactly_21`.
- `test_run_service_replay.py`: `test_a_sealed_run_replays_byte_for_byte`, `test_the_terminal_golden_is_independently_consistent`, `test_an_interrupted_failed_run_replays_from_its_stored_record`, `test_a_drift_blocked_run_replays_from_its_stored_record`, `test_a_resume_authorization_blocked_run_replays_from_its_stored_record`.
- `test_run_service_ledger.py::test_a_run_publishes_its_ledger_record_before_consumed`; `test_run_service_duplicate.py::test_a_duplicate_of_a_sealed_run_returns_the_existing_record`.
- `test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows`, `::test_a_second_seal_is_refused`, `::test_the_bound_file_recheck_is_load_bearing`, `::test_the_pre_run_applicability_check_is_load_bearing`.
- `test_run_service_command.py::test_every_command_outcome_prints_one_json_envelope`, `::test_the_command_refuses_relative_paths_with_exit_35_and_writes_nothing`; `test_run_service_retained_seal.py::test_a_fixture_only_seal_is_unchanged`.
- `test_run_service_resume.py`: 36 nodes, red mainly from the `RUN_ID` literal at :79 (all `test_resume_*`, `test_a_durable_package_*`, `test_verify_over_*`, `test_a_terminal_record_*`, `test_the_*_load_bearing` families listed in the rehearsal); the residual after the literal is corrected is unknown.
- `tests/test_run_service_applicability_pin.py`: 25 further nodes (`test_the_exact_type_check_is_load_bearing[*]` x10, `test_each_exact_type_plant_is_refused_through_run[*]` x10, `test_a_dict_subclass_*`, `test_a_str_subclass_*`, `test_verify_over_miscited_*`, `test_resume_over_miscited_*`, `test_the_verify_applicability_binding_check_is_load_bearing`) fail through `RUN_ID` imported from `test_run_service_resume`; they follow the resume literal and need no edit of their own [INFERRED from one traceback: `assert envelope["run_id"] == RUN_ID`, tests/test_run_service_resume.py:241].
- `tests/test_run_service_crash_matrix.py`: the 24 functions of § 5.4.

### 6.4 Harness nodes

`tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration`, `::test_the_admission_chain_is_load_bearing`, `::test_the_regeneration_does_not_depend_on_the_helper_modules_edits` [MEASURED red]. Fifteen of its 18 nodes stay green.

### 6.5 Expected not to change [MEASURED green in rehearsal]

`tests/test_run_service_consumption.py`, `tests/test_run_service_retained_*` (gaps, gaps_two, recovery, retained_entry), `tests/test_run_service_chain.py` apart from § 6.2, and the DEMO-1A and DEMO-1B suites (their code is byte-pinned at 62a8955 and untouched). `tests/test_run_service_pins.py` stays green only if no `aa4_`, `demo1a_`, `demo1b_`, `demo2_`, `demo3_` src file or the two named files is edited.

### 6.6 Shard counts

Every new, replaced or removed node moves the unsharded count; per R66-D13 the six shard counts in `tests/suite_shards.json` are re-recorded in the same commit (E9). The expected node delta of Phase 67 is: GONE `test_each_pin_is_checked_in_its_own_place`; NEW the SC3 test and its legs, the SC1 controls, the profile-tie tests, the rulings-record test, one `[SVC_EMS_PIN_SUPERSEDED]` load-bearing node; the exact numbers are to be fixed in the plan, not here.

## 7. Profile digest mechanics (item 6)

- **The constant.** `APPROVED_PROFILE_DIGEST` is at run_service_request.py:67-69. The run service never reads the profile file: no `run_service_*` module opens it, and the only src readers are demo1a/demo3 modules [MEASURED: grep of `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE` over src].
- **Canonical vs raw.** The digest in force is both: the raw sha256 of the file bytes equals `document_sha256(json.loads(bytes))`, because the file is already in canonical form (`serialize_record` = `json.dumps(record, indent=2, sort_keys=True)` plus one LF, src/hayes_verify/aa4_run_record_sink.py:101-109; `document_sha256` = sha256 of those bytes, demo1a_contracts.py:515-530) [MEASURED: both printed `347364b827a0f602`]. A new profile written through the same serializer keeps raw == canonical; the planner should say which form the new digest is and keep both ties.
- **The two ties today.** `test_injected_constants_equal_their_sources` asserts `APPROVED_PROFILE_DIGEST == document_sha256(profile)` (tests/test_run_service_request.py:661-663, canonical) and `test_the_approved_profile_is_byte_unchanged` asserts the raw sha256 equals `APPROVED_PROFILE_DIGEST` and the literal `347364b8...` and that the ruling record `23-CHECKPOINT-PROFILE-REVIEW.md` hashes to `b8aeaaa9974bd674...` (:891-909). The profile's own `approval` block cites that record at commit `3c8e899f0c` (profile :2-9).
- **What a new file needs.** (1) The new profile file; (2) a new `APPROVED_PROFILE_DIGEST`; (3) two new ties (canonical and raw) against the new file; (4) the DEMO-1A assertions kept as literals about the DEMO-1A file (so they stay true and still protect it); (5) a record of the checkpoint-2 approval. The control list inside is unchanged (the 21 ids, :664-668).
- **What the profile can pin.** The profile schema allows `ems_pin` to carry only `ems_commit` (schemas/demo1a_supported_control_profile.schema.json:27-34). "The profile pins 2.0.3" therefore means that one field; the path and blob pins live in the request and manifest constants. The only intended content difference between the two profile files is `ems_pin.ems_commit` (:243-245).
- **The approval block (OQ5).** The digest covers the `approval` block, so a new profile cannot cite the checkpoint-2 ruling that approves its own digest. The new file either keeps the DEMO-1A block (citing the Phase 23 ruling of the 21 controls) or cites some earlier record.
- **The gate cannot run on it.** `demo1a_profile_approval_gate` refuses `ems_commit != CONFIRMED_EMS_PIN` (:518) and is byte-pinned, so no test may push the new profile through it; the ties are digest and schema tests only. `jsonschema` validation against `schemas/demo1a_supported_control_profile.schema.json` should pass (commit_sha pattern; unchanged otherwise) [INFERRED].
- **What an in-place edit requires instead.** All of § 2.3 C1: the certification blob `8c0d2f42...` and canonical sha, the DEMO-1B packets, the demo3 records, `scripts/preflight.ps1`, plus every test reading the file (tests/test_demo1a_certification.py:104, :255, tests/test_demo1a_profile_records.py:58, tests/test_demo3_module_surface.py:41, tests/demo3_design_builder.py:56, tests/demo3_field_measurement.py:61, and byte-pinned src/hayes_verify/demo1a_profile_ancestry.py:166 and demo1a_profile_approval_gate.py:146).
- **Risk to check on adding a new JSON under docs/.** `tests/test_demo1b_acceptance_gate_record.py:2760-2766` reads every `*.json` under `docs/` and checks acceptance-kind records; a profile-kind file is not one, and grep found no census of profile files [MEASURED], but the plan should run that file and `tests/test_demo0_*.py` after the file lands (memory: a new file naming a spec token can reclassify a requirement).

## 8. EVER-01: the recorded three-PASS output (item 7)

Confirmed [CITED]. `.planning/milestones/v6.4-REQUIREMENTS.md:61-66` defines EVER-01 (the developer's three EMS verify steps, run with `!` and never by an agent, committed verbatim; a committed check asserts three PASS and the pin sha) and :130 ticks it ("Complete (42d8dc050d: 59-EVER01-RECORD.md, paste disclosed under D59-01; b550b89523: tests/test_ems_v2_verify_record.py)"). The record `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EVER01-RECORD.md` states:

- :13 `pin: 1544dc19ba235d732c832d1651895550ed5a265d`
- :25-27 `step_a_validate_at_pin: PASS`, `step_b_validate_at_87a46d1: PASS`, `step_c_notice_check: PASS`
- :19-21 `paste_bytes: 1264`, `paste_sha256: 8c4f21a692de629abc1a85b9cd8a9a535e2e96bce407e100f904bd374c6e2bd5`, `paste_lines: 13`
- :33 the first step printed `{"status": "PASS", "mode": "AT_PIN", ...}`; :38 and :44 the other two printed `PASS`.
- Disclosures (:7-9): the paste came from the developer's own terminal, not through `!`, and was transcribed through model text; the clone in the paste is not the clone the tests read.

The committed check is `tests/test_ems_v2_verify_record.py::test_the_record_has_no_problems` (:401). The ruling that made it a condition is `.planning/EMS-2.0.3-REPIN-RULING.md` E1 ("Re-pin once 3 steps PASS") and E5 ("Keep verify-first"). Nothing was run in `../ems` for this research. The disclosure about the paste's route is a standing caveat the planner should repeat in the retirement record rather than hide.

## 9. Open questions for the developer (agent-prepared options; nothing here is a ruling)

**OQ1. Phase 67 seam (D65-07; a verbatim ruling is required before plan 01).**
- A. "Maximal seam now (Recommended)": the § 2.4 text, new-file branch in `new:`. Each plan lists only what its ruled work edits.
- B. "Minimal now, amend later": E1-E5, E8, E9 and N1-N3 now, amend the line in place as the regen set is ruled.
- C. "Seam after checkpoint 1".
- Recommended: A (R66-01 precedent). The tradeoff is a wide ceiling versus repeated amendment rulings.

**OQ2. How the checkpoint-1 file choice is put (D67-01).** The file choice is its own blocking checkpoint, so the question is only what the seam assumes before it. Options: (A, recommended) the seam carries the new-file branch and checkpoint 1 shows both options with the C1/C2 consequences stated; "edit existing" then requires a separate lift of R65-02 and a seam amendment before any work; (B) rule the lift of R65-02 now, in advance. Recommended: A. The facts to show at checkpoint 1: C1 (certification blob and canonical-sha pin, DEMO-1B and demo3 citations, the approval gate's 62a8955 check) and C2.

**OQ3. Shape of the single 2.0.3 constant set (D67-04) — is a rename allowed?**
- A (recommended). Keep every existing name. Put the 2.0.3 values in one place and derive `CONFIRMED_EMS_COMMIT`, `CONFIRMED_AUTHORITY_BLOB`, `AUTHORITY_PATH`, `APPLICABILITY_EMS_COMMIT`, `APPLICABILITY_AUTHORITY_PATH` and `APPLICABILITY_AUTHORITY_BLOB` from it. `run_service_entry.py` and `run_service_chain.py` need no edit, `tests/test_run_service_applicability_pin.py:217-223` (two cites each of the `APPLICABILITY_*` names, none of the `CONFIRMED_*`) stays valid, and twelve test modules plus the regen child that serves E63-era helper bytes keep importing. The SC3 test proves the derivation by AST plus a rebinding leg.
- B. Rename to one family (for example `EMS_PIN_*`). Edits `run_service_entry.py`, `run_service_chain.py`, the applicability-pin source test and every importer.
- Recommended: A.

**OQ4. What SC1's negative control drives, and whether the request schema pins the commit and blob.** Facts: a full old triple is refused at stage 1 by `SVC_EMS_AUTHORITY_PATH_INVALID` (§ 3.2); `test_hand_checks_agree_with_the_request_schema` requires stage 1 and the schema to agree and asserts `HAND_STRICTER_THAN_SCHEMA == frozenset()` (tests/test_run_service_request.py:386-412), and stage 1 today checks only the path value and the 40-hex shape of commit and blob (:180-191).
- A (recommended). Stage 2 only. The schema's `authority_path` const moves to the v2 path and commit/blob stay pattern-checked. The control drives three shapes: old commit with the new path and blob; old blob with the new path and commit; old commit plus old blob with the new path (all `SVC_EMS_PIN_SUPERSEDED`); and one shape for the full old triple (`SVC_EMS_AUTHORITY_PATH_INVALID`, existing stop).
- B. Also pin the commit and blob as schema consts and add matching stage-1 predicates. Then the 2.0.3 triple is enforced at stage 1 and `SVC_EMS_PIN_SUPERSEDED` and `SVC_EMS_PIN_MISMATCH` become unreachable unless they move to stage 1, which changes `REQUEST_REFUSAL_CODES` (12) and the closing-packet figures.
- C. Place `SVC_EMS_PIN_SUPERSEDED` at stage 1 ahead of the path check.
- Recommended: A. SC1's wording "accept only the 2.0.3 triple" is met by stage 1 plus stage 2 together; the developer should confirm that reading.

**OQ5. The new profile's `approval` block and what checkpoint 2 records.** A. (recommended) copy the DEMO-1A `approval` block unchanged (the 21-control approval of Phase 23 stands), change only `ems_pin.ems_commit`, and record the digest approval in a Phase 67 checkpoint record committed alone, with the profile diff shown. B. a new approval block citing the Phase 67 checkpoint-1 ruling (possible, since it precedes the build). The digest of B covers that citation, so B is only possible with checkpoint 1's commit hash fixed first. Recommended: A.

**OQ6. How the regen harness is extended (D67-07), given § 5.3 and § 5.4.**
- A (recommended). Generation 2 inside the same file: a Phase 67 start commit, a Phase 67 site table whose old literals are the Phase 64-ruled values, new producers for the § 5.4 families, a Phase 67 rulings record and edits table (under the Phase 67 directory), and the Phase 64 expected tree frozen from its committed table instead of from the fresh run. One ruling per changed file as D67-07 says, `--apply67` writes only admitted ids, `ADMISSION_CHAIN` gets rows for the hand-edited candidates.
- B. A second harness file that imports the producers; the existing file still needs the three red nodes fixed, so it is an edit either way.
- C. Limit the harness to the 20 sites and W02, and hand-edit the § 5.4 literals under a per-file ruling with their derivation. This puts agent-derived figures in tests ("a figure the executor derived is circular"; the Phase 64 rule that no value is typed by hand).
- Recommended: A. Also to be ruled: "Keep old" on a module whose assertions are tied to the new values leaves the tree red; D67-03 already stops the phase and routes to a gap plan, which should be restated at the checkpoint.

**OQ7. Per-file dispositions D67-08 leaves open.** For each, the options are "left unchanged, reason recorded (Recommended)" or "regenerate or edit under a ruling". Items: the 3 phase26 goldens (C3); `scripts/preflight.ps1` (C2; scripts/ is never written, so "edit" is not available without a lift); `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` and W01 `bindings.ems_pin` (C4: leaving it unchanged keeps W01 byte-identical).

**OQ8. Where the retirement record and the new test live (SC3).** A (recommended): `docs/ems_v2/` for the record (beside the split record it retires, `new:` entry) and `tests/test_v67_repin.py` for the tests. B: the record under `.planning/` (no seam cost; tests already read `.planning` records). Also the shard for the new test file (the R66-03 pattern: one row at its sorted place, no estimates entry).

**OQ9. Test name for the stop-count test.** `test_the_journal_stage_map_is_exactly_the_twenty_refusal_codes` says "twenty"; the count becomes 21. Keep the name (no GONE/NEW node) or rename by ruling. Recommended: keep and fix the docstring, because a rename is a BASE65 GONE plus NEW.

Not asked because already ruled: D67-01..06 and the three checkpoint shapes.

## Architecture Patterns

### Recommended phase shape (planner's discretion within D67-01..03)

1. Plan 01, seam and pre-registration: append the ruled seam to `.planning/v6.6-DISPATCH-RULE.md` (append-only; the check pins the Phase 65 prefix), rehearse `--self-test`, commit the BASE65-keyed pre-registration of the sites, nodes and literals of §§ 5-6, run CHECK66 over every plan.
2. Checkpoint 1: the file choice (`checkpoint:human-verify`, orchestrator's own `AskUserQuestion`, never auto-approved).
3. Profile build (new file, constant NOT yet moved, digest measured) then checkpoint 2: digest approval shown with the profile diff.
4. Constants, schemas, stop (E1-E4) with the restructured and new tests (§§ 4.2, 6.1), in an order that leaves a bounded red window, each commit naming the tests it turns red or green.
5. Harness extension; run it with `--out` outside the repo; the before/after diff.
6. Output checkpoint (D67-02): one ruling per changed file, then `--apply` of admitted ids, then each hand edit with its `ADMISSION_CHAIN` row added in a follow-up commit.
7. Phase-end targeted run compared with BASE65 by a derived copy of the Phase 66 judge (`66-04-judge.py`, text in `66-09-SUMMARY.md`, which execs CLASS65 `parse_output`/`parse_baseline`), with GONE/NEW pre-registered; the full six-shard suite stays at Phase 69 (D66-06).

### Pattern: first-match chain with name lookup (the pattern the new stop must follow)

```python
# Source: src/hayes_verify/run_service_request.py:243-257 (existing shape; the SUPERSEDED row is the addition)
_PROFILE_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (SVC_PROFILE_DIGEST_MISMATCH, "_profile_digest_matches"),
    (SVC_CONTROL_SET_MISMATCH, "_control_set_matches"),
    (SVC_EMS_PIN_SUPERSEDED, "_ems_pin_not_superseded"),   # new, before the generic comparison
    (SVC_EMS_PIN_MISMATCH, "_ems_pin_matches"),
)

def _first_refusal(checks, *arguments):
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None
```

### Anti-Patterns to Avoid

- **Swapping the old values for new ones in `test_injected_constants_equal_their_sources`.** D67-04 says restructure; the demo1a constants stay 62a8955 and the equalities between the run-service and demo1a families are what must change.
- **Regenerating by `--apply` against the Phase 64 table.** It stops on drift (§ 5.3).
- **Typing a digest into a test.** Every changed literal comes from a producer driving `run`, as D64-02 requires.
- **Editing `docs/ems_v2/ems_v2_pin_split_record.md` or `EMS_2_0_3_PIN_RECORD.md`.** D67-08; the three split-record tests must keep passing against the unedited bytes.
- **Planning-doc edits that shift line numbers** other plans hard-code (memory: plan tasks pin absolute RESEARCH.md line numbers; make planning-doc edits line-neutral).

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Canonical digest of a profile or record | a new serializer or hash | `aa4_run_record_sink.serialize_record` and `demo1a_contracts.document_sha256` | One serializer is shared by the sink and the goldens (D4-03) |
| Permitted-paths check | a new script | `.planning/v6.6-DISPATCH-CHECK.py.txt` (accepts phases 65-69) | Self-tested; the rule file is append-only and pinned |
| Output regeneration | per-file ad-hoc scripts | the extended `tests/test_ems_v2_output_regen.py` | Site-identity edits, AST no-site-read check, byte pins and ADMISSION_CHAIN already exist |
| Phase-end compare | a new differ | a derived copy of `66-04-judge.py` over CLASS65 (`65-WREG-CLASSIFY.py.txt`) | Already pre-registers NEW/GONE/flips |
| Schema validation | hand checks | `Draft202012Validator` with the stage-1 agreement test | Stage 1 and the schema are pinned equal |
| Checkpoint rulings | agent-authored text | the orchestrator's own `AskUserQuestion`, recorded verbatim and committed alone | CLAUDE.md § Human checkpoints |

**Key insight:** the work is mostly a derived-value problem. Every digest that moves is a function of the request identity, so a harness that drives `run` is the only source that is not circular.

## Common Pitfalls

### Pitfall 1: the tree goes red between the constants commit and the regen apply
**What goes wrong:** E1 moves every digest, so about 290 nodes (§ 6) are red until the literals are updated; a plan that commits E1 without naming them breaks the "changes outcome only as a plan names it" rule (v6.6-DISPATCH-RULE.md:111).
**How to avoid:** name the nodes in the plan that turns them red and the plan that turns them green; keep the red window to commits inside one wave; run the targeted compare, not the full suite.
**Warning signs:** a CHANGED node in the compare that no plan names.

### Pitfall 2: stage 1 hides the new stop
**What goes wrong:** the committed control passes the full old triple and gets `SVC_EMS_AUTHORITY_PATH_INVALID`, so the new stop never has a green leg.
**How to avoid:** drive the three shapes of OQ4(A); include the load-bearing leg (disarm `_ems_pin_not_superseded` in memory and the result falls to `SVC_EMS_PIN_MISMATCH`).

### Pitfall 3: the harness cannot keep a file old
**What goes wrong:** a "Keep old" ruling on a Phase 64-admitted module leaves `test_every_admitted_output_equals_a_fresh_regeneration` red (§ 5.3).
**How to avoid:** the extension of OQ6 before the first output checkpoint, not after; D67-03 stops the phase on any rejection.

### Pitfall 4: one hand-edited candidate file and a stale chain row
**What goes wrong:** committing a digest site and a hand edit together in one candidate file; the row's parent bytes do not equal the expected bytes.
**How to avoid:** two commits per such file; the row is added in a third (the R65-01 pattern, edc3132a4c then a follow-up row commit).

### Pitfall 5: the plan-checker samples threat rows
**What goes wrong:** a PASS that covered only sampled rows (memory).
**How to avoid:** a scripted every-row audit that parses the LAST `threat_model` block of each plan and asserts the row count (memory: threat-model parse from the last block; the audit must exclude the threat block itself).

### Pitfall 6: the environment
**What goes wrong:** bare `python` (T-1-28), `--basetemp` on the command line (the repo already has it in `addopts`), two pytest processes at once (fixed `.pytest-temp`), `git clean/reset/stash/checkout --/restore --/merge`, `ruff --fix`, any command naming `../ems`.
**How to avoid:** substitute `./.venv/Scripts/python.exe`; check `ps -W | grep -i venv | grep -ic "pytho[n]"` before every pytest; use `git rev-list HEAD` piped to `grep -cx <sha>` for ancestry; lint only the files a task edits and run the line-length regression test after lint. If Git Bash crashes on start (exit 5, add_item), use PowerShell.

## Code Examples

### The superseded-set predicate (shape; names are the planner's)

```python
# Source: modelled on run_service_request.py:211-224 (`_ems_pin_matches`) and :129-133 (`_pin_field`)
SUPERSEDED_EMS_COMMIT: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"
SUPERSEDED_AUTHORITY_BLOB: Final[str] = "26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b"
SVC_EMS_PIN_SUPERSEDED: Final[str] = "SVC_EMS_PIN_SUPERSEDED"

def _ems_pin_not_superseded(request: object) -> bool:
    commit = _pin_field(request, "ems_commit")
    blob = _pin_field(request, "authority_blob")
    return not (
        (type(commit) is str and commit == SUPERSEDED_EMS_COMMIT)
        or (type(blob) is str and blob == SUPERSEDED_AUTHORITY_BLOB)
    )
```

### Re-running the rehearsal with the real tooling (plan 01)

```bash
# One pytest at a time; targeted files only; never --basetemp (addopts has it already).
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_request.py tests/test_run_service_authorization.py
# The harness as a script, directories outside the repository:
./.venv/Scripts/python.exe tests/test_ems_v2_output_regen.py --work <dir> --out <dir>
```

## Assumptions Log

| # | Claim | Section | Risk if wrong |
|---|-------|---------|---------------|
| A1 | A journaled stage-2 refusal exits 32 and no exit table needs a row | § 3.3 | a missing exit mapping would raise `ValueError` in `exit_code_of` |
| A2 | `tests/test_v6_closing_packet.py` is unaffected because it reads K's own tree | § 3.3 | its figures (21, 3) would go red and need a ruled change |
| A3 | the two single-constant isolations (pin alone, digest alone) each move all 20 sites | § 5.2 | the pre-registered set per cause is not as stated; the combined set is measured |
| A4 | the 36 extra crash-matrix digests all change | § 5.4 | the count of literals to regenerate is lower |
| A5 | the chain tests (§ 6.2) heal with the schema edits and need no test edit | § 6.2 | `tests/test_run_service_chain.py` joins the edit list |
| A6 | the residual red set after the literal families are fixed is empty | § 5.4 | further literals exist; measure in plan 01 |
| A7 | a profile-kind JSON under `docs/run_service/` trips no census test | § 7 | one more file in the seam or a moved path |
| A8 | the new profile validates against the DEMO-1A profile schema | § 7 | the new file needs a schema change |

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|-------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | every command | yes | 3.12 | none needed |
| pytest 8.4.2 with `tests.aa4_suite_netblock` | rehearsal and gates | yes | 8.4.2 | none needed |
| git (Git Bash and PowerShell) | derivations, ancestry | yes | | PowerShell if Git Bash crashes on start (it did once in this session) |
| `../ems` clone | tests that read it at pytest time (existing) | not touched | n/a | the verify-first condition is met by the recorded v6.4 output (§ 8); no agent runs anything there |
| `gsd-sdk`/`gsd-tools` state, roadmap, requirements and phase calls | n/a | denied by the guard even for reads | | use Read and Grep |

No missing dependency blocks the phase.

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json`, so this section is included.

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (Python 3.12, `./.venv/Scripts/python.exe`) |
| Config file | `pyproject.toml:25-28` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`); `workflow.test_command` in `.planning/config.json` (gives the unusable bare-`python` form for other tools: substitute the venv path) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_request.py tests/test_run_service_authorization.py tests/test_run_service_chain.py tests/test_run_service_store_journal.py tests/test_run_service_applicability_pin.py tests/test_run_service_entry_sources.py tests/test_run_service_identity.py` (about 26 s in the rehearsal) |
| Regen harness | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py` (about 31 s; run in the background) |
| Crash matrix | the file alone took 280 s: background only |
| Dispatch gate | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` prints `PROBLEMS 0`; `--self-test` for the check itself |
| Full suite | not in this phase (Phase 69, six serial shards, about 5.5 h) |

### Phase Requirements to Test Map

| Req | Behavior | Test type | Automated command or check | Exists? |
|-----|----------|-----------|----------------------------|---------|
| DPIN-01 | request schema and module accept only the v2 path/2.0.3 pin | unit | `tests/test_run_service_request.py::test_hand_checks_agree_with_the_request_schema` and a new `test_the_request_schema_pins_the_2_0_3_authority_path` | partly; new test is Wave 0 |
| DPIN-01 | old commit or blob refused by `SVC_EMS_PIN_SUPERSEDED`; full old triple by the path stop | unit | new `test_a_request_citing_the_superseded_commit_or_blob_is_refused_with_svc_ems_pin_superseded` (three shapes plus the full-triple shape) | Wave 0 |
| DPIN-01 | the new check is load-bearing | unit | new `test_the_superseded_check_is_load_bearing` (disarm in memory, restore) | Wave 0 |
| DPIN-01 | the stop is in the journal vocabulary | unit | `tests/test_run_service_store_journal.py` stage-map test (updated) and schema enum equality at :204 | exists, to be updated |
| DPIN-02 | digest constant equals the new profile (canonical and raw) | unit | new `test_the_run_service_profile_digest_equals_the_new_profile_file` | Wave 0 |
| DPIN-02 | DEMO-1A profile byte-unchanged | unit | restructured `test_the_approved_profile_is_byte_unchanged` | exists, to be updated |
| DPIN-02 | the file choice and the digest approval are recorded verbatim, not agent-authored | record test | new `test_the_phase_67_profile_choice_and_digest_approval_are_recorded_verbatim` (parses the committed records; refuses `Not ruled.` and any agent-authored selection) plus the two blocking checkpoints | Wave 0 |
| DPIN-02 / SC3 | one 2.0.3 pin governs control selection and applicability, with a load-bearing leg | unit | new `test_one_2_0_3_pin_governs_control_selection_and_applicability` (rebinding the single source flips both checks) | Wave 0 |
| SC3 | WSPLIT-01 retired by a committed record | record test | new `test_the_wsplit_retirement_record_states_the_retirement`; `test_the_pin_split_record_states_the_ruled_split` still passes on the unedited history record | partly |
| DOUT-01 | every admitted output equals a fresh regeneration; unruled files unchanged | unit | `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` (extended) | exists, red until extended |
| DOUT-01 | per-file rulings recorded verbatim | record test | new rulings-record test over the Phase 67 rulings file | Wave 0 |
| SC5 | no unnamed outcome change vs BASE65 | compare | derived `66-04-judge.py` over the Phase 67 file set | Wave 0 |

### Sampling Rate

- **Per task commit:** the test files that task edits, plus CHECK66.
- **Per wave merge:** the quick run command and the regen harness file.
- **Phase gate:** a background targeted run of every file named in §§ 5-6 compared node by node with BASE65 (D66-06 shape), then `/gsd-verify-work`.

### Wave 0 Gaps

- [ ] `tests/test_v67_repin.py` (or the ruled name): the SC1, SC3 and profile-tie tests and the two record tests above
- [ ] the Phase 67 rulings record and edits file formats (modelled on `64-WOUT-RULINGS.md`, `64-WOUT-EDITS.json`)
- [ ] the pre-registration record of §§ 5.2, 5.4, 6 re-measured with the real digest
- [ ] harness extension of OQ6 and its own self-tests (load-bearing legs, as the existing file does)
- [ ] the Phase 67 seam section in `.planning/v6.6-DISPATCH-RULE.md` and its `--self-test` rehearsal

## Security Domain

`security_enforcement` is absent from config, so this section is included. No network, credential, target or `../ems` access is involved (CLAUDE.md § Scope; fixture-only).

### Applicable ASVS categories

| Category | Applies | Standard control |
|----------|---------|------------------|
| V5 Input validation | yes | the closed request schema (`additionalProperties: false`) and the stage-1 predicates, kept in agreement by `test_hand_checks_agree_with_the_request_schema` |
| V6 Cryptography | yes (digests only) | `hashlib.sha256` through the existing serializer; no custom hashing |
| V2, V3, V4, V7-V14 | no | no authentication, session, access-control, logging or network surface is touched |

### Threat inventory (every mitigation names its enforcing check; checks marked NEW are created by a plan task of this phase, the planner binds the task id)

| ID | STRIDE | Threat | Disposition | Mitigation Plan (enforcing check) |
|----|--------|--------|-------------|-----------------------------------|
| T-67-01 | Spoofing | a request citing the superseded commit or blob is accepted | mitigate | `test_a_request_citing_the_superseded_commit_or_blob_is_refused_with_svc_ems_pin_superseded` (NEW) and `test_the_superseded_check_is_load_bearing` (NEW) |
| T-67-02 | Tampering | request schema and stage 1 drift apart | mitigate | `tests/test_run_service_request.py::test_hand_checks_agree_with_the_request_schema` (exists) |
| T-67-03 | Tampering | `APPROVED_PROFILE_DIGEST` differs from the profile file | mitigate | `test_the_run_service_profile_digest_equals_the_new_profile_file` (NEW, canonical and raw legs) and the restructured `test_the_approved_profile_is_byte_unchanged` (exists) |
| T-67-04 | Repudiation / Elevation | an agent authors or auto-approves a checkpoint ruling | mitigate | the three blocking `checkpoint:human-verify` gates run by the orchestrator's own `AskUserQuestion` (CLAUDE.md § Human checkpoints); supplemented by `test_the_phase_67_profile_choice_and_digest_approval_are_recorded_verbatim` (NEW) and the rulings-record test (NEW). The checkpoint is the control; the tests only check the record's form |
| T-67-05 | Tampering | an edit lands in the never-edited set or outside the seam | mitigate | `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` printing `PROBLEMS 0` over every plan; `tests/test_run_service_pins.py` (the 45 files); `git diff --quiet HEAD -- docs/demo1a docs/demo1b` exiting 0 |
| T-67-06 | Tampering | a regenerated output is applied without a ruling | mitigate | `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` (extended) and the Phase 67 rulings-record test (NEW) |
| T-67-07 | Tampering | a regenerated value is read from a failing assertion or typed by hand (circular) | mitigate | `tests/test_ems_v2_output_regen.py::test_the_generator_reads_no_site_constant` (exists; the new producers must be inside its scope, a task of the harness plan) |
| T-67-08 | Denial | the new stop is journaled but missing from the journal schema, so the journal entry is invalid | mitigate | `tests/test_run_service_store_journal.py` stage-map test (`JOURNAL_SCHEMA["properties"]["reason_code"]["enum"] == list(codes)`, :204; updated) |
| T-67-09 | Tampering | the dated history record is rewritten | mitigate | `tests/test_run_service_entry_sources.py::test_the_pin_split_record_states_the_ruled_split` (kept, literal-built) and `git diff --quiet HEAD -- docs/ems_v2/ems_v2_pin_split_record.md docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` exiting 0 |
| T-67-10 | Tampering | the retirement record claims more than it records | mitigate | `test_the_wsplit_retirement_record_states_the_retirement` (NEW) |
| T-67-11 | Denial | the shard manifest is stale after node changes | mitigate | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (exists) |
| T-67-12 | Elevation / scope | a run, a network call or a command in `../ems` | mitigate | every pytest command carries `-p tests.aa4_suite_netblock`; the PreToolUse guard denies `../ems`/`standars/ems` references and the banned git verbs (memory: guard.py hook). Verification is `./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt` plus the executor's command log |
| T-67-13 | Tampering | the interpreter binds to the sibling worktree (T-1-28) | accept | the risk is existing and tracked as T-1-28; every command uses `./.venv/Scripts/python.exe` and the guard hook denies bare `python` |
| T-67-14 | Tampering | a mixed request (new commit with old blob, or the reverse) is mis-coded | mitigate | the three-shape control of OQ4(A) in the SC1 test (NEW), asserting `SVC_EMS_PIN_SUPERSEDED` for each |

## State of the Art

| Old | Current | Changed | Impact |
|-----|---------|---------|--------|
| v6.5 split: 62a8955 for the request profile pin, 2.0.3 for applicability (WSPLIT-01, D63-01, start ruling Q4) | one 2.0.3 pin everywhere (start ruling Q7, "Request and profile (full)") | v6.6 start, 2026-11-26 | Phase 67 removes the split |
| `REQUEST` and `PROFILE` constants asserted unequal (`APPLICABILITY != CONFIRMED`, tests/test_run_service_applicability_pin.py:231-233) | one set plus a refused superseded set | Phase 67 | those assertions invert |
| output rulings by id W01-W14, N01-N07 against E63 (Phase 64) | a Phase 67 generation of rulings keyed to the Phase 64-ruled bytes | Phase 67 | § 5.3 |

## Sources

### Primary (HIGH confidence; read this session)
- `src/hayes_verify/run_service_request.py` (whole file to :460), `run_service_chain.py:80-125, :330-390`, `run_service_entry.py:570-610, :870-905, :1862-1892`
- `schemas/run_service_request.schema.json:1-80`, `run_service_manifest.schema.json:40-125`, `run_service_journal_entry.schema.json:28-140`, `schemas/demo1a_supported_control_profile.schema.json`
- `tests/test_ems_v2_output_regen.py` (the constants, OUTPUTS, `regenerate`, `expected_tree`, `admission_chain`, edits-table and apply sections, the first ten tests) and its runs as a script and as pytest under the scratch plugin
- `tests/test_run_service_request.py`, `_authorization.py`, `_entry_sources.py`, `_applicability_pin.py`, `_store_journal.py`, `_identity.py`, `_terminal.py`, `_pins.py`, `tests/test_v6_closing_packet.py:1590-1665`, `tests/test_ems_v2_pin_copy.py:520-590`
- `.planning/v6.6-DISPATCH-RULE.md`, `.planning/v6.6-DISPATCH-CHECK.py.txt`, `.planning/v6.6-MILESTONE-START-RULINGS.md` (§ Q7, supersession note), `.planning/EMS-2.0.3-REPIN-RULING.md`, `.planning/REQUIREMENTS.md:54-67`, `.planning/ROADMAP.md:3118-3142`
- `.planning/phases/59-verify-and-vendor-.../59-EVER01-RECORD.md`, `.planning/milestones/v6.4-REQUIREMENTS.md:61-66, :130`
- `.planning/phases/64-*/64-WOUT-EDITS.json`, `64-WOUT-RULINGS.md`; `66-CONTEXT.md`, `66-PLAN-RULINGS.md`, `66-RULINGS-CHECKPOINT.md` (R66-D13), `66-09-SUMMARY.md` (the judge text)
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `DEMO_1A_CERTIFICATION.json:60-117`, `docs/ems_v2/ems_v2_run_service_package_golden.json`, `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, `scripts/preflight.ps1:25-45`
- `65-WREG-BASELINE.txt` (format and node counts)

### Secondary (MEDIUM)
- the in-memory rehearsals (scratch plugins, scratchpad `rehearse67/`): placeholder profile digest, so the sets are measured and the values are not

### Tertiary (LOW)
- none; every `[INFERRED]` item is listed in the Assumptions Log

## Metadata

**Confidence breakdown:**
- Seam inventory and conflicts: HIGH (file:line reads plus a measured regeneration)
- Old-pin classification: HIGH (grep over the whole tree)
- New stop and enumerations: HIGH for the tuples, schemas and tests; MEDIUM for the exit code and the closing packet (inferred)
- Regen surface: HIGH for the 20/29/W01/W02 result, MEDIUM for the crash-matrix literal count and the residual set
- Node set: MEDIUM (placeholder digest; schemas unmoved in the rehearsal)

**Research date:** 2026-11-29
**Valid until:** until Phase 67 plan 01 commits its pre-registration; the repository is the source and moves with each commit
