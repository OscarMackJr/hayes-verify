# Phase 43: Terminal Records & the Run Entry - Context

**Gathered:** 2026-10-20
**Status:** Ready for planning

<domain>
## Phase Boundary

This phase ends every accepted run in exactly one sealed terminal record and puts one `-m` command in
front of the run service (SVC-02, TERM-01..04). The phase delivers four things:
- a terminal record, sealed once, for every SEALED, BLOCKED or FAILED run. It accounts for all 21
  profile controls and carries no score or compliance claim;
- a completed path that builds the certified demo3 21-control package over a fixture corpus and
  publishes it into the run's directory;
- a byte-for-byte replay of a completed run from its manifest, checked against committed goldens;
- one `-m` command that emits JSON, opens no listener, reads no clock, environment or git, and adds
  no dependency.

The ROADMAP routes these decisions to this phase: the state and accounting vocabulary, the terminal
record's field names, the exit-code table and the module names.

The following are not part of this phase:
- **Phase 44:** the consumed-authorization ledger on disk, request idempotency (IDEM-01..02), single
  use (IDEM-03), resume and the crash matrix.
- **Phase 45:** the live entry and retained responses.

Under CLAUDE.md § Scope, everything is fixture-only. Every store lives under a test temporary
directory, and nothing runs against a live target.

</domain>

<decisions>
## Implementation Decisions

On 2026-10-20 the developer selected D43-01..D43-17 at the orchestrator's own AskUserQuestion in the
main session. Each question was its own call. The verbatim selections and every option offered are
in `43-DISCUSSION-LOG.md`. No subagent sat between any question and its answer.

The rationale text below paraphrases each option as it was offered; none of it is the developer's
own words. "(Recommended)" marks the orchestrator's recommendation, and selecting it is the
developer's ruling. Every selection in this phase was the recommended option.

### What a run executes
- **D43-01 The package comes from `build_document` and is published by the store.**
  - The completed path calls the certified `demo3_fixture_run.build_document`, which writes nothing.
  - It publishes the package bytes through `run_service_store`'s own exclusive publish (D42-06) into
    `runs/<run_id>/`.
  - That gives one write path, already swept by the Phase 42 no-delete and no-overwrite gates.
  - `run_fixture` and demo3's own writer are not used. demo3 is called and never edited (D41-15 pin
    set).
- **D43-02 The fixture corpus is bound in the manifest.**
  - Add `fixture_corpus_sha256` to the run manifest, computed by demo3's existing
    `fixture_corpus_sha256` (`demo3_fixture_run.py:155`) and written at acceptance.
  - This ruling authorizes the edits it needs, and only those edits:
    - `schemas/run_service_manifest.schema.json`;
    - the manifest builder and well-formedness check in `run_service_chain.py`;
    - `run_service_store.submit_request`, which must take the corpus digest or the fixture
      directory.
  - Replay re-reads the corpus, refuses on a digest mismatch, rebuilds and compares bytes.
  - Phase 45 adds retained-response digests to the manifest the same way, as its own field (D42-18).
  - Any Phase 42 test whose pinned assertion this field breaks is named in the plan. An edit beyond
    adding this field is a new developer stop.
- **D43-03 Consumption is a CONSUMED event only.**
  - The completed and failed paths write the CONSUMED event, which D41-09 requires before
    ACQUIRING.
  - The library takes `consumed_ids` as an argument, as `submit_request` already does.
  - The `-m` command passes an empty frozenset until Phase 44 replaces it with the ledger read.
  - An identical request is already refused, because the same `run_id` hits `STORE_RECORD_EXISTS`
    on the manifest.
  - The terminal record's `known_limitations` and the plan both state this limitation.
- **D43-04 Applicability is injected into the library, and the command reads pinned committed
  records.**
  - **First ruling, still standing.** The `run_service` library takes the stamped real-authority
    records as an argument. It checks that every record cites the request's EMS triple, meaning the
    pin and the authority blob.
  - **Superseding ruling: "Pinned committed records".** It replaced the first selection's "resolve in
    the `-m` module" half. The resolver reaches `subprocess`, and through `demo1a_git_reader.py:257`
    it reaches `os.environ`, so a resolving `-m` module could not meet SC5. What replaces it:
    - The 21 real-authority records are resolved once at the confirmed pin and committed as one
      file. The file's sha256 is a pinned constant.
    - The `-m` command reads only that file. It checks the digest and the EMS triple, then injects
      the records.
    - A test re-resolves the records through `fixture_package_launcher.resolve_real_applicability`
      and asserts byte equality, so drift fails.
  - The command's closure therefore reaches no `subprocess` and reads no environment variable. The
    `-m` module is a `run_service_*` module under the existing sweeps.
  - The command checks the pinned file before submission. A refused file writes nothing and exits
    34 (D43-17).
- **D43-05 Replay covers both the package and the terminal record.**
  - `replay(run)` re-reads the inputs the manifest binds: the request, the authorization, the corpus
    by digest and the EMS triple.
  - It rebuilds the package and the terminal record and compares both byte for byte with the sealed
    files.
  - Two goldens are committed for the clean corpus, at a fixed injected `now` and Hayes commit.
  - The terminal record is deterministic because every instant and commit in it is injected.

### Terminal vocabulary
- **D43-06 `terminal_state` holds SEALED, BLOCKED or FAILED.**
  - These are the lifecycle's own final states (D41-09), the same tokens as the final event that
    cites the record.
  - No other run-outcome vocabulary is created.
- **D43-07 Every row is EVALUATED or NOT_EVALUATED.** Each `control_accounting` row carries a
  `control_id` and an `accounting_state`.
  - EVALUATED rows occur only under SEALED. They copy the evaluator's `outcome` and
    `unresolved_condition` untouched from the package, which the service never reads, compares or
    spells (`demo3_fixture_run.py:12-13`).
  - NOT_EVALUATED rows carry the SVC reason code instead.
  - NOT_EVALUATED is outside `CONTROL_OUTCOMES` (`demo1a_contracts.py:274`), and a test says so.
  - Rows follow profile order and are built from the manifest's `control_ids`, never from whatever
    results exist (TERM-02).
- **D43-08 The record carries no counts.**
  - The schema fixes exactly 21 rows (`minItems` = `maxItems` = 21).
  - A validator checks that the row ids equal the manifest's `control_ids`, in order.
  - There is no per-outcome tally and nothing aggregate.
  - Planted 20-row and 22-row records are rejected (SC2).
- **D43-09 Names: `RUN_SERVICE_TERMINAL_RECORD`.**
  - The file is `runs/<run_id>/terminal.json`.
  - The schema is `schemas/run_service_terminal_record.schema.json`, with `$id`
    `https://hayes-verify.local/schemas/run_service_terminal_record.schema.json`, closed under D41-14.
  - A cardinality-quarantine test shows that `schemas/aa4_sealed_run_record.schema.json` rejects
    this record kind.

### Blocked and failed detail
- **D43-10 Inputs are checked, then the authorization is spent.**
  - Every check of the run's inputs runs before the CONSUMED event, and a refusal BLOCKS. The checks
    are:
    - the injected applicability does not cite the request's EMS triple;
    - the fixture corpus digest differs from the manifest's;
    - the fixture manifest is unreadable.
  - Everything from `build_document` onward FAILS once consumed: a demo3 assembly refusal, an
    evaluator problem, or a package-publish failure.
  - A refused input never spends the authorization.
- **D43-11 `stopped_at` is the last entered lifecycle state.**
  - It is one of RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING or EVALUATING, and null only
    for SEALED.
  - It is derived from the event log through `run_service_chain.current_state`, and a test checks
    that the two are equal.
  - The schema ties BLOCKED to the three pre-consumption states and FAILED to the three
    post-consumption states (D41-10).
- **D43-12 Each stop has an `SVC_` code plus a `cause_code`.**
  - Each stop maps to one `SVC_*` code through a closed, complete code-to-state table. For example,
    `SVC_FIXTURE_ASSEMBLY_REFUSED` maps to FAILED.
  - `cause_code` holds the underlying demo3 or store code, copied untouched, or null for the
    service's own checks.
  - A table-completeness test fails on an unmapped code.
  - The final event's `reason_code` (D42-15) equals the record's `reason_code`.
- **D43-13 A missing source is named per control.**
  - demo3 already names a missing source in each control's `unresolved_condition.condition_code`,
    such as EVIDENCE_MISSING or ACQUISITION_INCOMPLETE.
  - EVALUATED rows copy that condition untouched, or null when there is none.
  - A test plants each missing-source fixture and shows the condition present and the outcome never
    PASS or FAIL (TERM-03).
  - No second acquisition call is made, and there are no per-class source rows.
- **D43-14 The field list is adopted as offered.** Every key is required, with null where a field
  does not apply, and there is one closed `oneOf` branch per `terminal_state`:

  ```
  record_kind        "RUN_SERVICE_TERMINAL_RECORD"
  schema_version     "1"
  run_id             SVC-<64 hex>
  request_digest     64 hex
  manifest_sha256    64 hex (bytes of manifest.json)
  terminal_state     SEALED | BLOCKED | FAILED
  stopped_at         null | RECEIVED..EVALUATING   (null iff SEALED)
  reason_code        null | SVC_*                 (null iff SEALED)
  cause_code         null | underlying code, copied untouched
  package_sha256     64 hex iff SEALED, else null
  sealed_at_utc      injected Z instant
  control_accounting exactly 21 rows, profile order:
    control_id            EMS-CTRL-NNN
    accounting_state      EVALUATED | NOT_EVALUATED
    outcome               copied untouched | null
    unresolved_condition  copied untouched | null
    reason_code           null | SVC_*   (NOT_EVALUATED only)
  known_limitations  minItems 1: fixture statement;
                     Phase 43 consumption limitation
  ```
  There is no score, percentage or compliance field. A planted-field control rejects one (SC4).

### The `-m` command
- **D43-15 Two new src modules.**
  - `src/hayes_verify/run_service_terminal.py` is **pure**. It holds:
    - the record builder;
    - the 21-row accounting;
    - the SVC code-to-state table;
    - the validator that agrees with the schema.

    Its exact import closure is the planner's to propose and pin, with a planted impure module as
    the negative control.
  - `src/hayes_verify/run_service_entry.py` is **impure**. It holds:
    - the library function `run(...)`, which drives the store and demo3 `build_document` and
      publishes the package, the terminal record and the final event;
    - `main()`, so `-m hayes_verify.run_service_entry` runs the same code (the D26-02 pattern);
    - `replay`.
  - Both modules fall under the `run_service_*` network sweep and the clock-read gate. A new
    env-read gate covers the entry's closure (SC5).
  - The tripwire goes 56 → 57 → 58, one step per module commit, following D42-09 and P41-01. Each
    commit adds its module name to `new_since_phase_23`, `outside - new_since_phase_23 == 35` is
    unchanged, and one docstring paragraph cites this ruling.
  - Any other pinned assertion a plan finds it must edit is a new developer stop.
- **D43-16 Every input is an explicit flag.** The required flags are:
  - `--request <file>`
  - `--authorization <file>`
  - `--fixture-dir <dir>`
  - `--store-root <dir>`
  - `--repository-root <dir>`
  - `--now <Z instant>`
  - `--hayes-commit <40 hex>`

  Nothing comes from `__file__`, the cwd, the clock or git HEAD (D41-07, D42-04, T-1-28).
- **D43-17 The exit-code table and envelope are adopted as offered.** One JSON object goes to stdout
  for every outcome. It carries codes only, never a path or a detail.

  ```
  exit  meaning
   0    run SEALED
  30    run BLOCKED (sealed terminal record)
  31    run FAILED  (sealed terminal record)
  32    request refused before a run; journal entry written
  33    store refused (root refusal, record exists, write failed), incl. a terminal write that failed
  34    pinned applicability file refused
  35    argument / usage error (argparse's exit 2 is overridden)

  envelope keys (all present, nulls where n/a):
    record_kind "RUN_SERVICE_RESULT_ENVELOPE"
    submission  RUN_OPENED | REQUEST_JOURNALED | null
    run_id, terminal_state, terminal_record_sha256,
    package_sha256, reason_code, journal_entry
  ```
  A test asserts that the table is disjoint from every other entry's `EXIT_*` values (2, 6-14,
  20-27; precedent `tests/test_demo1b_run.py:292`).

### Claude's Discretion
The developer was offered "I'm ready for context" with these items named as discretion, and selected
it. They remain bounded by the rulings above.
- **Exact `SVC_*` code names** for the stops. They are UPPER_SNAKE `Final[str]` constants equal to
  their names. None may spell a `CONTROL_OUTCOMES` token or a success-shaped word.
- **The location and name of the pinned applicability file.** It must not be under `evidence/` or
  `generated/`, and `.gitignore` is not edited.
- **The package file name** inside `runs/<run_id>/`.
- **The event write order around the package publish.** It must respect "intent before action" and
  D42-14's rule that the terminal record is written before the final event.
- **The plan split and wave order.** It is subject to these rules:
  - each module's gates go in the same plan as the module;
  - each tripwire step goes in its module's commit;
  - every new test file goes into shard-6 of `tests/suite_shards.json`, with an estimate in
    `tests/suite_estimates.json` (D40-12).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v6.0-MILESTONE-START-RULINGS.md`:
  - Q4: one command, no listener;
  - Q10: BLOCKED and FAILED are both final;
  - Q12: forks are ruled in their phase.
- `.planning/REQUIREMENTS.md` — SVC-02, TERM-01, TERM-02, TERM-03, TERM-04.
- `.planning/ROADMAP.md` § Phase 43 — five success criteria.
- `CLAUDE.md`:
  - the threat-model rule: every `mitigate` row names its enforcing check;
  - the interpreter binding;
  - the protected worktree;
  - § Scope.
- `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-CONTEXT.md` — in particular:
  - D41-07: the injected clock;
  - D41-09..12: states, fold and naming;
  - D41-13..15: modules, schemas and pins;
  - P41-01..03.
- `.planning/phases/42-run-store-persistent-lifecycle/42-CONTEXT.md` — in particular:
  - D42-05..08: layout, writes and modules;
  - D42-09: the tripwire;
  - D42-14/15: final events;
  - D42-17/18: acceptance and the manifest.
- `.planning/phases/42-run-store-persistent-lifecycle/42-RULINGS-VERIFICATION.md`,
  `42-RULINGS-REVIEW-6.md` — the store's AST gate rules (a)-(g). The new package and terminal
  publishes must stay inside them.

### Research (design input only, not binding; D43-xx wins on conflict)
- `.planning/research/v6.0/FEATURES.md`:
  - § CONTRACT (`:61-85`);
  - § TERMINAL (`:132-202`): invariants I1-I6. Its COMPLETED, `per_state_counts` and gate trail are
    superseded by D43-06..08 and D43-11.
- `.planning/research/v6.0/SUMMARY.md` — disagreement D9, the three vocabularies, now settled by
  D43-06/07.

### Code to call or pattern from
- `src/hayes_verify/demo3_fixture_run.py` — call `build_document` (`:509`), `fixture_corpus_sha256`
  (`:155`) and `FIXTURE_STATEMENT` (`:41`). Never edit this file.
- `src/hayes_verify/fixture_package_launcher.py` — call `resolve_real_applicability` (`:105`) in the
  test that re-resolves the pinned records. The command module never imports it.
- `src/hayes_verify/run_service_store.py` — `submit_request` (`:633`), `append_event`, `read_run`
  and the exclusive publish.
- `src/hayes_verify/run_service_chain.py` — `manifest_for` (`:173`), `event_for`, `current_state`
  (`:543`) and `record_bytes`.
- `src/hayes_verify/demo1b_run.py:152-163` and `src/hayes_verify/demo1a_run_entrypoint.py:214-219` —
  the existing exit tables that D43-17 must stay disjoint from.

### Gates, tests and tripwires
- `tests/test_run_service_gates.py` — the `run_service_*` network sweep and the purity pattern.
- `tests/test_run_service_store_gates.py` — the no-delete and no-overwrite rules (a)-(g) the entry
  must also satisfy if it writes.
- `tests/test_run_service_store_gates.py:1982` — the no-environment-discovery precedent for the new
  env-read gate.
- `tests/test_demo3_fixture_run_launcher.py:302` — the forbidden-tops pattern.
- `tests/test_demo1b_run.py:292` — the exit-code disjointness precedent.
- `tests/test_demo1a_profile_boundaries.py:1140` — the tripwire, now `== 56`.
- `tests/test_run_service_pins.py` — the D41-15 pin set must stay byte-unchanged.
- `tests/demo3_schema_checks.py` — schema closedness.
- `tests/test_demo3_fixture_run_end_to_end.py:124` — how the tests already build real records,
  which the pinned file must equal.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo3_fixture_run.build_document` returns one schema-valid package (`bindings`, `controls`,
  `fixture_statement`, `record_kind`, `schema_version`) without writing anything.
- `run_service_store.submit_request` already opens a run (manifest, RECEIVED, VALIDATED, AUTHORIZED)
  or journals a refusal. `append_event` adds later events.
- `run_service_chain.current_state` gives `stopped_at`, and `record_bytes`/`sha256_hex` give the
  digests.

### Established Patterns
- First-match ordered refusal chains whose codes equal their names. Each code has exactly one
  load-bearing leg, disarmed in memory and never on disk.
- Write-once exclusive publish, with no overwrite or delete anywhere.
- A pure/impure module split, with an exact pinned closure on the pure side.
- A ruled tripwire bump per module, with a docstring paragraph citing the ruling.

### Integration Points
- The final event cites `terminal_record_sha256`, and the terminal record is written first (D42-14).
- Phase 44 replaces the empty consumed-id set with the ledger read and runs the crash matrix over
  the new publishes.
- Phase 45 adds retained-response digests to the manifest beside `fixture_corpus_sha256`.

### Traps (avoid)
- `RUN_SERVICE_RESULT_ENVELOPE` contains "RESULT". If the envelope gets a schema, its `$id` must not
  contain "result" (discovery item 11). Before committing, run every `tests/test_demo0_*.py` to
  confirm that no new src spelling reclassifies a component. If the name trips discovery, renaming
  it is a developer stop.
- Module prefixes: use only `run_service_*`. No new src module may spell a Phase 15 discovery token.
- Tests must not spell the fragments `CONSUMPTION`+`.json`, `AUDIT`+`.md` or `demo1b-`+`riskmvp-`.
  Never write `with ... as monkeypatch:`.
- No test may write under the real `evidence/`, `generated/` or `.planning/`.
- `.gitignore` is a pinned population path. Do not edit it.
- The pinned-records drift test reads the sibling EMS checkout, as the demo3 tests already do. If
  EMS HEAD has moved, the DEMO-0 provenance failures recur; they are already in
  `EXPECTED_FAILED_IDS`.
- CLAUDE.md and `tests/demo3_run_request_draft.py` carry the developer's uncommitted working-tree
  edits. They are not Phase 43's to commit or revert.

</code_context>

<specifics>
## Specific Ideas

- The roadmap's planted negative controls map to these decisions:
  - a path that exits without sealing (SC1);
  - 20-row and 22-row records (SC2, D43-08);
  - a missing source that never yields PASS or FAIL (SC3, D43-13);
  - a planted score field (SC4, D43-14);
  - a planted network import or env read (SC5, D43-15).
- SC5's `git diff --quiet -- pyproject.toml` exits 0.

</specifics>

<deferred>
## Deferred Ideas

- **The consumed-authorization ledger** stays with Phase 44 (D43-03). Pulling it forward was offered
  and not selected.
- **Per-class source accounting rows** were offered and not selected (D43-13).
- **Resolving real authority inside the `-m` command** was selected first, then superseded by D43-04
  once the env-read conflict with SC5 was found.

</deferred>

---

*Phase: 43-terminal-records-the-run-entry*
*Context gathered: 2026-10-20*
