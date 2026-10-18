# Phase 42: Run Store & Persistent Lifecycle - Research

**Researched:** 2026-10-18
**Domain:** Write-once, hash-chained run persistence on Windows NTFS, as a pure/impure pair of stdlib modules under the repository's existing gate patterns
**Confidence:** HIGH (every precedent read from source; prototypes ran against the real gates and the real interpreter)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

The developer selected D42-01..D42-20 on 2026-10-18 at the orchestrator's own AskUserQuestion in the
main session. Each question was its own call. The verbatim selections and every option offered are in
`42-DISCUSSION-LOG.md`. No subagent sat between any question and its answer.

Rationale text below paraphrases the option as offered; it is not the developer's words. An option
marked "(Recommended)" was the orchestrator's recommendation, and selecting it is the developer's
ruling. Every selection in this phase was the recommended option.

#### Store root and refusals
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

#### Layout, writes and modules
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

#### Event vocabulary and chain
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

#### Manifest and journal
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

### Deferred Ideas (OUT OF SCOPE)
- **Repository URL canonicalisation** (case, `.git` suffix): deferred to Phase 44 by WR41-02. Phase 42
  keeps the byte-exact identity.
- **Schema-file digests in the manifest:** offered and not selected. The manifest binds the inputs of
  D42-18 only.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| LIFE-02 | An immutable run manifest is written once when a request is accepted. It binds the digest of every input the run reads; a second write of the manifest is refused. | `os.link` raises `FileExistsError` (errno 17, winerror 183) on an existing name and leaves the first file byte-identical, measured on NTFS with the venv interpreter (§ Windows measurements). Prototype `write_manifest` called twice raised `STORE_RECORD_EXISTS` and the first bytes were unchanged. Manifest field set and schema in § Code Examples; closed under all four schema helpers, measured. |
| LIFE-03 | Lifecycle events form an append-only, hash-chained log (Q11). A verification function reports a removed, reordered or altered event. | Prototype `verify_chain` (§ Pattern 3) gives exactly one code per planted control: removed `(CHAIN_EVENT_MISSING, 2)`, reordered `(CHAIN_EVENT_REORDERED, 2)`, altered `(CHAIN_EVENT_ALTERED, 2)`, manifest swapped `(CHAIN_MANIFEST_MISMATCH, 1)`, clean `()`. Measured. Two limits are stated in Pitfall 2: tail truncation and an alteration of the last event are invisible to a backward chain. |
| LIFE-04 | The run store root is an explicit argument. The service refuses a root inside a protected tree, tests use temporary directories only, and a named test proves a test run leaves no file in the repository. | Prototype refusal chain measured over all ten demo3 spellings, the share forms, junctions into `evidence`, `.planning` and the repository root, and the real repository root (§ Pattern 2 table). A whole-repository listing takes 0.24 s (4,573 entries), so the no-new-file test is cheap. The AST no-delete test has a conflict with D42-06 that needs a developer ruling (Open Question 1). |
| LIFE-05 | A request refused before a run exists is recorded in an append-only rejected-request journal with its reason code (Q11). A journal entry is never a run and consumes no authorization. | `evaluate_request` returns only a code, so the stage is derived from the three public code tuples (§ Pattern 4). Journal entry schema closed under all four helpers; the builder gave schema-valid entries for a dict, a list, a string, `None` and a float. Two contract points need a decision: the clock code (Open Question 2) and which authorization id is recorded (Open Question 3). |
</phase_requirements>

## Summary

Phase 42 adds two stdlib-only modules and three closed schemas. `run_service_chain.py` (pure) builds the manifest, events and journal entries, and verifies a chain or a journal from bytes alone. `run_service_store.py` (impure) refuses bad roots, publishes each record exclusively with `mkstemp` + fsync + `os.link`, and reads a run back. Every mechanism already exists in the tree as a private helper (`demo1a_assessment_package_writer`, `demo1b_run`, `demo3_fixture_run`). The work is copying them faithfully, extending the protected set with `.planning/` and the repository root, and wrapping them in the repository's gate patterns.

Prototypes of both modules, all three schemas and one test file were built in a scratch copy of the working tree and measured against the real gates. Both modules pass the `run_service_*` network sweep, the discovery-token and outcome-token sweeps and the clock-read gate. All three schemas pass `open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems` and `discovery_id_problems`, and validate under `Draft202012Validator.check_schema`. The pure module's measured closure is `{__future__, datetime, hashlib, hayes_verify, json, re, typing}`. That is the request module's set plus `hayes_verify` itself, because `import_closure` counts the first-party package as a top.

Four findings change what a plan must say:
1. **D42-06 and D42-08 conflict.** D42-06 requires "removal of the temporary name", and both copied precedents do it with `os.unlink`. D42-08 says the SC3 AST test allows "no `unlink`". The precedents also write the temporary file through `os.fdopen(fd, "wb")`, which a literal `"w"`-mode ban would also catch. This is an interpretation of a ruling, so it is a developer stop and the planner must not settle it (Open Question 1).
2. **`os.link` does not stop a fork.** It refuses the same *name*, but `0002-VALIDATED.json` and `0002-BLOCKED.json` are different names, and both publish. The store has to refuse an append when any `NNNN-*` already exists, and `verify_chain` has to report a duplicated sequence.
3. **A backward hash chain cannot see its own tail.** A removed last event, or an altered last event, leaves `verify_chain` returning `()` (measured). SC2's planted controls must target a middle event, and the limit must be written as an `accept` threat row.
4. **`open_object_problems` forbids optional properties.** Every object node must have `required == properties`. The event schema therefore needs closed `oneOf` variants (non-final / SEALED / BLOCKED-or-FAILED) to make `terminal_record_sha256` and `reason_code` conditional. A nullable field works for the journal's optional authorization id.

**Primary recommendation:** Run serial plans: the chain module with the manifest and event schemas, then the store module, then the journal. Commit each module with its own gates file and its own tripwire step (54→55→56). Use only new test files plus the three ruled edits (tripwire, shard manifest, estimates). Before planning the SC3 AST gate, take Open Question 1 to the developer.

## CONTEXT citation audit (verified from source, 2026-10-18)

| CONTEXT citation | Result |
|---|---|
| `demo3_fixture_run.py:77-88` | CORRECT. `PROTECTED_DIRECTORY_NAMES` `:77`; `OUTPUT_ROOT_ABSENT` `:79`, `OUTPUT_ROOT_IS_A_LINK` `:80`, `OUTPUT_UNDER_PROTECTED_TREE` `:81`; `_OUTPUT_CHECKS` `:83-87`; `OUTPUT_REFUSAL_CODES` `:88`. **Chain order is protected → absent → link** (`:84-86`), so a protected path that does not exist reports the protected code, not the absent code. |
| `demo3_fixture_run.py:577-700` | CORRECT. `_identity_of` `:577`, `_identity_walk_forms` `:587`, `_identity_reaches_protected` `:593`, `_resolved_location_is_not_local` `:619`, `_output_outside_protected_trees` `:627`, `_output_root_exists` `:652`, `_is_link` `:662`, `_output_root_unlinked` `:666`, `_first_output_refusal` `:690`, `output_refusal(*, output_directory, repository_root) -> str \| None` `:700`. **NOTE:** the walk calls `_folded_parts` (`:572`), which calls the writer's private `writer._normalised` (`demo1a_assessment_package_writer.py:143`: `realpath` plus `_strip_extended_prefix` `:132`). D42-03's copy must copy those two helpers as well, or it imports the writer. |
| `demo1a_assessment_package_writer.py:327` | CORRECT. `_atomic_write_bytes(data, *, output_path, root) -> str \| None`. Sequence: `parent.mkdir(parents=True, exist_ok=True)` → re-confirm the parent's realpath under `root` → `tempfile.mkstemp(prefix=".package-", suffix=".tmp", dir=parent)` → `_write_synced` (`:280`: `os.fdopen(fd, "wb")`, write, flush, `os.fsync`) → `_publish` (`:298`: `os.link`; `FileExistsError` → `PACKAGE_ALREADY_SEALED`, any other `OSError` → `PACKAGE_WRITE_FAILED`, never a rename fallback) → `_remove_temporary` in `finally` (`:314`: `os.unlink`, cleanup failure reported, never raised). |
| `demo1b_run.py:260` | CORRECT. `write_consumption_record(record: dict, *, record_path: Path) -> None`. `mkstemp(prefix=".consumption-", suffix=".tmp", dir=record_path.parent)`, `os.fdopen(fd, "wb")` write/flush/fsync, `os.link`, `finally: _remove_temporary` (`:252`, `os.unlink`, `OSError` swallowed). No existence pre-check: "`os.link` is the enforcement". |
| `run_service_request.py:260, 272, 297, 302` | CORRECT. `is_utc_instant(value: object) -> bool` `:260`; `canonical_text(document: object) -> str` `:272`; `request_digest(request: object) -> str` `:297`; `run_id_for(request: object) -> str` `:302`. Also `identity_of` `:277` (raises `ValueError` on a stage-1 refusal), `evaluate_request(request, authorization, consumed_ids, now) -> str \| None` `:448`. |
| `run_service_lifecycle.py:29-68` | CORRECT. `STATES` `:29`, `FINAL_STATES` `:41`, `LEGAL_TRANSITIONS` `:45` (12 pairs), `is_legal` `:63`, `derive_state` `:68`. |
| `test_demo3_fixture_run_seal.py:378, 846, 1062` | CORRECT. `test_out_dir_confinement_refusals` `:378`; `test_no_seal_test_call_changes_the_real_evidence_tree` `:846`; `test_a_share_spelling_of_a_protected_tree_is_refused` `:1062`. The spellings are `PROTECTED_VARIANTS` `:232-243` (ten), the relative forms at `:388` and `SHARE_VARIANTS` `:931-939` (seven), and junctions are made by `_make_junction` `:112` (`_winapi.CreateJunction`), removed by the autouse `_remove_junctions` `:69-77`. |
| Tripwire `test_demo1a_profile_boundaries.py:1056-1132` | CORRECT. Test starts `:1056`; Phase 41 paragraph `:1100-1104`; `new_since_phase_23` `:1108-1130` holds **19** names **with the `.py` suffix**; `assert len(outside) == 54` `:1132`; `assert len(outside - new_since_phase_23) == 35` `:1135`. The file is LF-only (0 CR, 1,281 LF), so an `Edit` is safe. |
| `tests/test_run_service_gates.py` | CORRECT. `service_modules()` `:41` globs `run_service_*.py`; `test_every_run_service_module_closure_is_network_free` `:103` asserts `stems >= {"run_service_lifecycle"}` (a superset, so new modules join with no edit). |
| `tests/test_run_service_request_gates.py` | CORRECT. `REQUEST_TOPS` `:27`, `closure_problems` `:32`, planted plants `:93-98`. |
| `test_the_module_reads_no_clock` | CORRECT at `tests/test_run_service_authorization.py:809`; `clock_reads(path)` `:787`, `CLOCK_CALLS` `:782` = `{now, utcnow, today, time, monotonic, perf_counter}` plus any `import time`. It applies only to `MODULE_PATH` (the request module). |
| `tests/test_run_service_pins.py` | CORRECT. 45 pinned files, prefixes `aa4_ demo1a_ demo1b_ demo2_ demo3_` plus two named files; `run_service_*` is outside by design. |
| `tests/demo3_schema_checks.py` | CORRECT. `open_object_problems` `:107`, `unconstrained_string_pointers` `:127`, `name_shape_problems` `:156`, `discovery_id_problems` `:165`. |
| `assert_pure` / `import_closure` | `tests/test_aa4_launcher_purity.py:144` / `:104`. `ALLOWED_IMPORTS = {__future__, typing}` `:50` is fixed, so `assert_pure` cannot pin the chain module (it imports `hashlib`, `json`, `re` through its own and its imports' closure). |
| `network_reach_problems` | `tests/test_demo2_layer_confinement.py:65`; `FORBIDDEN_TOPS` `:34` = `{urllib, http, socket, subprocess, ssl}` ∪ `_NETWORK_CAPABLE_MODULES` (`tests/test_aa4_suite_offline.py:311`: adds `requests, httpx, ftplib, telnetlib, smtplib, asyncio, importlib`); `FORBIDDEN_DYNAMIC` `:35` = `{__import__, import_module, eval, exec}`. `os`, `tempfile` and `pathlib` are not forbidden. |
| ARCHITECTURE §6.3 "O_EXCL (a second writer of the same seq loses)" | **WRONG for D42-05's naming.** With the state in the file name, two writers of the same sequence with different states both win (measured; Pitfall 1). |

## Architectural Responsibility Map

This is a library phase with no browser, server or database tier. The tiers below are the repository's own layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Manifest / event / journal-entry construction and canonical bytes | Pure core (`run_service_chain.py`) | Contract (three schemas) | D42-07/08: builders are pure; the schemas document them and are proven to agree |
| Chain and journal verification | Pure core | — | Operates on bytes handed in; no read of its own, so it is testable with planted tuples |
| Current-state derivation | Pure core (`run_service_lifecycle.derive_state`) | Pure core (chain) | IN41-04: the chain passes the entered states after event 0001 |
| Store-root refusal (protected, planning, repo root, absent, link) | Impure (`run_service_store.py`) | — | Needs `stat`/`realpath`/`lstat`; D42-03 copy of the demo3 walk |
| Exclusive atomic publish | Impure | — | `mkstemp`/`fsync`/`os.link` (D42-06) |
| Acceptance (manifest then R, V, A) and journaling of refusals | Impure | Pure core (`evaluate_request`, builders) | The store calls the pure decision, then writes |
| Purity, network, clock, no-delete and closure enforcement | Test gates | — | SC5 precedent: gates in the same plan as their module |
| Shard assignment | Governance data (`tests/suite_shards.json`, `tests/suite_estimates.json`) | — | D40-12 |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib `hashlib`, `json`, `re`, `typing`, `__future__` (+ `datetime` arriving through `run_service_request`) | 3.12.10 (venv, measured) | `run_service_chain.py` | D42-08: built from the request/lifecycle closure plus the stdlib they already use; measured closure in § Pattern 1 |
| Python stdlib `os`, `tempfile`, `pathlib` | 3.12.10 | `run_service_store.py` | The exact primitives of the copied precedents (`os.link`, `os.fsync`, `tempfile.mkstemp`, `os.path.realpath`, `os.lstat().st_reparse_tag`) |
| `jsonschema` `Draft202012Validator` | already installed (tests only; Phase 41 measured 4.26.0) | Schema agreement tests | D42-10; tests only, never imported by either module |
| `_winapi.CreateJunction` | CPython 3.12 private, Windows | Junction plants in tests | The precedent's own helper (`test_demo3_fixture_run_seal.py:112-119`) |

### Supporting (test-side, imported, never copied)
| Helper | Location | Purpose |
|--------|----------|---------|
| `import_closure` | `tests/test_aa4_launcher_purity.py:104` | Exact-closure pin for both modules |
| `network_reach_problems`, `FORBIDDEN_TOPS`, `DISCOVERY_TOKENS` | `tests/test_demo2_layer_confinement.py:65, :34, :55` | Network sweep and its planted controls |
| `discovery_token_hits`, `outcome_token_hits` | `tests/test_run_service_gates.py:51, :60` | Token sweeps (importable from a new test file) |
| `clock_reads`, `CLOCK_CALLS` | `tests/test_run_service_authorization.py:787, :782` | Clock-read AST gate for the new modules |
| `open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems` | `tests/demo3_schema_checks.py` | Schema closedness |
| `hygiene.real_evidence_state` / `tree_state` | `tests/demo3_fixture_run_hygiene.py` | Real-tree no-change check pattern (`:846`) |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Copying the demo3 walk (D42-03, locked) | Importing `demo3_fixture_run.output_refusal` | Rejected by ruling: pulls jsonschema and the collector chain into the closure |
| `os.fdopen(fd, "wb")` for the temporary write | `os.write(fd, ...)` loop + `os.fsync(fd)` + `os.close(fd)` | `os.write` avoids any `"w"`-mode literal in the store, so the SC3 AST gate needs no mode carve-out. Recommended; see Open Question 1 |
| `oneOf` variants in the event schema | Nullable `terminal_record_sha256`/`reason_code` that are always present | Nullable fields "permit" null on every kind, and D42-14/15 say the other kinds *forbid* the field. `oneOf` encodes "forbids" as absence. Recommended: `oneOf` |

**Installation:** none. No package is installed in this phase.

## Package Legitimacy Audit

No external package is installed or added in this phase. Both modules use the standard library only. `jsonschema` is already installed and is used by tests, as in Phase 41.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | — | — | — | — | not run (nothing to install) | — |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
caller (Phase 43 -m entry; Phase 42 tests)
   |  request, authorization, consumed_ids(frozenset), now(str), hayes_code_commit(40-hex),
   |  store_root, repository_root   (all injected; nothing read from cwd/__file__/env/clock)
   v
[store_root_refusal]  -- first match --> STORE_ROOT_UNDER_PROTECTED_TREE | _UNDER_PLANNING |
   |                                     _IS_REPOSITORY_ROOT | _ABSENT | _IS_A_LINK   (nothing created)
   | None
   v
[clock / ledger caller errors]  -- now not a UTC instant / ledger not a frozenset --> raise (no write)
   v
[run_service_request.evaluate_request]  (pure, Phase 41)
   |-- code ------------------------------------------+
   | None (accepted)                                  v
   v                                        [chain.journal_entry_for]  stage from code tuples,
[chain.manifest_for] (pure)                  sha256(canonical_text(submitted)), auth id or null,
   |                                          previous = last entry sha or GENESIS
   v                                                  v
[store: mkdir runs/<run_id>/events]        [store: exclusive publish journal/NNNNNN-<CODE>.json]
   v                                                  (no runs/ dir, nothing consumed)
[store: exclusive publish manifest.json] --exists--> STORE_RECORD_EXISTS (first file unchanged)
   v
[chain.event_for RECEIVED, prev = sha(manifest)] -> publish events/0001-RECEIVED.json
[chain.event_for VALIDATED, prev = sha(0001)]   -> publish events/0002-VALIDATED.json
[chain.event_for AUTHORIZED, prev = sha(0002)]  -> publish events/0003-AUTHORIZED.json
   v
[store.read_run] -> (manifest bytes, ((name, bytes), ...) sorted by name)
   v
[chain.verify_chain] -> () intact | ((code, seq), ...)
   v
[chain.current_state] -> derive_state(entered[1:]) when entered[0] == RECEIVED
```

### Recommended Project Structure
```
src/hayes_verify/
├── run_service_chain.py        # NEW, pure: builders, record bytes, digests, verify_chain, verify_journal, current_state
└── run_service_store.py        # NEW, impure: root refusal chain, exclusive publish, accept/journal/append, read-back
schemas/
├── run_service_manifest.schema.json        # NEW, closed
├── run_service_event.schema.json           # NEW, closed oneOf of three variants
└── run_service_journal_entry.schema.json   # NEW, closed
tests/
├── test_run_service_chain.py         # NEW: builders, schema agreement, SC2 planted controls, journal verifier
├── test_run_service_chain_gates.py   # NEW: exact closure, first-party allowlist, clock gate, sweep membership
├── test_run_service_store.py         # NEW: root refusals + legs, SC1, acceptance, SC4 journal, SC3 no-new-file
└── test_run_service_store_gates.py   # NEW: SC3 AST no-delete/no-overwrite + planted controls, closure, clock
```
Names avoid every reserved prefix (`aa4_`, `demo1b_`, `stream_`, `portfolio_`) and every Phase 15 token. They must not contain `one_run` (Pitfall 9 of Phase 41: `tests/test_d8_closure_records.py` `rglob("*one_run*")`).

### Pattern 1: Exact-closure pin for the pure module (not `assert_pure`)
**What:** `assert_pure` allows only `{__future__, typing}` (`test_aa4_launcher_purity.py:50`), so pin the chain module the way `tests/test_run_service_request_gates.py:27-42` pins the request module: an exact set of tops, no dynamic site, planted controls, and a separate AST check of the first-party imports.

**Measured (venv 3.12.10, `import_closure` on the prototypes in the scratch copy):**
```
run_service_lifecycle  tops ['__future__', 'typing']                                                  dynamic []
run_service_request    tops ['__future__', 'datetime', 'hashlib', 'json', 're', 'typing']             dynamic []
run_service_chain      tops ['__future__', 'datetime', 'hashlib', 'hayes_verify', 'json', 're', 'typing']   dynamic []
run_service_store      tops ['__future__', 'datetime', 'hashlib', 'hayes_verify', 'json', 'os', 'pathlib', 're', 'tempfile', 'typing']   dynamic []
```
**Proposed pins:**
- `CHAIN_TOPS = {"__future__", "typing", "json", "hashlib", "re", "datetime", "hayes_verify"}`.
- `CHAIN_FIRST_PARTY = {"hayes_verify.run_service_lifecycle", "hayes_verify.run_service_request"}`, checked by an AST walk of the chain module's own `Import`/`ImportFrom` nodes (the shape of `test_the_request_module_imports_no_first_party_module`, `:79-90`). This is needed because the `hayes_verify` top admits any first-party module whose own imports add no new top: a typing-only first-party module would pass the tops check alone.
- `STORE_TOPS = CHAIN_TOPS | {"os", "tempfile", "pathlib"}`, with `STORE_FIRST_PARTY = {"hayes_verify.run_service_chain", "hayes_verify.run_service_request", "hayes_verify.run_service_lifecycle"}` (whichever the store names directly). Pinning the impure side exactly also catches a later `shutil`, `subprocess` or `demo3_fixture_run` import.

`import_closure` matches `FORBIDDEN_CALLS` by bare name or attribute name (`:139-142`), so the chain module must not call `re.compile` (it is `compile`), `open` or `print`. Use `re.fullmatch(pattern, value)`. The `hayes_verify/__init__.py` holds only `__all__ = []`, so following it adds nothing.

### Pattern 2: The root refusal chain, copied and extended (D42-01..04)
**What:** A first-match `(CODE, predicate_name)` chain whose predicates are looked up in `globals()` at call time (`run_service_request.py:241-247`, `demo3_fixture_run.py:690-697`), so each leg can be disarmed in memory with `monkeypatch.setattr(store, "<predicate>", lambda *a, **k: True)`.

**Recommended order** (copies demo3's protected-before-absent ordering; every check is a pure read):
1. `STORE_ROOT_UNDER_PROTECTED_TREE`: text check (case-folded `realpath` parts prefix against `<repo>/evidence`, `<repo>/generated`) → not-local check (share, `\\?\UNC\`, no drive letter) → identity walk over the two forms (`absolute()` and `realpath`) and their parents (`st_dev`, `st_ino`; `st_ino == 0` refuses). A non-path argument refuses. This is demo3's `:593-649` verbatim.
2. `STORE_ROOT_UNDER_PLANNING`: the same walk over `(".planning",)`.
3. `STORE_ROOT_IS_REPOSITORY_ROOT`: folded `realpath` parts equal, **or** `(st_dev, st_ino)` equal.
4. `STORE_ROOT_ABSENT`: `Path(store_root).is_dir()` false.
5. `STORE_ROOT_IS_A_LINK`: `os.path.islink` **or** `os.lstat().st_reparse_tag == 0xA0000003` on `Path(store_root).absolute()` (the writer's `_is_reparse_link`, `:149-162`).

**Measured with the prototype** (fake repository under scratch, then the real repository root, read-only):

| Spelling | Result |
|---|---|
| nested / equal `evidence`, equal / nested `generated`, `EVIDENCE/x`, `Generated`, `docs/../evidence/x`, relative `evidence/demo1a_runs/x` and `docs/../generated/x` (cwd = fake root) | `STORE_ROOT_UNDER_PROTECTED_TREE` |
| `.planning`, `.planning/phases/x`, `.PLANNING/x`, relative `.planning/x` | `STORE_ROOT_UNDER_PLANNING` |
| repo root, `docs/..`, relative `.` | `STORE_ROOT_IS_REPOSITORY_ROOT` |
| junction → `evidence`; through a junction → repo root → `evidence` | `STORE_ROOT_UNDER_PROTECTED_TREE` |
| junction → `.planning` | `STORE_ROOT_UNDER_PLANNING` |
| junction → repo root | `STORE_ROOT_IS_REPOSITORY_ROOT` (fires before the link code) |
| junction → ordinary dir; directory symlink → ordinary dir (symlinks are creatable on this machine) | `STORE_ROOT_IS_A_LINK` |
| `\\localhost\C$\...\evidence`; any share spelling, even of an ordinary directory; a share-spelled repository root | `STORE_ROOT_UNDER_PROTECTED_TREE` (not decidable, refused, as demo3) |
| absent path; sibling `evidence_notes` absent | `STORE_ROOT_ABSENT` |
| `docs` inside the fake repo; sibling `evidence_notes` present; directory outside the repo | `None` (accepted) |
| store_root `42`; repository_root `None` | `STORE_ROOT_UNDER_PROTECTED_TREE` |
| REAL `evidence`, `generated`, `evidence/demo1a_runs`, `EVIDENCE` | `STORE_ROOT_UNDER_PROTECTED_TREE` |
| REAL `.planning` / REAL root | `STORE_ROOT_UNDER_PLANNING` / `STORE_ROOT_IS_REPOSITORY_ROOT` |
| REAL `src`, `.pytest-temp`, `.git` | `None` (accepted: outside the ruled refusal set; see Open Question 4) |

### Pattern 3: `verify_chain` with one code per planted defect
**What:** Judge gaps, reorders and duplicates on the *set and order* of the content sequence numbers. Judge links and transitions only between events whose sequence numbers are consecutive and both present. A single planted defect then yields a single code, which lets SC2 assert exact tuples.

**Measured on the prototype** (four-event log R, V, A, C):
```
clean                     ()
removed #2                (('CHAIN_EVENT_MISSING', 2),)
reordered 2<->3           (('CHAIN_EVENT_REORDERED', 2),)
altered #2 (instant)      (('CHAIN_EVENT_ALTERED', 2),)
manifest bytes changed    (('CHAIN_MANIFEST_MISMATCH', 1),)
second 0002-BLOCKED file  (('CHAIN_EVENT_DUPLICATED', 2),)
R, CONSUMED               (('CHAIN_TRANSITION_ILLEGAL', 2),)
V, A (no RECEIVED first)  (('CHAIN_TRANSITION_ILLEGAL', 1),)
R, V, A, BLOCKED, CONSUMED (('CHAIN_TRANSITION_ILLEGAL', 5),)   # nothing leaves a final state
R, R                      (('CHAIN_TRANSITION_ILLEGAL', 2),)
altered LAST event        ()        <-- limit, Pitfall 2
truncated tail            ()        <-- limit, Pitfall 2
```
A first version that walked positions instead reported `MISSING` + `REORDERED` + `ILLEGAL` for a single swap. Prefer the set-based form.

### Pattern 4: Stage and authorization id for the journal (D42-20)
`evaluate_request` returns only `str | None` (`:448-459`). The stage is the membership of the code:
- stage 1 ↔ `REQUEST_REFUSAL_CODES` (`:231`, 12 codes);
- stage 2 ↔ `PROFILE_REFUSAL_CODES` (`:238`, 3);
- stage 3 ↔ `AUTHORIZATION_DEFECT_CODES` (`:426`, 5, i.e. `AUTHORIZATION_REFUSAL_CODES[1:]`).

`SVC_CLOCK_INSTANT_INVALID` is the first stage-3 code but is a *caller error* by P41-03 (module docstring `:27`), and a journal entry cannot carry an invalid `entered_at_utc`. `evaluate_request` also raises `TypeError` for a non-frozenset ledger before any stage. Recommendation: both are raised by the store before anything is written, never journaled (Open Question 2). All 21 refusal codes match `SVC_[A-Z0-9_]{1,60}`; the longest is 34 characters (measured).

The authorization id "when one was present and well-formed" is most naturally the request's `run_authorization_id` when the request is a `dict` and the value matches `AUTHORIZATION_ID_PATTERN` (`:60`). The authorization record's own `authorization_id` is the other candidate. They differ exactly in the `SVC_AUTHORIZATION_ABSENT` mismatch case (`:340-350`). [ASSUMED] This needs confirming (Open Question 3).

### Anti-Patterns to Avoid
- **An existence pre-check instead of the link.** `demo1b_run` says it: "`os.link` is the enforcement". A pre-check may be added for the fork case (Pitfall 1), but the link still has to fail closed.
- **A status file or a `current_state` field.** D41-11: state is only ever `derive_state` over the log.
- **Discovering the repository root from `__file__` or the cwd** (D42-04, T-1-28).
- **`with ... as monkeypatch:`** anywhere in a test (the consumption sweep refuses it). Use the `monkeypatch` fixture parameter, or `pytest.MonkeyPatch.context() as <other_name>` as `test_demo3_fixture_run_seal.py:157` does.
- **On-disk disarm legs.** Disarm in memory with `monkeypatch.setattr` on the module attribute (project memory: the classifier denies on-disk disarms).
- **Editing `tests/test_run_service_gates.py` to add the new stems.** Its glob already sweeps them. Assert membership in a new gates file instead, so the only existing-file edits stay the three ruled ones.

## Developer-stop inventory (D42-09: "any other pinned assertion ... is a new developer stop")

**Method.** The same method as Phase 41: a scratch copy of the working tree (no `.git`, no `../ems`), first as-is (baseline) and then with the two prototype modules, the three prototype schemas, one prototype test file, and that file added to shard-6 and the estimates. All 89 test files that glob, walk or list `src/`, `schemas/` or `tests/` were run in each copy and the failure sets compared.

**Result (measured 2026-10-18, venv 3.12.10, `PYTHONPATH=<copy>/src`, `-p tests.aa4_suite_netblock`):**

| Copy | Summary line |
|---|---|
| Baseline (no prototypes) | `415 failed, 2263 passed, 193 errors in 616.97s` |
| With prototypes | `416 failed, 2264 passed, 193 errors in 630.34s` |

The only node that moved from green to red is `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` (`:1132: assert 56 == 54`), which is the ruled D42-09 tripwire. No node moved from red to green. The prototype test file's tests passed: the passed count is 2263 - 1 + 2. Separately, `tests/test_run_service_store.py` (prototype) together with `tests/test_suite_shard_partition.py`, with the file on shard-6 and an estimate entry, gave `13 passed in 15.17s` in the copy.

**Pins beyond D42-09 that the new modules, schemas or a new shard-6 test file turn red: none found.** Among the swept files that stayed green: `test_run_service_gates.py` (the new stems join its glob), `test_run_service_request_gates.py`, `test_run_service_pins.py` (`run_service_*` is outside the 45), `test_demo1a_profile_boundaries.py`'s other tests (routing exemptions, consumer arms), `test_demo0_component_discovery.py`, `test_demo0_authority_record.py`, `test_demo3_seam_isolation.py`, `test_demo3_debt_seam_and_schema.py`, `test_demo1b_consumption_record.py`, `test_stream_phase_governance.py`, `test_stream_identity_authority.py`, the `test_portfolio_*` files, `test_aa4_suite_offline.py`, `test_aa4_suite_lint.py`, `test_suite_shard_partition.py`, `test_suite_shard_six_tools.py`, and `test_governance_coverage_phase_seven_security.py`.

**Caveat.** The copy has no `.git` and no `../ems`, so 607-608 nodes fail identically in both copies. Those nodes cannot show a regression either way. Among them are the HEAD-tree manifest pin, the line-length gate (`git ls-files`) and the git-reading DEMO-0 provenance tests. The standing real-repository runs (`tests/test_demo0_*.py` in the background after the first module, then the post-commit nodes) still apply. The tripwire figure was also confirmed from disk in the real tree: 73 non-`__init__` modules minus 19 `demo1a_*` = 54. That 73 includes the untracked Wave 2D `src/hayes_verify/evaluator_registry.py`.

**Ruled edits a plan makes (not stops):**
1. `tests/test_demo1a_profile_boundaries.py:1132` `54` → `55` (chain plan) → `56` (store plan). Add `"run_service_chain.py"` and `"run_service_store.py"` (with the `.py` suffix) to `new_since_phase_23` (19 → 21 names). Leave `:1135` `== 35` untouched. Add one docstring paragraph after `:1104` citing D42-08/D42-09 and the date, in the Phase 41 paragraph's style.
2. `tests/suite_shards.json`: add each new test file to shard-6's `files`, sorted (`test_suite_shard_six_tools.py:178` asserts sorted). Do not change `collected`/`seconds`; Phase 41 changed only `files` (`git show 8c093f6f78`). The recorded shard-6 `collected` (1735) must stay ≥ the AST floor (`test_suite_shard_partition.py:392`). Each new file adds its `test_*` function count to the floor, and 1735 leaves a large margin.
3. `tests/suite_estimates.json`: one entry per new file, entries sorted by path, `summary_line` exactly `"N passed in X.XXs"` from the file's own single run (`test_suite_shard_six_tools.py:186-263`).

**Process traps (not pins, but they turn a test red):**
- `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` compares the working manifest with the HEAD tree. It is red for any manifest file not yet committed, so judge it only after the commit.
- `tests/test_lint_line_length_regression.py` sees tracked `.py` files only (`git ls-files`), with a 100-column limit and the E501 carve-out set pinned at 16. Run it after the commit. JSON schemas are not gated: `schemas/run_service_request.schema.json` already has a 105-column line.
- `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` rule 4 forbids editing `src/`, `schemas/` and existing `tests/` files. Every dispatch prompt must name the exceptions: new `src/` and `schemas/` files (D42-08/D42-10), the tripwire (D42-09) and the two manifest files (D40-12).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Canonical bytes / digests | A new `json.dumps` call | `run_service_request.canonical_text(...).encode("utf-8")` | D42-07: one serializer for every digest |
| Request identity / run id | A new digest | `request_digest`, `run_id_for` | D41-01/02 |
| Legality and current state | A second transition table | `lifecycle.is_legal`, `derive_state(entered[1:])` | D41-12; IN41-04 |
| UTC instant validation | A regex | `is_utc_instant` | D42-13; calendar-valid, unlike a pattern |
| Protected-tree walk | A fresh design | A faithful copy of `demo3_fixture_run.py:572-687` plus the writer's `_normalised`/`_strip_extended_prefix`/`_is_reparse_link` | The CR37-C1 share/identity cases took review rounds to close; a fresh design reopens them |
| Exclusive publish | `open(path, "x")` or a rename | `mkstemp(dir=parent)` + fsync + `os.link` + temp removal | D42-06; rename overwrites on POSIX and `os.replace` overwrites everywhere |
| Closure / network / token / clock gates | New AST walkers | `import_closure`, `network_reach_problems`, `discovery_token_hits`, `outcome_token_hits`, `clock_reads` (imported) | "imported, not copied" is itself tested (`test_run_service_gates.py:75`) |
| Schema closedness | New checks | `demo3_schema_checks` helpers | D42-10 |

**Key insight:** every hard part of this phase is already solved and certified in the tree. The risk is in the copy, not the design. Each copied predicate needs a leg test proving it is load-bearing, and its tests need the precedent's exact spellings.

## Runtime State Inventory

Not a rename/refactor/migration phase. Omitted.

## Common Pitfalls

### Pitfall 1: An exclusive name does not make an exclusive sequence number
**What goes wrong:** `os.link` refuses `0002-VALIDATED.json` when it exists, but `0002-BLOCKED.json` is a different name and publishes beside it (measured: both names coexist; NTFS is case-insensitive, so `0001-received.json` *does* collide with `0001-RECEIVED.json`). The same applies to journal entries `000002-<CODE>.json`.
**How to avoid:** The append function reads the directory, refuses unless `verify_chain` is `()`, computes `next = last + 1`, refuses if any name starts with `f"{next:04d}-"`, then publishes. `verify_chain` reports `CHAIN_EVENT_DUPLICATED` for a fork it is handed. The remaining race between listing and linking needs two concurrent writers; v6.0 has none. Record it as an `accept` row and leave it to Phase 44's crash matrix.
**Warning signs:** a test that plants a second writer at the same sequence and expects `STORE_RECORD_EXISTS`. It will get success.

### Pitfall 2: A backward chain cannot see its tail
**What goes wrong:** Deleting the last event, or rewriting it, leaves `verify_chain` at `()` (measured). Also, the chain has no key: anyone who can write the files can recompute every digest.
**How to avoid:** SC2's removed and altered plants target a *middle* event (e.g. #2 of four). State both limits in the module docstring and as `accept` threat rows. A head anchor (the terminal record citing the last pre-final event, or a later record citing the head) belongs to Phase 43 and is not invented here.
**Warning signs:** a planted "removed" control that deletes the last file and asserts a finding. It fails, or is "fixed" by special-casing.

### Pitfall 3: `open_object_problems` forbids optional properties
**What goes wrong:** Every object node needs `additionalProperties: false` **and** `sorted(required) == sorted(properties)` (`demo3_schema_checks.py:107-119`). A single event object with optional `terminal_record_sha256`/`reason_code` fails it.
**How to avoid:** Use a `oneOf` of three closed object variants keyed by an `entered_state` enum or const. The prototype passes all four helpers, and `Draft202012Validator` rejects SEALED + `reason_code` and RECEIVED + `terminal_record_sha256` (measured). The root node has no `type`, so `schema_object_nodes` sees only the three variants (and nested objects). For the journal's optional authorization id, `{"type": ["string","null"], "pattern": ...}` passes `unconstrained_string_pointers`, because the pattern is present (measured).

### Pitfall 4: The schema pattern is laxer than `is_utc_instant`
**What goes wrong:** The instant pattern accepts Feb 30, 24:00, second 61, month 00, and so on. `is_utc_instant` refuses them. An agreement test that asserts equality on those cases fails.
**How to avoid:** Declare the seven hand-stricter cases explicitly, as WR41-03 ruled for the authorization schema ("Declare all seven"). Reuse the same seven values for `entered_at_utc` in the event and journal schemas.

### Pitfall 5: `request_record_sha256` equals `request_digest` for a sorted request
**What goes wrong:** Stage 1 forbids unknown fields, so a stage-1-valid request differs from its identity only in control-id order. With `APPROVED_CONTROL_IDS` (already sorted) the two digests are equal (measured `True`). A test asserting they are "different inputs" would be vacuous.
**How to avoid:** Keep both fields (D42-18 binds both). Prove the distinction with a request whose `control_ids` are shuffled: the request digest is unchanged and the record digest differs.

### Pitfall 6: `__pycache__` and the in-repository basetemp break a naive "no new file" test
**What goes wrong:** `pyproject.toml:28` sets `--basetemp=.pytest-temp`, so `tmp_path` is **inside the repository**. A first import during the test can also write a new `__pycache__/*.pyc`.
**How to avoid:** The SC3 listing excludes the top-level `.git`, `.venv`, `.pytest-temp`, `.pytest_cache` and every `__pycache__` directory. It snapshots before and after a full scenario: refusals against the real root, an accepted run, a second manifest write, a journal entry, all under `tmp_path`. It then asserts equality, and adds a negative control: a planted file in a stand-in tree is reported. Measured cost: 4,573 entries in 0.24 s per listing. Also assert `hygiene.real_evidence_state()` and an equivalent `.planning` state are unchanged, in the shape of `:846`.

### Pitfall 7: Junction leftovers in `.pytest-temp`
**What goes wrong:** A junction left behind under `.pytest-temp` broke whole-repository walkers in Phase 31 (project memory).
**How to avoid:** Register every junction and symlink a test makes, and `os.rmdir` it in an autouse teardown (`test_demo3_fixture_run_seal.py:61-77`). `os.rmdir` on a junction removes the link and not its target.

### Pitfall 8: The tokens a new module must not spell
- Phase 15 discovery tokens, anywhere in file text, comments and docstrings included: `applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`. Watch for `run_evaluation` inside an identifier such as `run_evaluation_*`.
- Outcome tokens, equality on any string constant: `PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`, `NOT_APPLICABLE`. Also no names `CONTROL_OUTCOMES`/`RESOLVED_OUTCOMES`/`UNRESOLVED_OUTCOMES`. `FAILED` and `BLOCKED` are fine (measured: the lifecycle module holds them and passes).
- The profile-boundaries consumer arms (`test_demo1a_profile_boundaries.py:814-839`): no constant containing `DEMO_1A_APPROVED_` + `SUPPORTED_CONTROL_PROFILE` or `DEMO_1A_PROFILE_` + `CANDIDATE`, no constant equal to the profile schema name or to `R0`/`R2`/`R2P`/`R3`/`R4`, and no consumer names such as `APPROVED_PROFILE_PATH`.
- Schema property names: `name_shape_problems` bans the substrings `score|grade|rating|percent|pct|ratio|rate|compli|certif|verdict|summary|tally`. `rate` hides inside `generated`, `separate`, `iterate`, `accurate`. The prototype names pass.
- Tests: no `CONSUMPTION`+`.json`, `AUDIT`+`.md` or `demo1b-`+`riskmvp-` fragments; no `with ... as monkeypatch:`; no `import` of `test_demo1b_*` modules; no path containing `one_run`; no authorization id starting `FIXTURE-NOT-A-GRANT-`. Stand-in ids such as `RSA-TEST-0001` are fine.
- `record_kind` constants must not be `AUTHORIZATION_OF_RECORD` (DEMO-0 discovery item 14). The prototype uses `RUN_SERVICE_MANIFEST`, `RUN_SERVICE_EVENT`, `RUN_SERVICE_JOURNAL_ENTRY`.

### Pitfall 9: The guard and the dispatch template
Every command uses `./.venv/Scripts/python.exe`. There is no `--basetemp`, no concurrent pytest (check `ps -W | grep -i venv | grep -ic "pytho[n]"` prints `0`), and anything over a minute runs via `run_in_background`. The `tests/test_demo0_*.py` sweep (about 77 min) runs in the background after the first module lands. Commits use explicit paths only. `CLAUDE.md` and `tests/demo3_run_request_draft.py` carry the developer's uncommitted edits, and the porcelain count at research time is **268**.

## Code Examples

All examples were run as prototypes in the scratch copy (`C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\5f8d684a-bd92-459a-bd20-1c7ba785ea51\scratchpad\proto\`). They are patterns to adapt, not final code.

### Exclusive publish without a `"w"` literal (recommended form, pending Open Question 1)
```python
# Pattern source: demo1a_assessment_package_writer.py:280-374, demo1b_run.py:252-294 (copied, not imported)
def _publish_exclusive(data: bytes, *, record_path: Path) -> None:
    try:
        fd, tmp_name = tempfile.mkstemp(prefix=".record-", suffix=".tmp", dir=record_path.parent)
    except OSError as exc:
        raise StoreRefusedError(STORE_WRITE_FAILED, "could not create a temporary file") from exc
    try:
        try:
            view = memoryview(data)
            while view:
                view = view[os.write(fd, view):]
            os.fsync(fd)
        finally:
            os.close(fd)
        try:
            os.link(tmp_name, record_path)          # FileExistsError: the name exists
        except FileExistsError as exc:
            raise StoreRefusedError(STORE_RECORD_EXISTS, record_path.name) from exc
        except OSError as exc:                      # never a rename/replace fallback
            raise StoreRefusedError(STORE_WRITE_FAILED, "could not publish") from exc
    finally:
        _remove_temporary(tmp_name)                 # the one os.unlink site (Open Question 1)
```
`mkstemp` returns a binary, `O_EXCL` descriptor. `os.write` on it does no newline translation.

### Event schema shape that passes all four closedness helpers
```json
{"$schema": "https://json-schema.org/draft/2020-12/schema",
 "$id": "https://hayes-verify.local/schemas/run_service_event.schema.json",
 "$defs": {"hex64": {"type": "string", "pattern": "^[0-9a-f]{64}$"}, "...": "..."},
 "oneOf": [
   {"type": "object", "additionalProperties": false,
    "required": ["record_kind","run_id","sequence","entered_state","entered_at_utc","previous_sha256"],
    "properties": {"entered_state": {"type": "string",
                   "enum": ["RECEIVED","VALIDATED","AUTHORIZED","CONSUMED","ACQUIRING","EVALUATING"]}, "...": {}}},
   {"type": "object", "...": "SEALED const + terminal_record_sha256"},
   {"type": "object", "...": "BLOCKED|FAILED enum + terminal_record_sha256 + reason_code ^SVC_[A-Z0-9_]{1,60}$"}]}
```
The full prototype is `...\scratchpad\proto\schemas\run_service_event.schema.json`; the manifest and journal prototypes sit beside it.

### Manifest builder (D42-18)
```python
def manifest_for(request: dict, authorization: dict, *, hayes_code_commit: str) -> dict:
    if request_contract.check_request(request) is not None:
        raise ValueError("request refused at stage 1")
    if request_contract.check_profile_and_control_set(request) is not None:
        raise ValueError("request refused at stage 2")
    if re.fullmatch(request_contract.COMMIT_SHA_PATTERN, hayes_code_commit) is None:
        raise ValueError("hayes_code_commit is not 40-hex")
    identity = request_contract.identity_of(request)
    return {
        "record_kind": MANIFEST_RECORD_KIND,
        "run_id": request_contract.run_id_for(request),
        "request_digest": request_contract.request_digest(request),
        "request_record_sha256": sha256_hex(record_bytes(request)),
        "authorization_record_sha256": sha256_hex(record_bytes(authorization)),
        "profile_document_sha256": identity["profile_digest"],   # == APPROVED_PROFILE_DIGEST after stage 2
        "ems_authority_pin": identity["ems_authority_pin"],
        "control_ids": identity["control_ids"],                  # sorted, 21
        "target_repository": identity["target_repository"],
        "commit_sha": identity["commit_sha"],
        "hayes_code_commit": hayes_code_commit,
    }
```

### Current state from a verified log (IN41-04)
```python
def current_state(events: tuple[tuple[str, bytes], ...]) -> str | None:
    entered = tuple(json.loads(data.decode("utf-8"))["entered_state"] for _name, data in events)
    if entered[:1] != (lifecycle.RECEIVED,):
        return None
    return lifecycle.derive_state(entered[1:])   # derive_state(("RECEIVED",)) is None; derive_state(()) is RECEIVED
```
Measured: R,V,A → `AUTHORIZED`; R,V,A,BLOCKED → `BLOCKED`; the full happy path → `SEALED`.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| `run_id = "SVC-" + request_digest[:16]` (ARCHITECTURE §6.3) | Full 64-hex digest (D41-02) | Phase 41 | Run directories are 68 characters long. Measured in-repo event path ≈ 188 characters, under 260, and `LongPathsEnabled = 1` on this machine |
| `events/0001-REQUESTED.json` (research) | `events/NNNN-<STATE>.json` with the nine D41-09 states | D42-11 | The identity map; no translation table |
| "O_EXCL means a second writer of a seq loses" (research) | False with the state in the name | Measured here | Append must check the sequence prefix (Pitfall 1) |

**Deprecated/outdated:** `aa4_run_record_sink.serialize_record` as the serializer (D42-07 routes all bytes through `canonical_text`).

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | D42-08's "no `unlink`" was meant to cover record paths, not the temporary name D42-06 requires removed | Open Question 1 | The SC3 gate is either unwritable or vacuous; it needs a ruling either way |
| A2 | `SVC_CLOCK_INSTANT_INVALID` and the non-frozenset `TypeError` are raised, not journaled | Pattern 4 | If they are meant to be journaled, the journal needs an entry with no valid instant, which D42-20 does not allow |
| A3 | The journal's authorization id is the request's `run_authorization_id` | Pattern 4 | The `SVC_AUTHORIZATION_ABSENT` mismatch case records a different id |
| A4 | A genesis of `"0" * 64` is acceptable | Code shape | None functional (planner's discretion by D42-19) |
| A5 | Tail truncation and last-event alteration may be accepted in Phase 42 and left to Phase 43 | Pitfall 2 | If the developer reads SC2 as covering the tail, a head anchor is needed now |
| A6 | Store tests run well inside shard-6's headroom (recorded 2923.06 s of a 3600 s ceiling) | Validation | Re-measured at the closing six-shard run (Q11) |

## Open Questions (RESOLVED: R42-01..05, 42-RULINGS-RESEARCH.md)

1. **D42-06 temporary-name removal vs D42-08 "no `unlink`" (developer stop).**
   - What we know: D42-06 requires "removal of the temporary name". Both precedents remove it with `os.unlink` (`demo1a_assessment_package_writer.py:319`, `demo1b_run.py:255`), and write it through `os.fdopen(fd, "wb")`. D42-08's SC3 AST test lists "no `unlink`" and "no `"w"`/`"a"` open of a record path".
   - What's unclear: whether the `unlink` ban admits the one temporary-name removal. The "wb" question disappears if the store writes with `os.write`.
   - Recommendation to put to the developer: (A, recommended) the AST gate allows exactly one `os.unlink` call site, inside `_remove_temporary`, whose argument is its own parameter; and `_remove_temporary` has exactly one caller, which passes the second element of `tempfile.mkstemp`'s return value. Planted controls show that an `unlink` of any other name, a second `unlink` site, `os.remove`, `Path.unlink`, `shutil.rmtree`, `os.replace`, `os.rename`, `Path.write_bytes`/`write_text` and an `open(..., "w"/"a"/"+")` each go red. (B) Drop the temporary file: `os.open(final, O_CREAT|O_EXCL|O_WRONLY|O_BINARY)`. That has no `unlink`, but it changes D42-06, and a crash leaves a partial file at the final name.
2. **Clock code and ledger type at the journal (confirm).** Recommendation: raise both before any write. The journal's `reason_code` enum is then the 20 codes `REQUEST_REFUSAL_CODES + PROFILE_REFUSAL_CODES + AUTHORIZATION_DEFECT_CODES`.
3. **Which authorization id the journal records (confirm).** The request's `run_authorization_id` (recommended) or the record's `authorization_id`.
4. **Roots under `.git/`, `src/`, `tests/` (inform).** These are accepted by the ruled refusal set (measured). The developer rejected "anywhere in the repository" because `tmp_path` lives under the in-repo `.pytest-temp`. No action unless the developer wants `.git` added, which would be a new ruling.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv interpreter `./.venv/Scripts/python.exe` | everything | ✓ | 3.12.10 | — |
| `os.link` on NTFS (same volume as `.pytest-temp`) | D42-06 | ✓ | measured: `FileExistsError` errno 17 / winerror 183; first bytes kept; `st_nlink` 1 after temp removal | — |
| `tempfile.mkstemp(dir=...)` | D42-06 | ✓ | — | — |
| `_winapi.CreateJunction` | junction plants | ✓ | `Path.is_junction()` True, `os.path.isjunction` True, `os.path.islink` **False**, `st_reparse_tag` `0xa0000003` (measured) | — |
| Directory symlinks | symlink plant | ✓ (measured creatable) | `os.path.islink` True, `is_junction` False | Treat uncreatable as a skip, as `:411-416` does |
| `\\localhost\C$` share | share plants | unknown in-session | — | `test_a_share_spelling...` precedent has a blind-text fallback branch (`:1088-1095`) |
| Long paths | 68-char run ids | ✓ | `LongPathsEnabled = 1`; in-repo event path ≈ 188 | — |
| `jsonschema` | agreement tests | ✓ | (Phase 41: 4.26.0) | — |

**Missing dependencies with no fallback:** none.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (venv), with plugin `-p tests.aa4_suite_netblock` |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`); no conftest |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_chain.py tests/test_run_service_chain_gates.py tests/test_run_service_store.py tests/test_run_service_store_gates.py` |
| Full suite command | Orchestrator only: the governed six-shard run (about 5.5 h); never by a planner or executor |

### Phase Requirements → Test Map
| Req / SC | Behavior | Test Type | Proposed test (file::function) | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| LIFE-02 / SC1 | Second manifest write refused; first byte-identical | unit (tmp_path) | `test_run_service_store.py::test_a_second_manifest_write_is_refused_and_the_first_is_unchanged` | ❌ Wave 0 |
| LIFE-02 / SC1 | Manifest binds every D42-18 input; builder ≡ schema with planted cases | unit | `test_run_service_chain.py::test_the_manifest_binds_every_ruled_input`, `::test_the_manifest_builder_agrees_with_its_schema` | ❌ |
| LIFE-02 | Record digest ≠ request digest for shuffled control ids (Pitfall 5) | unit | `test_run_service_chain.py::test_the_request_record_digest_is_not_the_identity_digest` | ❌ |
| LIFE-02 / D42-17 | Acceptance writes manifest then R, V, A, chained; `current_state` AUTHORIZED | unit (tmp_path) | `test_run_service_store.py::test_an_accepted_request_writes_the_manifest_then_three_chained_events` | ❌ |
| LIFE-03 / SC2 | Clean log `()`; removed / reordered / altered (middle event) each give exactly their own code; manifest mismatch; illegal transition; duplicate sequence | unit | `test_run_service_chain.py::test_verify_chain_reports_each_planted_defect_with_its_own_code` | ❌ |
| LIFE-03 | The tail limit is stated and pinned (last-event change → `()`) | unit | `test_run_service_chain.py::test_the_tail_limit_of_the_chain_is_pinned` | ❌ |
| LIFE-03 / D42-14/15 | Final events need `terminal_record_sha256`; BLOCKED/FAILED need `reason_code`; others forbid both; builder ≡ event schema; WR41-03-style hand-stricter instants declared | unit | `test_run_service_chain.py::test_the_event_builder_agrees_with_its_schema` | ❌ |
| LIFE-03 / D42-11 | Event map is the identity; no outcome token | unit + gate | `test_run_service_chain.py::test_the_event_kinds_are_exactly_the_nine_states`; `test_run_service_chain_gates.py::test_the_new_modules_spell_no_discovery_or_outcome_token` | ❌ |
| LIFE-03 | Append refuses a fork at an existing sequence, an illegal transition and a non-intact log | unit (tmp_path) | `test_run_service_store.py::test_append_refuses_a_fork_an_illegal_step_and_a_broken_log` | ❌ |
| LIFE-04 / SC3 | Each root refusal on its exact spellings (ten variants, relative, junction, share, `.planning`, repo root, absent, link) with the real repository root | unit (tmp_path + real root, read-only) | `test_run_service_store.py::test_store_root_refusals_on_every_spelling` | ❌ |
| LIFE-04 | Each refusal code has exactly one load-bearing leg (in-memory disarm) | unit | `test_run_service_store.py::test_each_root_check_is_load_bearing` (parametrized), `::test_every_root_code_has_exactly_one_leg` | ❌ |
| LIFE-04 / SC3 | A test run leaves no new file in the repository (named test), with a negative control | integration (real tree listing, 0.24 s) | `test_run_service_store.py::test_a_store_test_run_leaves_no_new_file_in_the_repository` | ❌ |
| LIFE-04 / SC3 | AST: no delete or overwrite in the store module, with planted controls (shape per Open Question 1) | gate | `test_run_service_store_gates.py::test_the_store_offers_no_delete_and_no_overwrite`, `::test_the_no_delete_gate_fires_on_planted_modules` | ❌ |
| LIFE-04 / D42-04 | `store_root`/`repository_root` are required keyword-only parameters (`inspect.signature`) | unit | `test_run_service_store.py::test_the_roots_are_required_keyword_arguments` | ❌ |
| LIFE-05 / SC4 | A stage-1/2/3 refusal appends exactly one journal entry, creates no `runs/`, consumes nothing | unit (tmp_path) | `test_run_service_store.py::test_each_refusal_stage_appends_one_journal_entry_and_no_run` | ❌ |
| LIFE-05 / SC4 | A rewrite of a past entry is refused at write time; the journal verifier reports missing / reordered / altered / genesis mismatch | unit | `test_run_service_store.py::test_a_past_journal_entry_cannot_be_rewritten`; `test_run_service_chain.py::test_verify_journal_reports_each_planted_defect` | ❌ |
| LIFE-05 / D42-20 | Entry holds no request body; sha256 for malformed JSON values; builder ≡ schema | unit | `test_run_service_chain.py::test_a_journal_entry_holds_the_refusal_and_never_the_body` | ❌ |
| D42-08 | Chain closure exactly `CHAIN_TOPS` + first-party allowlist; planted impure plants fire | gate | `test_run_service_chain_gates.py::test_the_chain_closure_is_exactly_the_declared_set`, `::test_the_exact_set_check_fires_on_planted_impure_modules` | ❌ |
| D42-08 | Store closure exactly `STORE_TOPS`; both stems in the network sweep | gate | `test_run_service_store_gates.py::test_the_store_closure_is_exactly_the_declared_set`, `::test_both_new_modules_are_in_the_network_sweep` | ❌ |
| D42-13 | No clock read in either module (imported `clock_reads`, with plants) | gate | `test_run_service_chain_gates.py::test_the_new_modules_read_no_clock` | ❌ |
| D42-09 | Tripwire at 55, then 56 | existing | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | ✅ (ruled edit) |
| D40-12 | Every new file on shard-6, with an estimate | existing | `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py::test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` | ✅ |

Estimated runtime: each new file runs in under 5 s (Phase 41's files: 0.23-1.56 s; the store files add real `stat`/junction work and two 0.24 s listings). The four together run in about 10-20 s.

### Sampling Rate
- **Per task commit:** the quick run command above, plus `tests/test_run_service_gates.py tests/test_run_service_request_gates.py tests/test_demo1a_profile_boundaries.py`.
- **Per plan merge:** all `tests/test_run_service_*.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py`, `tests/test_demo1b_consumption_record.py`, `tests/test_demo3_fixture_run_seal.py`. **After the commit:** `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` and `tests/test_lint_line_length_regression.py`. Run all of it in the background (the seal file is long).
- **Phase gate:** all `tests/test_demo0_*.py` in the background (about 77 min; fails only on `EXPECTED_FAILED_IDS`), then the orchestrator's governed six-shard run before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `tests/test_run_service_chain.py`: LIFE-02/03/05 pure behaviour and schema agreement
- [ ] `tests/test_run_service_chain_gates.py`: D42-08 closure, D42-13 clock, token sweeps
- [ ] `tests/test_run_service_store.py`: LIFE-02/04/05 impure behaviour, SC3 no-new-file
- [ ] `tests/test_run_service_store_gates.py`: SC3 AST no-delete/no-overwrite (blocked on Open Question 1)
- [ ] shard-6 and estimate entries for each (D40-12)
- No framework install. No conftest: the junction teardown fixture lives in `test_run_service_store.py` itself.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | No identity in this phase |
| V3 Session Management | no | — |
| V4 Access Control | yes (filesystem confinement) | The root refusal chain (D42-01..04); exclusive create; no delete/overwrite |
| V5 Input Validation | yes | Phase 41's `evaluate_request`; closed schemas; `is_utc_instant`; the `SVC_*` reason pattern |
| V6 Cryptography | yes (integrity digests only) | `hashlib.sha256` from the stdlib; no keys, no hand-rolled hashing |
| V8 Data Protection | yes | The journal stores a digest, never the request body (D42-20) |
| V12 Files and Resources | yes | `mkstemp` `O_EXCL`, `os.link`, link/junction/share refusal, no write outside the run or journal dirs |

### Draft STRIDE register (every `mitigate` row names its enforcing check; `create` = a task in the module's own plan creates it)

| ID | Category | Threat | Disposition | Mitigation Plan (enforcing check) |
|----|----------|--------|-------------|-----------------------------------|
| T-42-01 | Tampering | A second manifest write overwrites the first | mitigate | `test_run_service_store.py::test_a_second_manifest_write_is_refused_and_the_first_is_unchanged` (create, store plan) asserts `STORE_RECORD_EXISTS` and byte equality |
| T-42-02 | Tampering | A middle event is removed, reordered or altered | mitigate | `test_run_service_chain.py::test_verify_chain_reports_each_planted_defect_with_its_own_code` (create, chain plan), exact tuples |
| T-42-03 | Tampering | The manifest is swapped under an intact log | mitigate | Same test, the `CHAIN_MANIFEST_MISMATCH` row |
| T-42-04 | Tampering | The last event is removed or altered (tail) | accept | A backward chain cannot see its head; no head record exists before Phase 43. Pinned as a known limit by `::test_the_tail_limit_of_the_chain_is_pinned`, so a later fix is visible |
| T-42-05 | Tampering | A writer who controls the files recomputes the whole chain | accept | No secret key is in scope in v6.0; the chain is tamper-evidence against naive edits only; stated in the module docstring |
| T-42-06 | Tampering | A fork: a second event at an existing sequence with a different state | mitigate | `test_run_service_store.py::test_append_refuses_a_fork_an_illegal_step_and_a_broken_log` (create) and the `CHAIN_EVENT_DUPLICATED` row of the SC2 test |
| T-42-07 | Tampering | A concurrent fork in the race between listing and linking | accept | v6.0 runs one process; Phase 44 owns the crash/concurrency matrix (Q11) |
| T-42-08 | Elevation of Privilege | The store root lands in `evidence/`, `generated/`, `.planning/` or the repository root under some spelling | mitigate | `test_run_service_store.py::test_store_root_refusals_on_every_spelling` (create), with the `:378`/`:1062` spellings and the real root |
| T-42-09 | Elevation of Privilege | A copied root predicate is silently vacuous | mitigate | `::test_each_root_check_is_load_bearing` and `::test_every_root_code_has_exactly_one_leg` (create), in-memory disarm |
| T-42-10 | Tampering | A test run leaves a file in the repository | mitigate | `test_run_service_store.py::test_a_store_test_run_leaves_no_new_file_in_the_repository` (create), with a negative control |
| T-42-11 | Tampering | The store gains a delete or overwrite primitive | mitigate | `test_run_service_store_gates.py::test_the_store_offers_no_delete_and_no_overwrite` plus `::test_the_no_delete_gate_fires_on_planted_modules` (create; final shape per Open Question 1) |
| T-42-12 | Information Disclosure | The journal stores a request body | mitigate | `test_run_service_chain.py::test_a_journal_entry_holds_the_refusal_and_never_the_body` (create), plus `additionalProperties: false` in `run_service_journal_entry.schema.json` with its agreement test |
| T-42-13 | Repudiation | A refusal leaves no trace, or a past entry is rewritten | mitigate | `test_run_service_store.py::test_each_refusal_stage_appends_one_journal_entry_and_no_run`, `::test_a_past_journal_entry_cannot_be_rewritten`, `test_run_service_chain.py::test_verify_journal_reports_each_planted_defect` (create) |
| T-42-14 | Tampering | A refused request creates a run or consumes an authorization | mitigate | `::test_each_refusal_stage_appends_one_journal_entry_and_no_run` asserts the store tree after refusal is exactly `journal/` plus one entry, with no `runs/` |
| T-42-15 | Tampering | The pure module reaches I/O, the network, a process or a clock | mitigate | `test_run_service_chain_gates.py::test_the_chain_closure_is_exactly_the_declared_set`, `::test_the_exact_set_check_fires_on_planted_impure_modules`, `::test_the_new_modules_read_no_clock` (create); `tests/test_run_service_gates.py::test_every_run_service_module_closure_is_network_free` (exists; glob includes both) |
| T-42-16 | Spoofing | The repository root or the Hayes commit is discovered rather than injected (T-1-28) | mitigate | `test_run_service_store.py::test_the_roots_are_required_keyword_arguments` (create); the store closure pin excludes `subprocess` (`test_run_service_store_gates.py::test_the_store_closure_is_exactly_the_declared_set`, create); a manifest test asserts two different injected `hayes_code_commit` values are bound verbatim |
| T-42-17 | Tampering | A new module spells a discovery or outcome token and reclassifies a DEMO-0 component | mitigate | `tests/test_run_service_gates.py::test_service_modules_spell_no_discovery_token_and_no_outcome_token` (exists; globbed); `tests/test_demo0_*.py` background run after the first module (command) |
| T-42-18 | Tampering | A task edits a pinned assertion beyond D42-09 | mitigate | Per commit: `git show --name-status --format= HEAD` lists only the plan's files, and the only modified pre-existing files are `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json`, `tests/suite_estimates.json`; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` prints `EXIT=0` after each commit |
| T-42-19 | Tampering | A schema is not closed, or drifts from its builder | mitigate | Per schema: `open_object_problems == []`, `unconstrained_string_pointers == []`, `name_shape_problems == []`, `discovery_id_problems == []`, and `Draft202012Validator` agreement with planted cases (create, in `test_run_service_chain.py`) |
| T-42-20 | Tampering | Junction leftovers break whole-repository walkers | mitigate | The autouse teardown fixture in `test_run_service_store.py` (create) `os.rmdir`s every registered link; checked by the no-new-file test's listing, which records links |

## Sources

### Primary (HIGH confidence): read or executed from source, 2026-10-18
- `src/hayes_verify/run_service_request.py` (whole file), `run_service_lifecycle.py` (whole file), `demo3_fixture_run.py` (`:1-120`, `:560-761`), `demo1a_assessment_package_writer.py` (`:52-376`), `demo1b_run.py` (`:225-340`), `demo1a_contracts.py` (`:270-290`), `demo0_component_discovery.py` (`:185-440`), `__init__.py`
- `tests/test_run_service_gates.py`, `test_run_service_request_gates.py`, `test_run_service_pins.py` (`:1-80`), `test_run_service_authorization.py` (`:755-836`), `test_aa4_launcher_purity.py` (`:40-200`), `test_demo2_layer_confinement.py` (`:1-100`), `test_aa4_suite_offline.py` (`:311-326`), `demo3_schema_checks.py` (`:1-182`), `test_demo1a_profile_boundaries.py` (`:814-874`, `:1040-1180`), `test_demo3_fixture_run_seal.py` (`:13-470`, `:830-1110`), `demo3_fixture_run_hygiene.py`, `test_aa4_run_record_sink.py` (`:125-145`), `test_demo3_fixture_run_entry.py` (`:100-127`), `test_demo1b_consumption_record.py` (`:640-700`, `:780-830`, `:1160-1200`), `test_suite_shard_partition.py`, `test_suite_shard_six_tools.py` (grep), `test_lint_line_length_regression.py` (grep), `suite_shards.json`, `suite_estimates.json`, `pyproject.toml`, `.gitignore`
- `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` (rules 4-15); `41-RESEARCH.md`, `41-REVIEW.md` (IN41-04, IN41-07), `41-RULINGS-WR.md`; `v6.0-MILESTONE-START-RULINGS.md` (Q10-Q12); `research/v6.0/FEATURES.md` (`:86-125`), `ARCHITECTURE.md` (`:262-304`)
- Executed with `./.venv/Scripts/python.exe` (3.12.10): NTFS `os.link`/`mkstemp`/junction/symlink/case probe; prototype closures through the real `import_closure`; the four schema helpers and `Draft202012Validator.check_schema` on the prototypes; the prototype `verify_chain` planted controls; the root refusal matrix against a scratch fake repository and the real root (read-only); a whole-repository listing timing; the long-path registry value; and the scratch-copy runs of the 89 walking test files with and without the prototypes

### Secondary / Tertiary
- None. No web source was needed; the domain is this repository's own code.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH. Stdlib only; closures measured.
- Architecture: HIGH. Every precedent read; prototypes ran through the real gates.
- Pitfalls: HIGH for the measured ones (fork, tail, schema closedness, path/listing); MEDIUM for the share-form availability in a test session.
- Developer-stop inventory: see the measurement block (HIGH for the swept files; the git-dependent tests in the copy cannot show a regression either way).

**Research date:** 2026-10-18
**Valid until:** 2026-11-17, or earlier if `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json`, any `run_service_*` module or any gate file named here changes before planning
