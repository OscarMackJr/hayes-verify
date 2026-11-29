# Phase 67: Full 2.0.3 Re-pin -- Request, Profile & Ruled Outputs - Context

**Gathered:** 2026-11-28
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 67 makes one EMS pin, 2.0.3, govern the whole run (v6.6 start ruling Q7, "Request and profile (full)"). That
option's text: "One EMS pin (2.0.3) everywhere: a new profile digest, a request schema re-pin, goldens regenerated and
ruled per file. Removes the split." Requirements: DPIN-01, DPIN-02, DOUT-01 (ROADMAP Phase 67, SC1-SC5).

The 2.0.3 triple: commit `1544dc19ba235d732c832d1651895550ed5a265d`, path
`registry/archive_assessment_applicability_authority_v2.json`, blob `e8637ed0aa` (full
`e8637ed0aa94f616be1edcb96edb65a4d5a6843e`). The superseded triple: commit `62a8955dc28d9458cd1167fad314926e057c31fc`,
path `registry/archive_assessment_applicability_authority.json`, blob `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`.

Already settled, not re-asked here:
- Q7 retires v6.5 WSPLIT-01 and supersedes v6.5 start ruling Q4 ("keep profile 347364b8") and D63-01.
- The re-pin's verify-first condition (`.planning/EMS-2.0.3-REPIN-RULING.md` E1, E5) was met in v6.4 (EVER-01). The
  researcher confirms the recorded three-PASS output and cites it; no agent runs anything in `../ems`.
- DPIN-02 / SC2: the choice between a new profile file and an edit of the existing one, and the approval of the new
  profile digest, are each recorded verbatim from a blocking checkpoint. Neither is decided in this discussion.
- Fixture-only, no run (CLAUDE.md § Scope; v6.6 Q2). Phase 66's R66-D13 standing rule applies: any node change
  re-records the six shard counts in the same commit.

</domain>

<decisions>
## Implementation Decisions

### Checkpoint order
- **D67-01 -- Two profile checkpoints.** Checkpoint 1, early: the file choice only (new profile file, leaving
  `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` and the 45 pinned src files untouched, or an edit of
  that profile). A plan then builds the 2.0.3 profile in the chosen form and measures its digest. Checkpoint 2: the
  digest approval, shown with the profile diff. No regeneration starts before checkpoint 2.
  [Selected: "Two checkpoints (Recommended)"]
- **D67-02 -- Output rulings at their own, later checkpoint.** After the digest is approved and the regen script has
  run, a separate blocking `checkpoint:human-verify` shows every regenerated output's before/after diff, one ruling
  per file (mirrors Phase 64's WOUT checkpoint). [Selected: "Separate, after digest (Recommended)"]
- **D67-03 -- A rejection stops the phase.** If the digest is rejected, or an output file is ruled not accepted, that
  file stays unchanged, the phase pauses, and the developer is asked how to proceed; the answer routes to a gap plan.
  Nothing downstream of the rejected item lands. [Selected: "Stop and gap-plan (Recommended)"]
- All three checkpoints are orchestrator-run, blocking, never auto-approved; agent-prepared options only, agent text
  never rules (CLAUDE.md § Human checkpoints).

### Pin constants and the old-pin stop
- **D67-04 -- One constant set plus a refused superseded set.** One 2.0.3 constant set in
  `src/hayes_verify/run_service_request.py` is used by both the request check and applicability (today:
  `CONFIRMED_*` :93-94 and `APPLICABILITY_*` :95-99, the WSPLIT-01 pair). The 62a8955 / 26197f68 values survive only
  as a named superseded set that the stop refuses. The byte-pinned DEMO-1A constants
  (`demo1a_applicability_resolution.CONFIRMED_EMS_PIN`, `fixture_package_launcher.BOUND_AUTHORITY_BLOB`) stay 62a8955
  as DEMO-1A history, and `test_injected_constants_equal_their_sources` (tests/test_run_service_request.py:661-675) is
  restructured rather than having its values swapped. [Selected: "One set + refused old set (Recommended)"]
- **D67-05 -- A new named stop for the superseded pin.** `SVC_EMS_PIN_SUPERSEDED` refuses a request citing the known
  old commit or blob, checked before the generic comparison; any other wrong pin keeps `SVC_EMS_PIN_MISMATCH`. The
  committed negative control (DPIN-01 / SC1) asserts the new stop. The researcher finds every pinned stop / exit-code
  table and crash-matrix name list this moves (grep before planning) and the plan names each.
  [Selected: "New named stop (Recommended)"]
- **D67-06 -- The manifest re-pins too.** `schemas/run_service_manifest.schema.json` (consts :64 blob, :76 commit,
  :106 `profile_document_sha256`) and the checks in `src/hayes_verify/run_service_chain.py:356-372` move to the 2.0.3
  triple and the new profile digest, so one pin holds everywhere. Both files join the Phase 67 seam by ruling.
  [Selected: "Yes, manifest too (Recommended)"]
- SC3: a committed record states that WSPLIT-01 is retired, and a named test with a load-bearing leg proves the one
  pin governs both control selection and applicability (today `test_each_pin_is_checked_in_its_own_place`,
  tests/test_run_service_entry_sources.py:428-554, asserts the opposite and must be replaced by ruling).

### Regen mechanism (agent pick, not a ruling)
- **D67-07 -- Extend the existing regen harness.** Agent pick (not a ruling), made under the developer's instruction to
  take the recommended option for this area. `tests/test_ems_v2_output_regen.py` stays the committed regeneration
  script (DOUT-01). Phase 67 adds its own edits file under the Phase 67 directory (`64-WOUT-EDITS.json` is never
  edited) and `ADMISSION_CHAIN` rows for each ruled commit (D65.1-01). A ruling is one per changed file: each whole
  golden (W01 `docs/ems_v2/ems_v2_run_service_package_golden.json`, W02 `docs/run_service/TERMINAL_RECORD_GOLDEN.json`,
  any other changed golden) and each test module whose inline digest/length sites change. The planner may propose a
  different granularity only by putting it to the developer.

### History records (agent pick, not a ruling)
- **D67-08 -- Dated history stays as written.** Agent pick (not a ruling), same instruction. Records that describe
  DEMO-1A or v6.5 as they were (the DEMO-1A certification and acceptance docs, the demo3 run-request and design docs,
  `docs/ems_v2/ems_v2_pin_split_record.md`) are not rewritten; the WSPLIT-01 retirement is a new record. Any file that
  a test reads as live state and that changes with the re-pin (for example the 3 `tests/fixtures/demo1a/golden/
  phase26-*/package.json` goldens, `scripts/preflight.ps1:39`, `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` feeding
  W01's `bindings.ems_pin`) is not "history": it is regenerated or edited only under a DOUT-01 per-file ruling, or
  left unchanged with the reason recorded.

### Claude's Discretion
- File names of the retirement record, the Phase 67 edits file and the new profile (if a new file is chosen).
- Wave split and plan count, within the D67-01..03 order: seam + pre-registration first; checkpoint 1; profile build;
  checkpoint 2; constants/schema/stop re-pin; regen; output checkpoint; phase-end targeted compare vs BASE65 (as D66-06).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope and rulings
- `CLAUDE.md` -- § Threat models, § Environment invariants, § Scope.
- `.planning/v6.6-MILESTONE-START-RULINGS.md` -- Q4, Q7 (:96, option text), Q12 (DOUT-01 widened), supersession note (:145).
- `.planning/EMS-2.0.3-REPIN-RULING.md` -- E1-E5 (verify first; consumption rules for the 21 decisions).
- `.planning/milestones/v6.4-REQUIREMENTS.md` -- EVER-01 (the recorded three verify PASS).
- `.planning/REQUIREMENTS.md` -- DPIN-01, DPIN-02, DOUT-01.
- `.planning/v6.6-DISPATCH-RULE.md` -- Phase 67 appends its own seam section by ruling before its first plan (D65-07).
- `.planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-CONTEXT.md` -- D66-01 (ruled-reds record), D66-06 (phase-end compare), and 66-RULINGS-CHECKPOINT.md R66-D13.

### The split being retired
- `docs/ems_v2/ems_v2_pin_split_record.md`; `.planning/phases/63-*/63-CONTEXT.md` D63-01 (:33-50); `.planning/milestones/v6.5-REQUIREMENTS.md` (:92-94, :143).

### Code and pins
- `src/hayes_verify/run_service_request.py` (:64-69, :93-99, :184, :211-224); `schemas/run_service_request.schema.json` (:25-53); `schemas/run_service_manifest.schema.json` (:64, :76, :106); `src/hayes_verify/run_service_chain.py` (:356-372); `src/hayes_verify/run_service_entry.py` (:589, :887).
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (ems_pin :243-245); digest `347364b8...` = `APPROVED_PROFILE_DIGEST`.
- `tests/test_run_service_pins.py` (:35-42, the 45 pinned src files at OPENING_COMMIT ba327723).
- `tests/test_ems_v2_output_regen.py`; `.planning/phases/64-*/64-WOUT-EDITS.json`, `64-WOUT-RULINGS.md`.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- The 2.0.3 triple already exists as `APPLICABILITY_*` constants and in `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, `docs/ems_v2/ems_v2_run_records_2_0_3.json`, `docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` and the vendored authority copy.
- The regen harness (28 producers, ~48 inline sites in 12 modules, site-identity edits, `ADMISSION_CHAIN`).
- Phase 66's ruled-reds record and CHECK66 dispatch check pattern; Phase 64's WOUT checkpoint shape.

### Established Patterns
- The run service never reads the profile file: it compares `APPROVED_PROFILE_DIGEST`; two tests tie the constant to the file (canonical `document_sha256` and raw sha256 plus ruling-record sha b8aeaaa9).
- Tests that assert the old pin: test_run_service_request (:94-99, :178-212, :661-675, :889-909), test_run_service_authorization (:92-97, :461-498), test_run_service_chain (:209-213, :340, :391), test_run_service_entry_sources (:381-554), test_run_service_applicability_pin (:41-47, :159-175, :228-233, :338-340; asserts APPLICABILITY != CONFIRMED).

### Integration Points
- `347364b8` also appears in the manifest schema, `scripts/preflight.ps1:39`, 3 phase26 demo1a goldens and several demo1a/demo3 docs.
- W01's `bindings.ems_pin` comes from `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` (sha-pinned) via byte-pinned `demo3_fixture_run.py:491`.

</code_context>

<specifics>
## Specific Ideas

- Rehearse in the real tree or in memory, not a scratch clone (Phase 66 lesson); rehearse answered checkpoint forms in memory before asking (Phase 39 lesson).
- Pre-register the regenerated set and every moved pin before dispatch; grep `64-WOUT-EDITS.json`, the crash-matrix name lists and the output_regen byte pins before planning any test edit.

</specifics>

<deferred>
## Deferred Ideas

- Phase 66 code-review debt WR66-01..11 and IN66-01..03 (R66-E8) and the full governed six-shard suite stay at Phase 69.
- The fetch command (Phase 68) and the run package / owner approval / go-no-go (Phase 69) are out of scope here.

</deferred>

---

*Phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs*
*Context gathered: 2026-11-28*
