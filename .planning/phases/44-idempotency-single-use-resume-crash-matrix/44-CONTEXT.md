# Phase 44: Idempotency, Single Use, Resume & Crash Matrix - Context

**Gathered:** 2026-10-24
**Status:** Ready for planning

<domain>
## Phase Boundary

This phase makes retrying, repeating or interrupting a run unable to create a second consumption or an
accepted run with no outcome (IDEM-01..06). The phase delivers five things:
- a test of the existing request identity (D41-01): every bound field changes it, time does not, and a
  planted volatile field fails;
- a duplicate path that returns the existing run's record and leaves the store byte-identical;
- a write-once consumption ledger keyed by authorization id, read back as the `consumed_ids` set;
- implicit resume of a run that has not consumed, which re-verifies every manifest binding;
- a table-driven crash matrix over every write boundary, asserting the residue and the next
  invocation's action, with a completeness test.

The ROADMAP routes these decisions to this phase: the request identity model, the consumption
boundary, the crash-point set and the resume rules.

**The identity model was not asked again.** D41-01/02 already fix it: the sha256 of
`canonical_text(identity_of(request))` over six members, including `run_authorization_id`
(`src/hayes_verify/run_service_request.py:277-305`), and `run_id = "SVC-" + digest`. The developer was
shown this as carried forward before the area selection. Phase 44 tests it (IDEM-01, SC1) and does not
change it. Because the authorization id is a member, a further attempt under a new authorization is a
new request with a new identity (IDEM-04).

The following are not part of this phase:
- **Phase 45:** the live entry, retained responses, the real fetch seam and the closing six-shard
  re-measurement.
- **Phase 46:** the closing gate.

Under CLAUDE.md § Scope, everything is fixture-only. Every store lives under a test temporary
directory, and nothing runs against a live target.

</domain>

<decisions>
## Implementation Decisions

On 2026-10-24 the developer selected D44-01..D44-19 at the orchestrator's own AskUserQuestion in the
main session. Each question was its own call. The verbatim selections and every option offered are in
`44-DISCUSSION-LOG.md`. No subagent sat between any question and its answer.

The rationale text below paraphrases each option as it was offered; none of it is the developer's own
words. "(Recommended)" marks the orchestrator's recommendation, and selecting it is the developer's
ruling. Every selection in this phase was the recommended option. No free-text notes were given.

### Consumption boundary
- **D44-01 Consumption is a write-once ledger record keyed by authorization id.**
  - The file is `<store_root>/consumed/<authorization_id>.json`. It is published by the existing
    D42-06 exclusive `os.link` publish, so a second consumption of the same id fails with
    `STORE_RECORD_EXISTS` whichever `run_id` attempts it.
  - At-most-once (IDEM-03) is therefore enforced by the filesystem name and must be shown by a named
    test, not argued from the identity and scope checks.
  - The CONSUMED event stays as the lifecycle step (D41-09). This supersedes D43-03's "consumption is a
    CONSUMED event only".
  - It adds one directory to the D42-05 layout. The store's docstring layout list and its link-free
    component walk (CR42-01) must cover `consumed/`.
- **D44-02 The ledger record is written first and is the consumption boundary.**
  - The order is ledger record, then CONSUMED event.
  - A crash between the two leaves a ledger record with no event. The next invocation treats the
    authorization as spent and never re-runs it (D44-13).
  - The design accepts that a crash can lose a run and refuses any path that double-spends.
- **D44-03 The store reads its own ledger.**
  - A new store function (name at planner discretion, e.g. `read_consumed_ids`) builds the
    `frozenset` from `consumed/` file names. Each record's content is checked against its name.
  - A malformed or mismatched ledger file is refused with its own store code and is never skipped.
  - The entry, and so the `-m` command, calls it in place of the `frozenset()` it passes today
    (`src/hayes_verify/run_service_entry.py:1007`).
  - `run()` keeps its `consumed_ids` argument (D41-08, D43-03), so fixture tests still inject the set.
    The `run()` signature does not change.
- **D44-04 The ledger record is a minimal closed record.**
  - Its fields are `record_kind` `RUN_SERVICE_CONSUMPTION_RECORD`, `schema_version`,
    `authorization_id`, `run_id`, `manifest_sha256` and an injected `consumed_at_utc`.
  - It has one new closed schema under D41-14, at `schemas/run_service_consumption_record.schema.json`
    or the planner's equivalent name.
  - The authorization body is never stored, as with D42-20.
  - Records are not chained to one another; the exclusive name per id is the enforcement.

### Duplicate handling
- **D44-05 The duplicate check runs before request evaluation.**
  - As soon as a request passes stage 1 (shape, `check_request`), its `run_id` is computed. If
    `runs/<run_id>/` exists, the duplicate path is taken: no journal entry, no evaluation, no write.
  - This holds even when the authorization has since expired or is now in the ledger. Otherwise
    `submit_request` (`run_service_store.py:696`) would journal the duplicate, which is a new record
    and so forbidden by IDEM-02.
  - A request that fails stage 1 has no identity and is refused and journaled as today (D42-19/20).
  - When the existing run is unsealed, the duplicate check hands over to resume (D44-09) or recovery
    (D44-13/14).
- **D44-06 A duplicate ignores the supplied authorization.**
  - Identity is the request alone (D41-01). The run already exists, so the duplicate path returns the
    existing record without reading the supplied authorization.
  - The `-m` command still requires `--authorization`, which this path does not use.
  - Resume is different: it re-reads and re-verifies the authorization (D44-10/11).
- **D44-07 A duplicate of a sealed run gives the same answer under a new submission token.**
  - The envelope carries the existing `run_id`, `terminal_state`, `terminal_record_sha256` and
    `package_sha256`, read from the sealed files.
  - `submission` takes a new token, `RUN_EXISTS` or the planner's equivalent without a success-shaped
    word (`demo1a_contracts.py:303`).
  - The exit code is the original outcome's: 0, 30 or 31 (D43-17).
- **D44-08 The duplicate path verifies the stored run, read-only, before returning.**
  - It runs `verify_chain` over the manifest and events, and checks that the final event cites the
    terminal record's sha256 and the terminal record cites the package's.
  - If anything is not intact, it returns `STORE_LOG_NOT_INTACT` with exit 33 and writes nothing.
  - The SC2 byte-identical-store test covers both the intact and the not-intact outcome.

### Resume rules
- **D44-09 Resume is implicit on resubmission.**
  - Running the same command with the same request continues an unsealed run that has no ledger
    record. There is no new flag and no separate entry point.
  - "What the next invocation does" (IDEM-06) is therefore the ordinary command, and the crash
    matrix has a single next-invocation column.
- **D44-10 Drift at resume seals BLOCKED.**
  - Resume re-verifies every binding the manifest holds (D42-18, D43-02): the request digest and the
    request record sha256, the authorization record sha256, the profile digest, the EMS triple, the 21
    control ids, the target and commit, the Hayes code commit, and the fixture corpus digest.
  - The first difference seals the run BLOCKED under a new SVC code (`SVC_RESUME_INPUT_CHANGED` or the
    planner's equivalent), with the differing binding as its `cause_code`. Nothing is consumed.
  - BLOCKED is final (Q10). Trying again needs a new authorization, and so a new identity.
  - SC4's planted drift control changes one input and shows the seal.
- **D44-11 Resume re-checks the authorization at the resume-time `now` and the current ledger.**
  - A closed window, or an id now present in the ledger, seals the run BLOCKED with the existing
    expired or already-consumed code. Nothing is consumed.
  - This keeps IDEM-03's rule that an expired authorization cannot start a run, because consumption
    has not happened yet.
- **D44-12 Any pre-consumption state is resumable.**
  - A crash inside `submit_request` can leave a manifest with zero, one or two of RECEIVED, VALIDATED
    and AUTHORIZED. Resume reads the log, re-verifies the chain, and appends whichever of the three
    are missing before carrying on.
  - A manifest with no events is resumable too.
  - Every crash point before the ledger record therefore has one next action, continue, and the
    matrix asserts it row by row.

### Crash matrix and recovery
- **D44-13 After consumption, the next invocation seals FAILED and does not re-run.**
  - A run that has a ledger record but no terminal record is sealed FAILED under a new SVC code
    (`SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` or the planner's equivalent). `stopped_at` is the last
    entered state (D43-11).
  - If the crash landed between the ledger record and the CONSUMED event, CONSUMED is appended first
    so the fold stays legal (FAILED only after CONSUMED, D41-10).
  - Nothing is acquired or evaluated again, and the authorization stays spent (Q10).
  - IDEM-05's "resume after consumption is refused" is this seal; SC4's after-consumption leg asserts
    it.
  - This closes T-43-12 (a store refusal mid-run left the run unsealed) on the next invocation.
- **D44-14 A late crash finishes from what is durable.**
  - If `terminal.json` exists without its final event, the final event that cites it is appended. A
    record is never rewritten (D42-06), so it cannot be re-sealed.
  - If `package.json` exists without a terminal record, the package is re-verified by rebuilding it
    from the manifest-bound inputs, as `replay` does (D43-05). If the bytes match, the run is sealed
    SEALED from that package; otherwise it is sealed FAILED with the D44-13 interrupted code.
  - No second package is ever written, and no run ends FAILED beside a valid package.
- **D44-15 The crash set is both sides of every publish.**
  - Every exclusive publish on the run path gets two rows: just before the `os.link`, when only a temp
    file exists, and just after it.
  - The publishes are the manifest, RECEIVED, VALIDATED, AUTHORIZED, the ledger record, CONSUMED,
    ACQUIRING, EVALUATING, the package, the terminal record and the final event, about 22 rows. The
    planner derives the exact list from source.
  - The completeness test counts the publishes in a clean run through a counting store seam and
    requires one row per side per publish. Dropping a row, or adding a publish without a row, fails it
    (SC5).
  - A stray `.record-*.tmp` is residue the next invocation ignores and never deletes. The store's only
    removal stays `_remove_temporary` of its own temp name (R42-01).
  - Each row asserts the on-disk residue and the next invocation's action. No row may yield a second
    consumption or an accepted run without a terminal outcome.
- **D44-16 Crashes are in-process, and acquisition goes through a counting seam.**
  - The crash is a test-only `BaseException` subclass raised at boundary N from the store's publish
    seam. Neither the Phase 43 `except Exception` (`run_service_entry.py:789`) nor any store handler
    catches it.
  - It is injected the way existing tests rebind seams: looked up through `globals()` at call time
    and rebound with `monkeypatch.setattr`, never `with ... as monkeypatch:`.
  - SC5's "counting fixture transport" is, in this phase, a counting stand-in at the acquisition seam
    (`demo3_fixture_run.build_document`, called at `run_service_entry.py:734`). Every row asserts its
    call count across the crash and the next invocation: at most one acquisition in total, and zero
    once the run is consumed.
  - Phase 45 places the real fetch seam behind the same counter.

### Pinned tests, modules and exit codes
- **D44-17 Exactly three pinned Phase 43 assertions may be superseded.**
  - `tests/test_run_service_entry.py:645-646` in `test_a_second_seal_is_refused` (`:609`).
  - `tests/test_run_service_entry.py:1073-1074` in `test_the_pre_run_applicability_check_is_load_bearing`
    (`:1034`).
  - `tests/test_run_service_command.py::test_the_command_passes_an_empty_consumed_set` (`:717`,
    asserting at `:752`). It is replaced by a test that the command reads the ledger (D44-03).
  - The first two are re-pointed to assert the duplicate path: the new submission token, the original
    exit code and a byte-identical store. Edits are additive where possible, and each plan cites this
    ruling.
  - The T-43-12/52 tests stay byte-unchanged, because they assert only what happens within a single
    invocation: `test_an_exception_before_consumption_is_not_caught` (`:1096`),
    `test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33` (`:1131`) and
    `test_a_store_refusal_while_sealing_reaches_exit_33` (`:1155`).
  - The orchestrator found these three sites by grep. Any other pinned assertion a plan finds it must
    edit is a new developer stop.
- **D44-18 One new pure module, `src/hayes_verify/run_service_recovery.py`.**
  - It holds a total decision table: given what is on disk (manifest, events, ledger record, package,
    terminal record), return the next action. The actions include duplicate, resume, seal FAILED
    interrupted and finish the seal. A totality test covers every state.
  - Its exact import closure is the planner's to propose and pin, with a planted impure module as the
    negative control (the D43-15 pattern).
  - The ledger record builder and checker go in `run_service_chain`, the ledger publish and read in
    `run_service_store`, and `run_service_entry` wires them together.
  - The tripwire goes 58 → 59 (`tests/test_demo1a_profile_boundaries.py:1148`) in the module's
    commit, following D42-09, D43-15 and P41-01. The commit adds the module name to
    `new_since_phase_23`, leaves `outside - new_since_phase_23 == 35` unchanged, and adds one docstring
    paragraph citing this ruling.
  - The module falls under the `run_service_*` network sweep and the clock-read gate, and the
    entry-closure env-read gate must still hold.
- **D44-19 The D43-17 exit-code table does not change.**
  - A drift BLOCKED seal exits 30, an interrupted FAILED seal 31, a finished seal its own state's
    code, a duplicate its original outcome's code, and a malformed or mismatched ledger file is a store
    refusal at 33.
  - The new SVC codes join D43-12's closed code-to-state table, and its completeness test covers them.
  - The table-disjointness test is unchanged.

### Claude's Discretion
- Exact names of the new SVC codes, the store's ledger-read and ledger-refusal codes, the submission
  token and the recovery actions. They must be UPPER_SNAKE, spell no `CONTROL_OUTCOMES` token
  (D41-09) and no success-shaped word, and pass every `tests/test_demo0_*.py`.
- Field names and the `$id` of the consumption-record schema within D44-04, closed under D41-14.
- How the recovery table encodes on-disk state, provided it is pure and total.
- Plan count and waves. The precedent is strictly sequential waves, because every plan edits the
  shard manifest and the estimates file and only one pytest process runs at a time.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v6.0-MILESTONE-START-RULINGS.md`:
  - Q3: idempotency, single use and retry are in scope;
  - Q10: BLOCKED and FAILED are both final;
  - Q11: the crash matrix is in scope;
  - Q12: forks are ruled in their phase.
- `.planning/REQUIREMENTS.md` — IDEM-01..IDEM-06 (`:98-112`).
- `.planning/ROADMAP.md` § Phase 44 — five success criteria.
- `CLAUDE.md`:
  - the threat-model rule: every `mitigate` row names its enforcing check;
  - the interpreter binding;
  - the protected worktree;
  - § Scope.
- `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-CONTEXT.md`:
  - D41-01/02: identity and run_id;
  - D41-07: the injected clock;
  - D41-08: the consumed set as an argument;
  - D41-09..11: states, the BLOCKED/FAILED split and the fold;
  - D41-14: closed schemas.
- `.planning/phases/42-run-store-persistent-lifecycle/42-CONTEXT.md`:
  - D42-05/06: layout and exclusive publish;
  - D42-09: the tripwire;
  - D42-14..20: final events, acceptance, manifest bindings and the journal.
- `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-VERIFICATION.md` and
  `42-RULINGS-REVIEW-6.md` — the store's AST gate rules (a)-(g). The ledger publish must stay inside
  them.
- `.planning/phases/43-terminal-records-the-run-entry/43-CONTEXT.md`:
  - D43-03: superseded in part by D44-01;
  - D43-05: replay;
  - D43-10..12: the input checks, `stopped_at`, and the code-to-state table;
  - D43-15: modules;
  - D43-17: exit table.
- `.planning/phases/43-terminal-records-the-run-entry/43-VERIFICATION.md:63-64, :147-154` —
  T-43-12 and T-43-52, deferred to this phase. In Phase 44's threat model each becomes a row whose
  enforcing check is a named crash-matrix test.

### Code to change or pattern from
- `src/hayes_verify/run_service_entry.py`:
  - `run()` (`:636`);
  - the CONSUMED append (`:716`);
  - `build_document` (`:734`);
  - `except Exception` (`:789`);
  - `replay` (`:828`);
  - `main()` and its `frozenset()` (`:969`, `:1007`).
- `src/hayes_verify/run_service_store.py`:
  - the layout docstring (`:7-14`);
  - `_publish_exclusive` (`:383`);
  - `_records_in` and `_is_record_name` (`:424-449`): confirm that temp names are ignored;
  - `append_event` (`:571`);
  - `read_run` (`:614`);
  - `read_sealed_files` (`:677`);
  - `submit_request` (`:696`).
- `src/hayes_verify/run_service_request.py`:
  - `REQUEST_FIELDS` (`:39`);
  - `identity_of`, `request_digest` and `run_id_for` (`:277-305`);
  - `evaluate_request`.
- `src/hayes_verify/run_service_chain.py` — `manifest_for`, `verify_chain`, `current_state` and
  `record_bytes`.
- `src/hayes_verify/run_service_terminal.py` — the SVC code-to-state table that D44-19 extends.

### Gates, tests and tripwires
- `tests/test_run_service_entry.py` — `:609`, `:1034`, `:1096`, `:1131` and `:1155` (D44-17).
- `tests/test_run_service_command.py:717` (D44-17).
- `tests/test_run_service_store_gates.py` — the no-delete and no-overwrite rules the ledger publish
  must satisfy.
- `tests/test_run_service_gates.py` — the `run_service_*` network sweep and the purity pattern.
- `tests/test_demo1a_profile_boundaries.py:1148` — the tripwire, now `== 58`.
- `tests/test_run_service_pins.py` — the D41-15 pin set must stay byte-unchanged.
- `tests/test_demo1b_run.py:292` — exit-code disjointness, unchanged.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `run_service_request.run_id_for` already gives the duplicate key, and `check_request` is the
  stage-1 gate that must pass first.
- `run_service_store._publish_exclusive` already gives write-once semantics: `os.link` refuses an
  existing name with `STORE_RECORD_EXISTS`.
- `run_service_entry.replay` already rebuilds a package from the manifest-bound inputs, which D44-14
  reuses.
- `run_service_chain.verify_chain` and `current_state` give the duplicate verification (D44-08) and
  `stopped_at` (D44-13).

### Established Patterns
- First-match ordered refusal chains whose codes equal their names. Each code has exactly one
  load-bearing leg, disarmed in memory and never on disk (`test_<rule>_is_load_bearing`).
- Seams are looked up through `globals()["_name"]` at call time so tests can rebind them.
- Every instant and commit is injected. Nothing comes from the clock, cwd, `__file__` or git HEAD.
- A pure/impure split with an exact pinned closure on the pure side, plus a ruled tripwire bump per
  module.

### Integration Points
- The duplicate and recovery check slots into `run()` between stage 1 and the `submit_request`
  call. The pre-run applicability refusal (`:658`) currently runs first, and the planner must place
  the duplicate check so that a duplicate writes nothing and journals nothing.
- The ledger publish slots in immediately before the CONSUMED append (`:716`).
- Phase 45 puts the real fetch seam behind the D44-16 counter and adds retained-response digests to
  the manifest; resume (D44-10) must re-verify them once they exist.

### Traps (avoid)
- Tests must not spell the fragments `CONSUMPTION`+`.json`, `AUDIT`+`.md` or `demo1b-`+`riskmvp-`.
  The new record kind `RUN_SERVICE_CONSUMPTION_RECORD` and any `consumed/*.json` path must be checked
  against the v4.1 consumption-record sweeps before committing. If a name trips a sweep, renaming it
  is planner discretion. Editing the sweep is a developer stop.
- Never write `with ... as monkeypatch:` (Phase 37 shard-2 sweep).
- Use only `run_service_*` module names. Run every `tests/test_demo0_*.py` after adding
  `run_service_recovery.py`, since a new src module can reclassify a discovery component.
- `.gitignore` is a pinned population path. Do not edit it.
- No test may write under the real `evidence/`, `generated/` or `.planning/`.
- CLAUDE.md and `tests/demo3_run_request_draft.py` carry the developer's uncommitted working-tree
  edits. They are not Phase 44's to commit or revert.
- STATE.md and the tracking files are written by hand; the guard denies the `state.*` helpers.

</code_context>

<specifics>
## Specific Ideas

- The roadmap's planted controls map to these decisions:
  - SC1: a planted volatile field in the identity (D41-01, tested here);
  - SC2: a byte-identical store across a duplicate (D44-05..08);
  - SC3: second consumption, expired and consumed authorizations, blocked-before-consumption and the
    FAILED-then-new-request leg (D44-01/02, D44-11, IDEM-04);
  - SC4: a planted drift (D44-10) and resume after consumption (D44-13);
  - SC5: the crash matrix and its completeness control (D44-15/16).
- A counting store seam drives both the crash injection and the completeness count (D44-15/16).

</specifics>

<deferred>
## Deferred Ideas

- **Concurrent invocations on one store** were not discussed. The exclusive ledger name gives a single
  winner, but no concurrency test is in scope.
- **An explicit `--resume` flag**, a **chained ledger**, **a recovery exit code** and **refusing a
  duplicate on an authorization mismatch** were each offered and not selected.

</deferred>

---

*Phase: 44-idempotency-single-use-resume-crash-matrix*
*Context gathered: 2026-10-24*
