# Phase 42: Run Store & Persistent Lifecycle - Context

**Gathered:** 2026-10-18
**Status:** Ready for planning

<domain>
## Phase Boundary

An accepted run request becomes a persisted run whose history cannot be silently rewritten. The
phase delivers four things:
- an immutable manifest, written once, binding the digest of every input the run reads;
- an append-only, hash-chained event log whose entries feed Phase 41's `derive_state` fold;
- an explicit store root that refuses protected trees;
- an append-only rejected-request journal for requests refused before a run exists.

The location of the run store, the on-disk layout, the event vocabulary and the module names are
ruled here (ROADMAP Phase 42; start ruling Q12).

The following are not part of this phase:
- **Phase 43:** the terminal record's own schema and contents, and the `-m` entry.
- **Phase 44:** idempotency, single use, the consumed-authorization ledger on disk, resume and the
  crash matrix.
- **Phase 45:** live entry and retained responses.

Under CLAUDE.md § Scope, nothing in v6.0 creates a durable store in the repository. Every store this
phase creates lives under a test temporary directory.

</domain>

<decisions>
## Implementation Decisions

The developer selected D42-01..D42-20 on 2026-10-18 at the orchestrator's own AskUserQuestion in the
main session. Each question was its own call. The verbatim selections and every option offered are in
`42-DISCUSSION-LOG.md`. No subagent sat between any question and its answer.

Rationale text below paraphrases the option as offered; it is not the developer's words. An option
marked "(Recommended)" was the orchestrator's recommendation, and selecting it is the developer's
ruling. Every selection in this phase was the recommended option.

### Store root and refusals
- **D42-01 Refused roots: protected trees, planning and the repository root.** The store refuses:
  - a root at or under `evidence/` or `generated/`, under any spelling: case-fold, junction, share,
    relative or link-resolved, as `demo3_fixture_run` does;
  - a root at or under `.planning/`;
  - the repository root itself;
  - a root that is a link or junction.

  Each refusal has its own UPPER_SNAKE code, `Final[str]` equal to its name, in a first-match ordered
  chain (D41-06 style). Every refusal fires before anything is created.
- **D42-02 The root must already exist and is never created.** A missing root is refused with its own
  code, in the pattern of demo3's `OUTPUT_ROOT_ABSENT`. The store creates directories only below a root
  the caller already made.
- **D42-03 The protected-tree identity walk is copied, not imported.** `run_service_store.py`
  re-implements the walk of `demo3_fixture_run._identity_reaches_protected` /
  `_output_outside_protected_trees`, extended with `.planning/` and the repository root. It does not
  import `demo3_fixture_run`, whose closure pulls in jsonschema and the demo2/demo3 collector chain.
  - The tests use the exact spellings that `tests/test_demo3_fixture_run_seal.py` uses (`:378`,
    `:1062`).
- **D42-04 `repository_root` is a required keyword argument** alongside `store_root`, as demo3's
  `output_refusal` takes it.
  - Nothing is discovered from `__file__`, the cwd or the environment, because a shadowing worktree
    would change the answer (T-1-28).
  - Refusal tests pass the real repository root. All other tests pass a fake repository built under
    `tmp_path`.

### Layout, writes and modules
- **D42-05 Each run gets its own directory under the root:**
  - `<store_root>/runs/<run_id>/manifest.json`;
  - `<store_root>/runs/<run_id>/events/0001-<STATE>.json` …, zero-padded sequence, one file per event;
  - `<store_root>/journal/` for the rejected-request journal (D42-17).

  The `run_id` is D41-02's `SVC-` plus all 64 hex characters, from `run_service_request.run_id_for`.
  Phase 43's terminal record and Phase 44's ledger and index go beside these later; Phase 42 does not
  create them.
- **D42-06 Every record file is published atomically.** The steps are `tempfile.mkstemp` in the
  target directory (`O_CREAT|O_EXCL`), write, flush, fsync, then `os.link` to the final name, then
  removal of the temporary name.
  - A name that already exists makes the link fail, so a second write is refused and the first file is
    left byte-identical (SC1).
  - The pattern is copied from `demo1a_assessment_package_writer._atomic_write_bytes` (`:327`, which is
    private) and `demo1b_run.write_consumption_record` (`:260`). It is never imported from them.
  - Binary mode is used throughout.
- **D42-07 Canonical bytes come from `run_service_request.canonical_text`** (`:272`): `sort_keys`,
  `indent=2`, one trailing newline. Every digest in the run service therefore comes from one
  serializer. Nothing imports `aa4_run_record_sink`.
- **D42-08 Phase 42 adds two new src modules:**
  - `src/hayes_verify/run_service_chain.py` is **pure**. It holds the builders for manifests, events
    and journal entries, the chain digest, the event-to-state map, `verify_chain`, and the journal
    verifier. It must not reach file I/O, the network, a process or a clock. Its exact import-closure
    allowlist is the planner's to propose and pin, built from `run_service_request` and
    `run_service_lifecycle` plus the stdlib they already use. The closure is pinned exactly, and a
    purity gate with a planted impure module fires on any change.
  - `src/hayes_verify/run_service_store.py` is **impure**. It holds the root refusals (D42-01..04), the
    atomic writes (D42-06) and the read-back of a run's manifest and events.
  - Both go in the `run_service_*` network-import sweep in `tests/test_run_service_gates.py`, which
    globs `run_service_*.py`. SC3's AST test fails if the store module offers a delete or an overwrite
    of a written record: no `unlink`, `remove`, `rmtree`, `replace`, `rename`, and no `"w"`/`"a"` open
    of a record path.
- **D42-09 The tripwire moves in two steps, 54 → 55 → 56.** This follows P41-01, in
  `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`
  (`:1056`; `assert len(outside) == 54` at `:1132`).
  - Each module's commit bumps the count by one and adds its own name to `new_since_phase_23`.
  - `outside - new_since_phase_23 == 35` is unchanged.
  - One docstring paragraph cites D42-08/D42-09.

  Any other pinned assertion that a plan finds it must edit is a new developer stop. Planners and
  executors do not decide it.
- **D42-10 Phase 42 writes three new schemas:**
  - `schemas/run_service_manifest.schema.json`;
  - `schemas/run_service_event.schema.json`;
  - `schemas/run_service_journal_entry.schema.json`.

  All three follow D41-14: closed Draft 2020-12, with `$id`
  `https://hayes-verify.local/schemas/<name>.schema.json`. None contains "result" or "evidence" in its
  `$id`, and none has a top-level `result_states`/`evaluation_states` key. Each is closed under
  `open_object_problems` and `unconstrained_string_pointers`. A test proves the pure builders agree with
  each schema under `Draft202012Validator`, with planted cases.

### Event vocabulary and chain
- **D42-11 Each event is named after the state it enters.** The event kinds are the nine D41-09
  states: RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING, EVALUATING, SEALED, BLOCKED and FAILED.
  - File names are `events/NNNN-<STATE>.json`.
  - The event-to-state map is the identity (D41-12), so no translation table can drift.
  - No event spells a `CONTROL_OUTCOMES` token. Lifecycle tokens never enter a `run_status` field.
- **D42-12 The chain starts at the manifest.** Event 0001's `previous_sha256` is the sha256 of the
  run's manifest bytes. Each later event cites the sha256 of the bytes of the event before it.
  Swapping or altering the manifest therefore breaks the chain at event 1.
- **D42-13 Each event records an injected UTC instant.** `entered_at_utc` is taken from an injected
  `now` string, never the system clock (D41-07), and validated with
  `run_service_request.is_utc_instant`.
  - It is part of the chained bytes.
  - Tests inject fixed instants. A clock-read AST gate covers the new modules, as
    `test_the_module_reads_no_clock` does.
- **D42-14 Final events cite the terminal record.** SEALED, BLOCKED and FAILED events require
  `terminal_record_sha256` (64-hex), and every other event kind forbids it.
  - The write order is: the terminal record first, then the final event citing it.
  - Phase 43 defines the terminal record's own schema. The log layout and the event schema do not
    change when Phase 43 lands.
  - Phase 42's tests cite a stand-in byte string's digest, and do not invent a terminal schema.
- **D42-15 BLOCKED and FAILED events require a `reason_code`.** It is a pattern-checked `SVC_*` code.
  Every other event kind forbids it. Phase 43's terminal record carries the full detail.
- **D42-16 `verify_chain` returns every problem, each with a code.** The result is a tuple of
  `(code, seq)` findings over the whole log, and an empty tuple means the log is intact.
  - The codes cover at least a missing event, a reordered event, an altered event, a manifest
    mismatch and an illegal transition. The last is judged by `run_service_lifecycle.is_legal` /
    `derive_state`.
  - SC2's three planted negative controls (removed, reordered and altered) each assert their own code,
    and a clean log asserts `()`.
  - The exact code names are the planner's, UPPER_SNAKE and `Final[str]` equal to their names. They
    must not spell an outcome token.

### Manifest and journal
- **D42-17 A run exists only after all three Phase 41 stages pass.** Those stages are shape,
  profile/control set, and authorization (`evaluate_request` returns None).
  - On acceptance the store writes the manifest, then events RECEIVED, VALIDATED and AUTHORIZED.
  - Every stage-1, stage-2 or stage-3 refusal is a journal entry (D42-19) and never a run. It creates
    no `runs/<run_id>/` directory and consumes nothing.
  - BLOCKED is thereby reserved for pre-consumption failures after acceptance, which are Phase 44's
    checks. A retry is always a new request (Q10).
- **D42-18 The manifest binds these inputs:**
  - `request_digest` (the D41-01 identity) and the sha256 of the request record;
  - the sha256 of the authorization record;
  - the approved profile `document_sha256`;
  - the EMS pin triple;
  - the 21 control ids;
  - the target repository and commit SHA;
  - the Hayes code commit, 40-hex, injected by the caller and never read by the store.

  The manifest is written once and a second write is refused (SC1). Phase 45 adds retained-response
  digests in its own field. They are not added now.
- **D42-19 The journal holds one chained file per entry.** Entries are
  `<store_root>/journal/000001-<REASON_CODE>.json` and onward.
  - Each entry is written with the D42-06 atomic exclusive publish.
  - Each entry cites the previous entry's sha256. Entry 1 cites a fixed genesis constant, whose value
    is the planner's choice.
  - A rewrite of a past entry fails at write time because the name exists, and is reported by a
    journal verifier with the same coded-findings shape as D42-16 (SC4).
- **D42-20 A journal entry records the refusal, never the request body.** It holds:
  - the reason code;
  - the stage (1, 2 or 3);
  - the sha256 of the submitted request's `canonical_text`, which works for any JSON value including a
    malformed one;
  - the authorization id, when one was present and well-formed;
  - the injected `entered_at_utc`.

  The request body is never stored. An entry is never a run and consumes no authorization.

### Claude's Discretion
- The exact names of refusal, chain and journal finding codes, provided they are UPPER_SNAKE,
  `Final[str]` equal to their names, and never an outcome token.
- The journal genesis constant, the sequence-number width (at least 4 digits), and the read-back API
  shape.
- The plan split and wave order, subject to: each module's gates in the same plan as the module
  (SC5 precedent, D41-13); each tripwire step in its module's commit (D42-09); and every new test
  file in shard-6 of `tests/suite_shards.json` with an estimate in `tests/suite_estimates.json`
  (D40-12).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and requirements
- `.planning/v6.0-MILESTONE-START-RULINGS.md`:
  - Q10 makes BLOCKED and FAILED both final;
  - Q11 puts the hash-chained log and the journal in scope;
  - Q12 routes the store location, layout, vocabulary and module forks to this phase.
- `.planning/REQUIREMENTS.md` — LIFE-02, LIFE-03, LIFE-04, LIFE-05.
- `.planning/ROADMAP.md` § Phase 42 — four success criteria.
- `CLAUDE.md`:
  - the threat-model rule: every `mitigate` row names its enforcing check;
  - the interpreter binding;
  - the protected worktree;
  - § Scope: no durable store and no live run.
- `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-CONTEXT.md` — D41-01..15. In
  particular D41-02 (run_id), D41-06 (chains), D41-07 (injected clock), D41-09..12 (states, fold,
  naming) and D41-13 (gates, tripwire).
- `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-RULINGS-WR.md` — WR41-02 (URL
  canonicalisation) is deferred to Phase 44. Phase 42 uses the byte-exact identity.

### Research (design input only, not binding; D42-xx wins on conflict)
- `.planning/research/v6.0/ARCHITECTURE.md` §6:
  - store location and refusals (`:262-304`);
  - layout (`:288-301`). Its `run_id[:16]` is superseded by D41-02's full digest.
- `.planning/research/v6.0/FEATURES.md` § LIFECYCLE (`:86-125`) — event-log shape and the
  "intent before action" order.

### Code to pattern from (copy, do not import, unless named in D42-07)
- `src/hayes_verify/demo3_fixture_run.py:77-88, 577-700` — the protected-tree names, refusal codes,
  identity walk and `output_refusal`.
- `src/hayes_verify/demo1a_assessment_package_writer.py:327` — `_atomic_write_bytes` (mkstemp, fsync,
  `os.link`).
- `src/hayes_verify/demo1b_run.py:260` — `write_consumption_record`.
- `src/hayes_verify/run_service_request.py:260, 272, 297, 302` — `is_utc_instant`, `canonical_text`,
  `request_digest` and `run_id_for`. These are importable.
- `src/hayes_verify/run_service_lifecycle.py:29-68` — `STATES`, `FINAL_STATES`, `LEGAL_TRANSITIONS`,
  `is_legal` and `derive_state`. These are importable.

### Gates, tests and tripwires
- `tests/test_run_service_gates.py` — the `run_service_*` network sweep and the purity gate pattern.
- `tests/test_run_service_request_gates.py` — the exact-closure pin pattern.
- `tests/test_run_service_authorization.py::test_the_module_reads_no_clock` — the clock-read AST gate
  to extend or pattern.
- `tests/test_demo3_fixture_run_seal.py:378, 846, 1062` — confinement spellings, and the no-change test
  for the real tree.
- `tests/test_demo1a_profile_boundaries.py:1056-1132` — the D42-09 tripwire.
- `tests/test_run_service_pins.py` — the D41-15 pinned set must stay byte-unchanged.
- `tests/demo3_schema_checks.py` — schema closedness helpers.
- `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py` — new test files go into
  shard-6 and the estimates file.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `run_service_request.canonical_text`, `request_digest`, `run_id_for`, `is_utc_instant`,
  `evaluate_request`: importable from the store and chain modules.
- `run_service_lifecycle.STATES`, `FINAL_STATES`, `is_legal`, `derive_state`: the chain verifier's
  legality check.
- `assert_pure` / `import_closure`, `network_reach_problems`, and the schema closedness helpers
  (applied by import in tests).

### Established Patterns
- First-match ordered refusal chains whose codes equal their names, each with exactly one load-bearing
  leg disarmed in memory (never on disk).
- Exclusive-create, write-once records. No overwrite and no delete anywhere in the persistence story.
- Pure/impure module split, with an exact pinned import closure for the pure side.
- A ruled tripwire bump per module, with a docstring paragraph citing the ruling.

### Integration Points
- **`derive_state` starts at RECEIVED (IN41-04).** A log whose first entry is RECEIVED derives
  `None`. The chain verifier and any read-back must therefore pass `derive_state` the entered states
  after event 0001 (RECEIVED), or the planner must state the mapping explicitly and test it. This is a
  contract Phase 42 must honour; it is not a Phase 41 defect to change.
- Phase 43 writes the terminal record that SEALED/BLOCKED/FAILED events cite (D42-14), and the `-m`
  entry that calls the store.
- Phase 44 adds the consumed-authorization ledger, the request index and BLOCKED-after-acceptance
  checks, and runs the crash matrix over D42-06's write boundaries.
- `run_id_for` mints ids for requests that stage 2 refuses (IN41-07). The store must create a run
  directory only after `evaluate_request` returns None (D42-17).

### Traps (avoid)
- Module prefixes: only `run_service_*`. `aa4_*`, `demo1b_*`, `stream_*` and `portfolio_*` carry
  allowlist or surface gates.
- No new src module may spell a Phase 15 discovery token. Run every `tests/test_demo0_*.py` after
  adding one; the sweep takes about 77 min in the background, and fails only on `EXPECTED_FAILED_IDS`.
- Tests must not spell the fragments `CONSUMPTION`+`.json`, `AUDIT`+`.md` or `demo1b-`+`riskmvp-`
  (`tests/test_demo1b_consumption_record.py`). Never write `with ... as monkeypatch:`.
- No test may write under the real `evidence/`, `generated/` or `.planning/`. SC3's
  no-new-file-in-repository test snapshots the repository tree around the store tests.
- CLAUDE.md and `tests/demo3_run_request_draft.py` carry the developer's uncommitted working-tree
  edits. They are not Phase 42's to commit or revert.

</code_context>

<specifics>
## Specific Ideas

- The event log is the input to Phase 41's fold. No status file or status field exists anywhere
  (D41-11).
- "Intent before action": each event is written before its side effect (research FEATURES §
  LIFECYCLE). Phase 42 fixes the write order for manifest → RECEIVED → VALIDATED → AUTHORIZED.

</specifics>

<deferred>
## Deferred Ideas

- **Repository URL canonicalisation** (case, `.git` suffix): deferred to Phase 44 by WR41-02. Phase 42
  keeps the byte-exact identity.
- **Schema-file digests in the manifest:** offered and not selected. The manifest binds the inputs of
  D42-18 only.

</deferred>

---

*Phase: 42-run-store-persistent-lifecycle*
*Context gathered: 2026-10-18*
