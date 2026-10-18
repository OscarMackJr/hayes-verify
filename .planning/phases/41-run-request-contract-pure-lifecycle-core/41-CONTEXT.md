# Phase 41: Run Request Contract & Pure Lifecycle Core - Context

**Gathered:** 2026-10-17
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 41 makes a run request accepted or refused on its own terms before any side effect (SVC-01,
SVC-03, SVC-04, SVC-05, LIFE-01). It delivers three things:
- the closed request schema, where each missing or empty field is refused with its own reason code;
- the profile and control-set check against the approved 21-control profile;
- the run-authorization check, with five distinct refusal codes.

EMS applicability authority is kept apart from run authorization. The lifecycle's states and legal
transitions exist as a pure, total table. Nothing in this phase touches disk, network or certified
code.

Fixed before this discussion and not re-opened:
- **Fixture-only.** No run, no network, no credential, no push. CLAUDE.md § Scope governs v6.0
  unamended (start ruling Q2).
- **Unedited files.** `pyproject.toml`, `.gitignore` and any `conftest.py` are not edited, and no
  dependency is added.
- **BLOCKED and FAILED are both final, and resume is allowed only before consumption** (Q10).
- **The five bound request fields** are fixed by SVC-01: target repository, 40-hex commit SHA, profile
  digest, EMS authority pin and run authorization id.
- **"Authority" has two separate meanings** (REQUIREMENTS.md:28-30). Run authorization is the
  permission to run. EMS authority is the pinned applicability source. Neither stands in for the
  other.
- **Pinned edits are developer stops.** An edit to any existing pinned assertion or certified file is
  a named developer stop (Q12). The one such edit ruled here is D41-13.

Out of scope: any write to disk by service code, meaning the run store, manifest, event log and
rejected-request journal (Phase 42). Also out of scope: terminal records, the `-m` entry and
per-control accounting (Phase 43); the real consumption ledger, idempotent replay, resume and the
crash matrix (Phase 44); and anything touching the transport (Phase 45).
</domain>

<decisions>
## Implementation Decisions

The developer selected D41-01..D41-15 at the orchestrator's own AskUserQuestion in the main session on
2026-10-17. Each question was its own call. The verbatim selections and every option offered are in
`41-DISCUSSION-LOG.md`, and no subagent sat between any question and its answer. Rationale text below
paraphrases the option as offered; it is not the developer's words. An option marked "(Recommended)"
was the orchestrator's recommendation, and selecting it is the developer's ruling. Every selection in
this phase was the recommended option.

### Request identity and fields
- **D41-01 Identity is a digest only.** The request identity is the full sha256 of the canonical JSON
  of one declared tuple of decision inputs: the five bound fields plus the requested profile digest and
  control list (D41-04). The tuple holds no volatile field, such as a timestamp or submission time.
  - There is no caller-supplied request key and no `IDEMPOTENCY_KEY_CONFLICT` code.
  - Canonical JSON follows the repository's existing form: `json.dumps(indent=2, sort_keys=True)+"\n"`,
    as `serialize_record` in `aa4_run_record_sink.py:101` does. The planner confirms the exact form from
    source, and re-implements it in the request module rather than importing it (D41-13).
  - Phase 44 (IDEM-01) tests this identity. Phase 41 defines the tuple and the digest function.
- **D41-02 The run_id carries the full digest, never truncated.** The run_id embeds the full 64-hex
  request digest (research's form was `"SVC-" + digest`; the exact prefix is planner discretion). No
  truncated or display form exists, so no collision argument is needed.
- **D41-03 The EMS authority pin is the full triple.** It is a closed object with three sub-fields:
  - `ems_commit`: 40-hex;
  - `authority_path`: const `registry/archive_assessment_applicability_authority.json`;
  - `authority_blob`: 40-hex git blob.

  This mirrors `applicability_basis` in `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json:2-7`. The
  confirmed values are `62a8955dc28d9458cd1167fad314926e057c31fc`
  (`demo1a_applicability_resolution.CONFIRMED_EMS_PIN`) and `26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`
  (`fixture_package_launcher.BOUND_AUTHORITY_BLOB`). Each sub-field that is missing or empty has its own
  reason code, and a triple that differs from the confirmed one is refused.
- **D41-04 The request carries a profile digest and an explicit control list.**
  - `profile_digest` must equal the `document_sha256` of the approved profile, `347364b8…7a679d74`
    (`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`).
  - The control list must equal the 21 approved ids exactly, with no extra, missing or duplicate id.
  - These are two distinct codes: a digest mismatch and a control-set mismatch (SC2). Class names are
    not part of the request.
  - The 21 ids are injected into the pure check and tested equal to
    `demo3_control_collectors.CONTROL_BINDINGS`; the pure module does not import that module.

### Run authorization
- **D41-05 The run authorization is a new closed record shaped like aa4's.** A new schema,
  `schemas/run_service_authorization.schema.json`, is patterned on `schemas/aa4_one_run_authorization.json`.
  - It has its own `record_kind`, never `AUTHORIZATION_OF_RECORD`; that kind trips discovery spec item
    14 in `demo0_component_discovery.py:378-392`.
  - Fields: `authorization_id` with a pattern, `window_start_utc`, `window_end_utc`, and a closed scope
    object {target repository, commit SHA, profile digest}.
  - "Out of scope" means the scope object differs from the request.
  - The request carries only the authorization id. The check reads the authorization record as an
    argument, and a record whose id differs from the request's is refused.
- **D41-06 Refusals use a first-match ordered chain.** Each refusal yields exactly one code from an
  ordered `(CODE, predicate)` chain, the `demo3_fixture_run._ASSEMBLY_CHECKS` / `_refuse_unless`
  pattern. Codes equal their names and the code tuple derives from the chain.
  - The stage order is fixed: request schema, then profile and control set, then authorization.
  - Each code has exactly one load-bearing leg, tested in the style of
    `test_every_refusal_code_has_exactly_one_load_bearing_leg`.
  - It is not the all-applicable style of aa4 `evaluate_run_authorization`.
- **D41-07 The clock is injected, and a bad window is MALFORMED.** The check takes `now` as one UTC
  string argument and never reads a clock.
  - A missing or unparseable window is MALFORMED, a schema-level code, never treated as valid.
  - `now < window_start` or `now >= window_end` is EXPIRED. One code covers both "not yet valid" and
    "past", so authorization keeps exactly five codes: absent, malformed, expired, out of scope and
    already consumed.
- **D41-08 The ledger input is a set of consumed ids.** "Already consumed" is decided from a
  `frozenset[str]` of consumed `authorization_id` values passed in as an argument. Phase 41 takes no
  position on the consumption boundary or on how Phase 44 reads the set from disk (fork D10 stays with
  Phase 44).

### Lifecycle
- **D41-09 Consumption is an explicit state.**
  - States: RECEIVED → VALIDATED → AUTHORIZED → CONSUMED → ACQUIRING → EVALUATING → SEALED, plus the
    finals BLOCKED and FAILED.
  - The table uses SEALED, not COMPLETED, because COMPLETE is in `SUCCESS_SHAPED_WORDS`
    (`demo1a_contracts.py:303`).
  - No state or code may spell a `CONTROL_OUTCOMES` token (PASS, FAIL, UNSUPPORTED,
    HUMAN_REVIEW_REQUIRED, AUTHORITY_GAP, NOT_APPLICABLE), or
    `test_the_outside_glob_routing_exemptions_are_the_measured_set` goes red. BLOCKED and FAILED are
    permitted.
- **D41-10 BLOCKED and FAILED split at consumption.**
  - BLOCKED is legal only from RECEIVED, VALIDATED or AUTHORIZED.
  - FAILED is legal only from CONSUMED, ACQUIRING or EVALUATING.
  - The table thereby encodes that a blocked run spent nothing and a failed run spent its authorization
    (Q10, IDEM-03/04). The totality test refuses BLOCKED after consumption and FAILED before it.
- **D41-11 State is a fold over an event sequence.** A pure function takes an ordered tuple of
  transitions, starts at RECEIVED and applies the table step by step. Any illegal step makes the whole
  derivation refuse. No status field exists anywhere. Phase 42's hash-chained log feeds this fold.
- **D41-12 Transitions are named by their target state.**
  - The table is keyed `(from_state, to_state) → legal/illegal`, where the "event" is "enter
    <state>".
  - Totality covers every ordered pair of states, self-pairs and pairs out of a final included. Each
    pair is classified, and the test fails on an unclassified pair or an accepted illegal one.
  - Phase 42 rules the event-log record names and maps each to exactly one target state. Phase 41 does
    not rule event names.

### Modules, tripwire, pins and schemas
- **D41-13 Two new src modules.**
  - `src/hayes_verify/run_service_lifecycle.py`: the table and the fold. Its import closure is
    exactly `{__future__, typing}` under `assert_pure` (`tests/test_aa4_launcher_purity.py:144`).
  - `src/hayes_verify/run_service_request.py`: the request, profile and authorization checks plus the
    identity digest. Its closure allowlist is `{__future__, typing, json, hashlib, re, datetime}`, with
    no jsonschema, no first-party import that pulls one in, and no I/O. Its hand-coded checks are proven
    to agree with the two schemas (D41-14) by a test that runs `Draft202012Validator` on the same
    planted cases.
  - **Tripwire, ruled now.** In
    `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`:
    - `len(outside)` goes 52 → 54;
    - `new_since_phase_23` gains exactly `run_service_lifecycle` and `run_service_request`
      (17 → 19 names);
    - `outside - new == 35` is unchanged;
    - a docstring paragraph cites this ruling (the Phase 37 pattern, `:1095-1098`).

    Any other module name, or any other existing pinned assertion the planner finds it must edit, is a
    new developer stop and is not decided by the planner or an executor.
- **D41-14 Phase 41 writes only two schemas.** They are
  `schemas/run_service_request.schema.json` and `schemas/run_service_authorization.schema.json`, both
  Draft 2020-12 with `$id` `https://hayes-verify.local/schemas/<name>.schema.json`.
  - Both must be closed under `tests/demo3_schema_checks.py`: `open_object_problems` and
    `unconstrained_string_pointers`.
  - No `$id` contains "result" or "evidence" (discovery item 11), and there are no top-level
    `result_states`/`evaluation_states` keys (item 12).
  - The manifest, event and terminal schemas wait for Phases 42-43.
- **D41-15 SVC-05 pins are a blob map at the v6.0 opening commit.** A new named test enumerates the
  pinned set by glob:
  - `src/hayes_verify/aa4_*.py`, `demo1a_*.py`, `demo1b_*.py`, `demo2_*.py` and `demo3_*.py`;
  - `schemas/aa4_sealed_run_record.schema.json`.

  The test compares each file's working-tree git blob with its blob at
  `ba327723bc234c68ba6e935f6d896cd445424098`, the first v6.0 commit (start rulings Q1-Q8). It has two
  more legs:
  - a completeness leg fails when the glob set differs from the set at that commit (file added or
    removed);
  - a planted-drift leg runs in memory, so no tracked file is edited on disk (see the memory note on
    classifier-denied disarm legs).

  It keeps no literal hash list. As measured on 2026-10-17, `git diff --stat ba327723bc HEAD` over
  that set is empty.

(Sixteen questions yield fifteen decisions. D41-13 holds two questions, the module split and the
tripwire bump. The log lists all sixteen.)

### Gates required by SC5, each created by a task in the same plan as its module
- A purity gate per new module (D41-13 closures), with a planted impure module as the negative
  control, in the style of `tests/test_portfolio_purity.py:39-72`: helpers imported not copied, plus
  an exact-set `tops == {...}`.
- A network-import gate covering `run_service_*`, because `tests/test_demo2_layer_confinement.py` only
  globs `demo2_*`/`demo3_*`. It uses `network_reach_problems` and `FORBIDDEN_TOPS`, with a planted
  violation.
- The D41-15 pin test.

Each gate must fail on a planted violation.

### Claude's Discretion
The developer was offered "I'm ready for context" with these items named as discretion, and selected
it. They remain bounded by the rulings above.
- **Reason-code prefix and exact names.** Use UPPER_SNAKE `Final[str]` constants equal to their names.
  The research suggested an `SVC_` prefix. Do not reuse aa4's `ORCH_` codes.
- **How the planted "EMS authority supplied in place of a run authorization" case (SC3) is refused.**
  It may be a shape mismatch under the closed authorization schema (MALFORMED), or a dedicated code. If
  a dedicated code is added, the "five distinct codes" of SC3 must still hold as five for the five
  named defects. The planner states which and why.
- **The target repository field form** (URL vs owner/name), consistent with the Phase 38 request's
  `target_proposal`.
- Whether the pure functions return a small result object or a code-or-None.
- Test file names and how tests divide into files. Every new test file goes into a shard in
  `tests/suite_shards.json` with an estimate in `tests/suite_estimates.json`.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v6.0-MILESTONE-START-RULINGS.md` — Q1-Q14. Q10 makes both finals final; Q12 routes forks
  to phases.
- `.planning/REQUIREMENTS.md` — SVC-01, SVC-03, SVC-04, SVC-05, LIFE-01, and the two meanings of
  "authority" at :28-30.
- `.planning/ROADMAP.md` § Phase 41 — five success criteria.
- `CLAUDE.md` — threat-model rule (every `mitigate` row names its enforcing check), interpreter
  binding, protected worktree, § Scope.

### Research (design input only, not binding)
- `.planning/research/v6.0/ARCHITECTURE.md`, `FEATURES.md`, `PITFALLS.md`, `SUMMARY.md`. Pitfall 10
  (per-field absent/None/""/wrong-type/bool-as-int tests derived from schema properties) and Pitfall 7
  apply. Where research conflicts with D41-xx, D41-xx wins.

### Existing contracts to pattern from (not to import into the pure modules)
- `schemas/aa4_one_run_authorization.json` — the authorization shape D41-05 patterns on.
- `src/hayes_verify/aa4_run_orchestration.py:822-940` — `evaluate_run_authorization` and the window
  comparison. Copy the pattern only.
- `src/hayes_verify/demo3_fixture_run.py:64-73, 501-506` — the first-match chain and `_refuse_unless`.
- `docs/demo3/RUN_AUTHORIZATION_REQUEST.json` with its `.schema.json` — the Phase 38 request shape
  (`target_proposal`, `profile_and_classes`).
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `src/hayes_verify/demo1a_contracts.py:524`
  (`document_sha256`), `docs/demo1a/DEMO_1A_CERTIFICATION.json:60-63` — the profile digest.
- `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json:2-7` — the EMS pin triple.

### Gates and tripwires
- `tests/test_aa4_launcher_purity.py:104,144` — `import_closure`, `assert_pure`.
- `tests/test_portfolio_purity.py:39-72` — reuse pattern.
- `tests/test_demo2_layer_confinement.py:39,65,79-81,103-135` — network sweep to extend or pattern.
- `tests/test_demo1a_profile_boundaries.py:1095-1124` — the tripwire of D41-13.
- `tests/demo3_schema_checks.py:107` — closedness helpers.
- `src/hayes_verify/demo0_component_discovery.py:325-338, 378-392` — discovery items 11 and 14.
- `tests/test_demo3_seam_isolation.py:201,266` — no src file may spell a tests-side `demo3_*` stem,
  import `tests`, or spell "TEST_ONLY_SEAM".
- `tests/test_suite_shard_partition.py:338`, `tests/test_suite_shard_six_tools.py:111,186` — new test
  files go into the manifest and the estimates file.
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `assert_pure` / `import_closure`: the purity analyser, applied to the new modules by import, not by
  copy.
- `network_reach_problems` / `FORBIDDEN_TOPS`: the network sweep.
- `open_object_problems` / `unconstrained_string_pointers`: schema closedness.
- `Draft202012Validator` (jsonschema, already a dependency): used in tests only, to prove the
  hand-coded checks agree with the schemas.

### Established Patterns
- UPPER_SNAKE `Final[str]` codes equal to their names, in ordered first-match chains, each with exactly
  one load-bearing leg.
- Schemas under `schemas/` are Draft 2020-12, with `additionalProperties:false`, required equal to
  properties, and every string constrained.
- Pinned-count tripwires get a ruled bump plus a docstring paragraph citing the ruling.
- Planted negative controls run in memory (the classifier has denied on-disk disarm edits).

### Integration Points
- Phase 42's event log feeds D41-11's fold through D41-12's target-state naming.
- Phase 44 supplies the real consumed-id set (D41-08) and tests the identity (D41-01).
- Phase 43's terminal record will cite the BLOCKED/FAILED split of D41-10.

### Traps found by the scout (avoid)
- **Module prefixes.** Do not use `demo1b_*`, `aa4_*`, `stream_*` or `portfolio_*` for a new module;
  each has an allowlist-equality or surface gate.
- **Discovery tokens.** No new src module may spell a Phase 15 discovery token (`applicability_state`,
  `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`). Run all
  `tests/test_demo0_*.py` after adding a module.
- **Fragments tests must not spell:** `CONSUMPTION`+`.json`, `AUDIT`+`.md`, `demo1b-`+`riskmvp-`
  (`tests/test_demo1b_consumption_record.py:670-690`).
- **Working-tree state.** At the time of discussion, CLAUDE.md and `tests/demo3_run_request_draft.py`
  carry uncommitted working-tree edits (the developer's pending checkpoint-entry removal and its
  re-pin). They are not Phase 41's to commit or revert.
</code_context>

<specifics>
## Specific Ideas

- The approved 21 ids: EMS-CTRL-009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 030,
  033, 039, 042, 052, 062, 075, 079 (`demo3_control_collectors.CONTROL_BINDINGS:46-68`).
- SC2's "no file is created" is proven by a test, e.g. a tmp-dir listing before and after, or a
  monkeypatched `open`. A test must not use `with ... as monkeypatch:`, because a v4.1 sweep refuses
  monkeypatch rebinding.
</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within phase scope. The forks routed to later phases remain theirs:
- event names (Phase 42);
- the run_id prefix in store paths (Phase 42);
- the terminal record fields and accounting vocabulary (Phase 43);
- the consumption boundary and the ledger read (Phase 44).
</deferred>

---

*Phase: 41-run-request-contract-pure-lifecycle-core*
*Context gathered: 2026-10-17*

## Planning-time rulings (appended 2026-10-17)

Selected by the developer at the orchestrator's own AskUserQuestion during /gsd-plan-phase 41, one
question per call; verbatim in `41-DISCUSSION-LOG.md` § Planning-time rulings. They extend, and do not
re-open, D41-01..D41-15.

- **P41-01 Tripwire in two steps.** 41-02 bumps `len(outside)` 52 -> 53 and adds
  `run_service_lifecycle.py` to `new_since_phase_23`; 41-03 bumps 53 -> 54 and adds
  `run_service_request.py`. `outside - new == 35` is untouched. The end state is D41-13's.
- **P41-02 Pin set gains `fixture_package_launcher.py`.** The D41-15 pin test pins the five globs and
  `schemas/aa4_sealed_run_record.schema.json` plus `src/hayes_verify/fixture_package_launcher.py`,
  named explicitly (45 files). The completeness leg covers the named file.
- **P41-03 Stage-3 unruled inputs.** An unparseable injected `now` is refused with a sixth,
  caller-error code `SVC_CLOCK_INSTANT_INVALID`, checked first in stage 3 and tested as not one of the
  five authorization defect codes. An authorization record whose id differs from the request's
  `run_authorization_id` is refused `SVC_AUTHORIZATION_ABSENT`.
