# Phase 63: Binding Switch -- Run Service Bound to 2.0.3, Profile Split & Not-Wired Gate - Context

**Gathered:** 2026-11-23
**Status:** Ready for planning

<domain>
## Phase Boundary

The run service binds applicability only to EMS 2.0.3 (commit `1544dc19ba235d732c832d1651895550ed5a265d`, path
`registry/archive_assessment_applicability_authority_v2.json`, blob `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`).
The staged Phase 62 records (`docs/ems_v2/ems_v2_run_records_2_0_3.json`, sha256 `f1570977...`) are installed over
`docs/run_service/PINNED_APPLICABILITY_RECORDS.json` (today sha256 `149c4187...`) in one atomic change. That change
also carries the sha pin (`run_service_entry.py:221`, `tests/test_run_service_applicability_pin.py:51`) and the
citation switch (D62-03). A records file citing 62a8955 / 26197f68 is refused. The approved profile `347364b8` and its
ruling record stay byte-unchanged, and the profile/authority split is recorded and enforced (Q4). The not-wired gate
is narrowed (WGATE-01). `RUN_SERVICE_IMPORT_CLOSURE`, `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE` and the crash-matrix
module lists do not change.

Requirements: WBIND-01, WSPLIT-01, WGATE-01, WREG-01 (and WREC-01's install half, per D62-03).
Fixture-only. No run and no run request (Q1).

</domain>

<decisions>
## Implementation Decisions

On 2026-11-23 the developer selected all four offered areas. The developer answered four questions in one
`AskUserQuestion` call and two more in a second call. All were asked through the orchestrator's own `AskUserQuestion`
in the main session; no subagent relayed any of them. Each selection is quoted verbatim below. The full questions and
every option offered are in `63-DISCUSSION-LOG.md`. An option marked "(Recommended)" was the orchestrator's
recommendation; selecting it is the developer's ruling. A plan must not re-ask these questions or re-decide them.

### Pin split (WBIND-01, WSPLIT-01, Q4)
- **D63-01:** "Pin stays profile; 2.0.3 as constants (Recommended)".
  - The request/manifest field `ems_authority_pin` keeps 62a8955 / `registry/archive_assessment_applicability_authority.json`
    / 26197f68. It now means the profile's `ems_pin`.
  - `schemas/run_service_manifest.schema.json`, `schemas/run_service_request.schema.json`,
    `src/hayes_verify/run_service_chain.py` and the request field are **not edited**. All three paths are outside the
    v6.5 seam.
  - `CONFIRMED_EMS_COMMIT`, `CONFIRMED_AUTHORITY_BLOB` and `AUTHORITY_PATH` stay as they are. `_ems_pin_matches`
    (`run_service_request.py:206`) still checks the profile pin against them.
  - New 2.0.3 constants (commit, v2 path, blob) go in `src/hayes_verify/run_service_request.py`. They must not go in a
    new module, because that would change the run-service import closure. The planner proposes the names.
  - `_pinned_records_bound` (`run_service_entry.py`, near :840-870) and `_applicability_bound` (`run_service_entry.py:567`)
    compare each record's one citation to the new 2.0.3 constants, not to the manifest's `ems_authority_pin`.
  - Accepted consequence: the manifest does not record the 2.0.3 authority. The records-file sha pin covers it.
  - **WSPLIT-01 named test:** it shows that each pin is checked in its own place. The profile pin is checked by
    `_ems_pin_matches` against `CONFIRMED_*`, and the authority by the citation checks against the 2.0.3 constants. It
    has load-bearing legs: swapping either pin is refused by its own check, and only by that check.
  - **WSPLIT-01 committed record:** it states the split as ruled at Q4 and cites D63-01.

### v1 negative control (WBIND-01, SC1)
- **D63-02:** "Both legs, existing stop code (Recommended)".
  - **Leg 1:** the real v1 bytes (sha256 `149c4187faf3...`) are refused by the sha pin.
    - The test must not use git at test time. The researcher/planner decides where the v1 bytes come from, for
      example a committed `ems_v2_`-prefixed fixture copy. WREC-01 says the v1 file's bytes stay recoverable "from
      git history only" for the *installed* path. A fixture copy of the v1 bytes would be a new file. Whether that
      reading holds goes to the developer at planning; the planner does not decide it.
  - **Leg 2:** the staged 2.0.3 records with the citation swapped to the measured v1 triple. The sha is monkeypatched
    to match, so the citation check is what refuses them.
  - Both legs use the existing codes (`SVC_BOUND_FILES_NOT_PINNED` / `SVC_APPLICABILITY_NOT_BOUND`). No new refusal
    code, and the refusal-code tuples do not move.
  - Each leg is load-bearing, disarmed and restored in memory (the classifier rule: no on-disk disarm).

### Golden drift at the swap (WREG-01, SC5)
- **D63-03:** "Measure first, then ask per test (Recommended)".
  - Before planning, the researcher measures which tests the swap turns red. The swap is applied only in memory or in
    a scratch copy outside the tree, never in the tree.
  - Each red test is named in a Phase 63 plan and put to the developer **per test** at planning: carry it red to the
    Phase 64 checkpoint, or another disposition the developer gives.
  - D62-03's "every phase end stays green" is read for Phase 63 as "green except the reds the developer ruled". A
    golden is never regenerated or accepted in 63 unless the developer rules that for that file.
  - The R62-B1 demo0 reds (live EMS clone) are already ruled "Accept as reference" and are not part of this question.

### Carried Phase 62 review debt
- **D63-04:** "Fix WR in 63, carry Info (Recommended)".
  - One Phase 63 plan fixes CR62R3-WR-01..03 in the builder's scope gate:
    - a node-type allowlist that refuses `Match`, `Global`/`Nonlocal` and attribute stores (other than any
      `self.problems`-style accumulator the gate itself needs);
    - the nine writer-only names pinned in the disjointness test.
  - Only `ems_v2_` files change. The staged 2.0.3 bytes do not change.
  - CR62-IN-01..07, CR62R2-IN-01..04 and CR62R3-IN-01 carry to Phase 64 or the milestone audit, listed as debt.

### Not-wired gate (WGATE-01, SC3)
- **D63-05:** "Exact path allowlist (Recommended)".
  - The set of files admitted as naming `ems_v2_decision_reader` is a frozen set of exact paths:
    - in src, the reader itself and `src/hayes_verify/ems_v2_run_records.py` (already the exact list at
      `tests/test_ems_v2_decision_reader_purity.py:240`, from R62-02);
    - in tests, the named builder tests that exist today, `tests/test_ems_v2_run_records.py` and
      `tests/test_ems_v2_run_records_purity.py`, plus the reader's own tests.
  - The planner settles the exact test list by measurement.
  - A new file that names the reader turns the test red until a plan adds it.
  - It is load-bearing: a planted extra module is refused.
  - A separate assertion with its own load-bearing leg shows the reader is outside every `run_service_*` import
    closure.

### Claude's Discretion
- The names of the new 2.0.3 constants in `run_service_request.py` (D63-01).
- The location and file name of the WSPLIT-01 committed record. It is either a `.planning/` record or an
  `ems_v2_`-prefixed doc. A new file is not an edit to the profile or its ruling record.
- How the WSPLIT-01 and WBIND-01 tests are split across the six R62-03 seam test files, or into new
  `tests/test_ems_v2_*.py` files. New test files need an R62-01 shard row.

### Open items the planner must put to the developer, not decide
- The source of the leg-1 v1 bytes, and whether a fixture copy is consistent with WREC-01 "git history only" (D63-02).
- The per-test disposition of every test the swap turns red (D63-03).
- Any edit an implementation would need outside the seam, for example to `run_service_chain.py`, a schema, or a test
  outside the six R62-03 files and the `ems_v2_` files. This is a stop under the dispatch rule
  (`.planning/v6.5-DISPATCH-RULE.md:155`), not a silent edit.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and scope
- `.planning/v6.5-MILESTONE-START-RULINGS.md` -- Q2 seam, Q3 replace, Q4 split, Q5 builder, Q6 per-file outcomes, Q7 edit supersession
- `.planning/v6.5-DISPATCH-RULE.md` -- seam paths, R62-01 shard-row exception, R62-02 gate edit, R62-03 six seam test files, the stop rule (:155), the permitted-paths format
- `.planning/REQUIREMENTS.md` -- "Seam" (:26-36), WBIND-01, WSPLIT-01, WGATE-01, WREG-01, WREC-01
- `.planning/ROADMAP.md` -- Phase 63 section and success criteria SC1-SC5
- `CLAUDE.md` -- threat-model rule (every `mitigate` row names its enforcing check), interpreter binding, protected worktree, § Scope

### Phase 62 inputs
- `.planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-CONTEXT.md` -- D62-01 (stamp EMS_AUTHORITY), D62-03 (stage then swap; byte equality in 63)
- `.planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-REVIEW-RULINGS.md` -- carried debt list (R62E-01..03)
- `.planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-REVIEW-R3.md` -- CR62R3-WR-01..03 with the suggested node-type allowlist fix
- `.planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-WREG-RESULT.md` -- the WREG-01 baseline and R62-B1 reds
- `.planning/phases/62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file/62-VERIFICATION.md` -- what Phase 62 delivered

### Code
- `src/hayes_verify/run_service_request.py` -- `AUTHORITY_PATH` :64, `CONFIRMED_*` :93-94, `_ems_pin_matches` :206, `_PROFILE_CHECKS`
- `src/hayes_verify/run_service_entry.py` -- `PINNED_APPLICABILITY_SHA256` :221, `_applicability_bound` :567, `_pinned_records_bound`
- `src/hayes_verify/run_service_chain.py` :370 -- builds `ems_authority_pin` from `CONFIRMED_*` (outside the seam; not edited)
- `schemas/run_service_manifest.schema.json` :58-90 and `schemas/run_service_request.schema.json` -- `ems_authority_pin` consts (outside the seam; not edited)
- `docs/ems_v2/ems_v2_run_records_2_0_3.json` -- staged bytes to install
- `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` -- install target
- `tests/test_run_service_applicability_pin.py` -- sha pin :51; `PINNED_RECORDS_SHA256` is imported by `tests/test_run_service_command.py:48`
- `tests/test_ems_v2_decision_reader_purity.py` :238-257 -- the current not-wired gate and its load-bearing walk
- `tests/test_run_service_pins.py` -- the 45 byte pins; must pass
- `docs/run_service/TERMINAL_RECORD_GOLDEN.json`, consumed by `tests/test_run_service_replay.py:58` -- a likely drift candidate (D63-03)

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `_pinned_file_digest_matches` / `_pinned_records_bound` in `run_service_entry.py`: the sha-then-citation chain. D63-01
  changes only which constants the citation is compared to.
- `files_naming_the_reader` in `tests/test_ems_v2_decision_reader_purity.py`: the walk the narrowed gate extends to tests.
- `tests/test_run_service_command.py:633,683` already monkeypatches `entry.PINNED_APPLICABILITY_SHA256`. This is the
  pattern for leg 2 of D63-02. Use the sweep-safe monkeypatch form; see the memory note on consumption-record sweeps.

### Established Patterns
- Load-bearing legs are disarmed and restored in memory, never on disk.
- Byte-for-byte equality between the installed and staged records (D62-03).
- Planning-doc edits are line-neutral, insert-only and byte-checked. ROADMAP.md is mixed CRLF.

### Integration Points
- `_applicability_bound` takes `manifest` and currently derives the wanted citation from `manifest["ems_authority_pin"]`.
  Under D63-01 it stops doing that for the citation. The manifest argument stays in the signature unless the planner
  shows that removing it is closure-neutral and inside the seam.

</code_context>

<specifics>
## Specific Ideas

- 2.0.3 triple, measured from the staged file: `1544dc19ba235d732c832d1651895550ed5a265d`,
  `registry/archive_assessment_applicability_authority_v2.json`, `e8637ed0aa94f616be1edcb96edb65a4d5a6843e`.
- v1 triple: `62a8955dc28d9458cd1167fad314926e057c31fc`, `registry/archive_assessment_applicability_authority.json`,
  `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`. Synthetic fixtures use these measured values.

</specifics>

<deferred>
## Deferred Ideas

- Recording the 2.0.3 authority in the run manifest (a second pin field). D63-01 rejected it for v6.5; it would need
  schema and `run_service_chain.py` edits outside the seam.
- Info debt CR62-IN-01..07, CR62R2-IN-01..04 and CR62R3-IN-01: Phase 64 or the v6.5 audit (D63-04).
- Regenerating and ruling the goldens: Phase 64 (Q6), unless the developer rules otherwise per file under D63-03.

</deferred>

---

*Phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate*
*Context gathered: 2026-11-23*
