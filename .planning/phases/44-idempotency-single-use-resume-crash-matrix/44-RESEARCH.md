# Phase 44: Idempotency, Single Use, Resume & Crash Matrix - Research

**Researched:** 2026-10-24
**Domain:** Pure-Python run service (`run_service_*` modules): write-once consumption ledger, duplicate and resume handling, table-driven crash matrix. No external dependency.
**Confidence:** HIGH for everything read or measured in this session (source line numbers, pins, sweeps, the 74 s baseline). MEDIUM for the recommended designs, which are within CONTEXT's Claude's Discretion. Every `[ASSUMED]` item is listed in the Assumptions Log.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

On 2026-10-24 the developer selected D44-01..D44-19 at the orchestrator's own AskUserQuestion in the main session. Each question was its own call. The verbatim selections and every option offered are in `44-DISCUSSION-LOG.md`. No subagent sat between any question and its answer.

The rationale text below paraphrases each option as it was offered; none of it is the developer's own words. "(Recommended)" marks the orchestrator's recommendation, and selecting it is the developer's ruling. Every selection in this phase was the recommended option. No free-text notes were given.

#### Consumption boundary
- **D44-01 Consumption is a write-once ledger record keyed by authorization id.**
  - The file is `<store_root>/consumed/<authorization_id>.json`. It is published by the existing D42-06 exclusive `os.link` publish, so a second consumption of the same id fails with `STORE_RECORD_EXISTS` whichever `run_id` attempts it.
  - At-most-once (IDEM-03) is therefore enforced by the filesystem name and must be shown by a named test, not argued from the identity and scope checks.
  - The CONSUMED event stays as the lifecycle step (D41-09). This supersedes D43-03's "consumption is a CONSUMED event only".
  - It adds one directory to the D42-05 layout. The store's docstring layout list and its link-free component walk (CR42-01) must cover `consumed/`.
- **D44-02 The ledger record is written first and is the consumption boundary.**
  - The order is ledger record, then CONSUMED event.
  - A crash between the two leaves a ledger record with no event. The next invocation treats the authorization as spent and never re-runs it (D44-13).
  - The design accepts that a crash can lose a run and refuses any path that double-spends.
- **D44-03 The store reads its own ledger.**
  - A new store function (name at planner discretion, e.g. `read_consumed_ids`) builds the `frozenset` from `consumed/` file names. Each record's content is checked against its name.
  - A malformed or mismatched ledger file is refused with its own store code and is never skipped.
  - The entry, and so the `-m` command, calls it in place of the `frozenset()` it passes today (`src/hayes_verify/run_service_entry.py:1007`).
  - `run()` keeps its `consumed_ids` argument (D41-08, D43-03), so fixture tests still inject the set. The `run()` signature does not change.
- **D44-04 The ledger record is a minimal closed record.**
  - Its fields are `record_kind` `RUN_SERVICE_CONSUMPTION_RECORD`, `schema_version`, `authorization_id`, `run_id`, `manifest_sha256` and an injected `consumed_at_utc`.
  - It has one new closed schema under D41-14, at `schemas/run_service_consumption_record.schema.json` or the planner's equivalent name.
  - The authorization body is never stored, as with D42-20.
  - Records are not chained to one another; the exclusive name per id is the enforcement.

#### Duplicate handling
- **D44-05 The duplicate check runs before request evaluation.**
  - As soon as a request passes stage 1 (shape, `check_request`), its `run_id` is computed. If `runs/<run_id>/` exists, the duplicate path is taken: no journal entry, no evaluation, no write.
  - This holds even when the authorization has since expired or is now in the ledger. Otherwise `submit_request` (`run_service_store.py:696`) would journal the duplicate, which is a new record and so forbidden by IDEM-02.
  - A request that fails stage 1 has no identity and is refused and journaled as today (D42-19/20).
  - When the existing run is unsealed, the duplicate check hands over to resume (D44-09) or recovery (D44-13/14).
- **D44-06 A duplicate ignores the supplied authorization.**
  - Identity is the request alone (D41-01). The run already exists, so the duplicate path returns the existing record without reading the supplied authorization.
  - The `-m` command still requires `--authorization`, which this path does not use.
  - Resume is different: it re-reads and re-verifies the authorization (D44-10/11).
- **D44-07 A duplicate of a sealed run gives the same answer under a new submission token.**
  - The envelope carries the existing `run_id`, `terminal_state`, `terminal_record_sha256` and `package_sha256`, read from the sealed files.
  - `submission` takes a new token, `RUN_EXISTS` or the planner's equivalent without a success-shaped word (`demo1a_contracts.py:303`).
  - The exit code is the original outcome's: 0, 30 or 31 (D43-17).
- **D44-08 The duplicate path verifies the stored run, read-only, before returning.**
  - It runs `verify_chain` over the manifest and events, and checks that the final event cites the terminal record's sha256 and the terminal record cites the package's.
  - If anything is not intact, it returns `STORE_LOG_NOT_INTACT` with exit 33 and writes nothing.
  - The SC2 byte-identical-store test covers both the intact and the not-intact outcome.

#### Resume rules
- **D44-09 Resume is implicit on resubmission.**
  - Running the same command with the same request continues an unsealed run that has no ledger record. There is no new flag and no separate entry point.
  - "What the next invocation does" (IDEM-06) is therefore the ordinary command, and the crash matrix has a single next-invocation column.
- **D44-10 Drift at resume seals BLOCKED.**
  - Resume re-verifies every binding the manifest holds (D42-18, D43-02): the request digest and the request record sha256, the authorization record sha256, the profile digest, the EMS triple, the 21 control ids, the target and commit, the Hayes code commit, and the fixture corpus digest.
  - The first difference seals the run BLOCKED under a new SVC code (`SVC_RESUME_INPUT_CHANGED` or the planner's equivalent), with the differing binding as its `cause_code`. Nothing is consumed.
  - BLOCKED is final (Q10). Trying again needs a new authorization, and so a new identity.
  - SC4's planted drift control changes one input and shows the seal.
- **D44-11 Resume re-checks the authorization at the resume-time `now` and the current ledger.**
  - A closed window, or an id now present in the ledger, seals the run BLOCKED with the existing expired or already-consumed code. Nothing is consumed.
  - This keeps IDEM-03's rule that an expired authorization cannot start a run, because consumption has not happened yet.
- **D44-12 Any pre-consumption state is resumable.**
  - A crash inside `submit_request` can leave a manifest with zero, one or two of RECEIVED, VALIDATED and AUTHORIZED. Resume reads the log, re-verifies the chain, and appends whichever of the three are missing before carrying on.
  - A manifest with no events is resumable too.
  - Every crash point before the ledger record therefore has one next action, continue, and the matrix asserts it row by row.

#### Crash matrix and recovery
- **D44-13 After consumption, the next invocation seals FAILED and does not re-run.**
  - A run that has a ledger record but no terminal record is sealed FAILED under a new SVC code (`SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` or the planner's equivalent). `stopped_at` is the last entered state (D43-11).
  - If the crash landed between the ledger record and the CONSUMED event, CONSUMED is appended first so the fold stays legal (FAILED only after CONSUMED, D41-10).
  - Nothing is acquired or evaluated again, and the authorization stays spent (Q10).
  - IDEM-05's "resume after consumption is refused" is this seal; SC4's after-consumption leg asserts it.
  - This closes T-43-12 (a store refusal mid-run left the run unsealed) on the next invocation.
- **D44-14 A late crash finishes from what is durable.**
  - If `terminal.json` exists without its final event, the final event that cites it is appended. A record is never rewritten (D42-06), so it cannot be re-sealed.
  - If `package.json` exists without a terminal record, the package is re-verified by rebuilding it from the manifest-bound inputs, as `replay` does (D43-05). If the bytes match, the run is sealed SEALED from that package; otherwise it is sealed FAILED with the D44-13 interrupted code.
  - No second package is ever written, and no run ends FAILED beside a valid package.
- **D44-15 The crash set is both sides of every publish.**
  - Every exclusive publish on the run path gets two rows: just before the `os.link`, when only a temp file exists, and just after it.
  - The publishes are the manifest, RECEIVED, VALIDATED, AUTHORIZED, the ledger record, CONSUMED, ACQUIRING, EVALUATING, the package, the terminal record and the final event, about 22 rows. The planner derives the exact list from source.
  - The completeness test counts the publishes in a clean run through a counting store seam and requires one row per side per publish. Dropping a row, or adding a publish without a row, fails it (SC5).
  - A stray `.record-*.tmp` is residue the next invocation ignores and never deletes. The store's only removal stays `_remove_temporary` of its own temp name (R42-01).
  - Each row asserts the on-disk residue and the next invocation's action. No row may yield a second consumption or an accepted run without a terminal outcome.
- **D44-16 Crashes are in-process, and acquisition goes through a counting seam.**
  - The crash is a test-only `BaseException` subclass raised at boundary N from the store's publish seam. Neither the Phase 43 `except Exception` (`run_service_entry.py:789`) nor any store handler catches it.
  - It is injected the way existing tests rebind seams: looked up through `globals()` at call time and rebound with `monkeypatch.setattr`, never `with ... as monkeypatch:`.
  - SC5's "counting fixture transport" is, in this phase, a counting stand-in at the acquisition seam (`demo3_fixture_run.build_document`, called at `run_service_entry.py:734`). Every row asserts its call count across the crash and the next invocation: at most one acquisition in total, and zero once the run is consumed.
  - Phase 45 places the real fetch seam behind the same counter.

#### Pinned tests, modules and exit codes
- **D44-17 Exactly three pinned Phase 43 assertions may be superseded.**
  - `tests/test_run_service_entry.py:645-646` in `test_a_second_seal_is_refused` (`:609`).
  - `tests/test_run_service_entry.py:1073-1074` in `test_the_pre_run_applicability_check_is_load_bearing` (`:1034`).
  - `tests/test_run_service_command.py::test_the_command_passes_an_empty_consumed_set` (`:717`, asserting at `:752`). It is replaced by a test that the command reads the ledger (D44-03).
  - The first two are re-pointed to assert the duplicate path: the new submission token, the original exit code and a byte-identical store. Edits are additive where possible, and each plan cites this ruling.
  - The T-43-12/52 tests stay byte-unchanged, because they assert only what happens within a single invocation: `test_an_exception_before_consumption_is_not_caught` (`:1096`), `test_a_store_refusal_mid_run_leaves_the_run_unsealed_with_exit_33` (`:1131`) and `test_a_store_refusal_while_sealing_reaches_exit_33` (`:1155`).
  - The orchestrator found these three sites by grep. Any other pinned assertion a plan finds it must edit is a new developer stop.
- **D44-18 One new pure module, `src/hayes_verify/run_service_recovery.py`.**
  - It holds a total decision table: given what is on disk (manifest, events, ledger record, package, terminal record), return the next action. The actions include duplicate, resume, seal FAILED interrupted and finish the seal. A totality test covers every state.
  - Its exact import closure is the planner's to propose and pin, with a planted impure module as the negative control (the D43-15 pattern).
  - The ledger record builder and checker go in `run_service_chain`, the ledger publish and read in `run_service_store`, and `run_service_entry` wires them together.
  - The tripwire goes 58 -> 59 (`tests/test_demo1a_profile_boundaries.py:1148`) in the module's commit, following D42-09, D43-15 and P41-01. The commit adds the module name to `new_since_phase_23`, leaves `outside - new_since_phase_23 == 35` unchanged, and adds one docstring paragraph citing this ruling.
  - The module falls under the `run_service_*` network sweep and the clock-read gate, and the entry-closure env-read gate must still hold.
- **D44-19 The D43-17 exit-code table does not change.**
  - A drift BLOCKED seal exits 30, an interrupted FAILED seal 31, a finished seal its own state's code, a duplicate its original outcome's code, and a malformed or mismatched ledger file is a store refusal at 33.
  - The new SVC codes join D43-12's closed code-to-state table, and its completeness test covers them.
  - The table-disjointness test is unchanged.

### Claude's Discretion
- Exact names of the new SVC codes, the store's ledger-read and ledger-refusal codes, the submission token and the recovery actions. They must be UPPER_SNAKE, spell no `CONTROL_OUTCOMES` token (D41-09) and no success-shaped word, and pass every `tests/test_demo0_*.py`.
- Field names and the `$id` of the consumption-record schema within D44-04, closed under D41-14.
- How the recovery table encodes on-disk state, provided it is pure and total.
- Plan count and waves. The precedent is strictly sequential waves, because every plan edits the shard manifest and the estimates file and only one pytest process runs at a time.

### Deferred Ideas (OUT OF SCOPE)
- **Concurrent invocations on one store** were not discussed. The exclusive ledger name gives a single winner, but no concurrency test is in scope.
- **An explicit `--resume` flag**, a **chained ledger**, **a recovery exit code** and **refusing a duplicate on an authorization mismatch** were each offered and not selected.

(Also out of scope per CONTEXT `<domain>`: Phase 45 - the live entry, retained responses, the real fetch seam and the six-shard re-measurement; Phase 46 - the closing gate. D41-01/02 identity is tested here, not changed.)
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| IDEM-01 | Identity derives from every field the run decision reads and from no volatile field; a named test changes each bound field, shows same identity across two submissions at different times | § Pattern 1. `identity_of` (`run_service_request.py:277-294`) has exactly the six `REQUEST_FIELDS` (`:39-46`); Phase 41 already has `test_each_identity_member_changes_the_digest` (`tests/test_run_service_request.py:735`) but no end-to-end two-times test and no planted-volatile control. |
| IDEM-02 | Duplicate returns existing record; no new record, no second consumption, no other side effect | § Pattern 2 (duplicate path), § Architecture diagram, `read_run` as the existence probe (`run_service_store.py:614-626`), the counting seam proves zero publishes. |
| IDEM-03 | Consumed at most once by a write-once record; expired or consumed authorization cannot start a run; blocked run consumes nothing | § Pattern 3 (ledger), `_publish_exclusive` `os.link` (`:403`), stage-3 order `EXPIRED` before `ALREADY_CONSUMED` (`run_service_request.py:415-422`). |
| IDEM-04 | BLOCKED and FAILED final; a further attempt is a new request with a new identity; a failed run's authorization is spent | § Pattern 3 and § Pattern 4; `run_authorization_id` is an identity member (`:293`); lifecycle has no transition out of a final state (`run_service_lifecycle.py:46-61`). |
| IDEM-05 | Resume only before consumption; re-verifies every manifest digest; refuses on a change | § Pattern 4 (manifest drift compare against `chain.manifest_for`, `run_service_chain.py:174-212`); the field table in § Manifest bindings. |
| IDEM-06 | Crash matrix at every write boundary; residue and next action asserted; no second consumption, no run without outcome | § Pattern 5, the 22-row table in § Crash matrix, § Pitfall 3 (in-process fidelity). |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

| # | Directive | What it means for Phase 44 plans |
|---|-----------|----------------------------------|
| C1 | Every `mitigate` row of a `<threat_model>` names its executable enforcing check (test name, schema constraint, command with assertion); otherwise `accept` with rationale. A gate the plan needs is created by a task in that same plan. | Use § Threat Seeds. Every `mitigate` row names a test that a task in the same plan creates. T-43-12 and T-43-52 each become a row whose check is a named crash-matrix test. |
| C2 | Human checkpoints are never satisfied by agent text and never auto-approvable. A partial ruling closes only what it named. | § Open Questions and the developer stops go to the developer. No plan may record an answer that was not given. |
| C3 | Invoke Python only as `./.venv/Scripts/python.exe`. | Every verify command. A PreToolUse guard (`scripts/claude_hooks/guard.py`) denies bare `python`. |
| C4 | Protected worktree: no `git clean/reset/stash/checkout --`; no `ruff check --fix`; lint only the files the task edits. | Executors revert by hand edit. Dispatch prompts name the hand-revert path. |
| C5 | § Scope: no live run, evidence, push, merge, dispatch. The v4.1 DEMO-1B amendment does not apply to v6.0. | Every store lives under `tmp_path`. |
| C6 | Code-review fallback over-scopes; pass explicit `--files`. | Review prompts list the phase files. |
| C7 | Absolute paths in verification commands. | Every check command. |
| C8 | Memory-derived rules (planner should repeat in dispatch prompts): never bind the names `monkeypatch` or `inspect` other than as a test parameter (`tests/test_demo1b_consumption_record.py` rule (u), shard 2); one pytest process at a time; background anything over 1 min; piped pytest exit code is `tail`'s; `.gitignore` is a pinned population path; CLAUDE.md and `tests/demo3_run_request_draft.py` carry the developer's uncommitted edits and are not Phase 44's. | Executor dispatch prompts. |

## Summary

Phase 44 puts three things on top of the Phase 41-43 run service: a write-once consumption ledger (`consumed/<authorization_id>.json`) in the store, a duplicate/resume/recovery path in `run()` driven by a new pure decision table (`run_service_recovery.py`), and a table-driven crash matrix. The building blocks all exist and were read in this session: `_publish_exclusive` (`run_service_store.py:383-409`) is the one write primitive, `chain.verify_chain` and `terminal.seal_problems` already judge a run's on-disk consistency, `_seal` already publishes terminal record then final event, and `chain.manifest_for` already recomputes every manifest binding.

Baseline measured today at HEAD `d7643fe6fc`: the eight run-service test files that Phase 44 touches or gates (`test_run_service_entry/command/entry_gates/terminal/terminal_gates/store_gates/gates`) give **207 passed in 74.11 s** [VERIFIED: pytest run this session]. `git diff --quiet -- pyproject.toml` exits 0.

Seven findings change how the phase must be planned (details in the sections named):

1. **The clean `run()` path has exactly 11 exclusive publishes** once the ledger exists (manifest, RECEIVED, VALIDATED, AUTHORIZED, ledger, CONSUMED, ACQUIRING, EVALUATING, package, terminal, SEALED event), so 22 rows. The refused-request journal write is a **twelfth publish that D44-15 does not list** (§ Crash matrix).
2. **Store line numbers 167, 200 and 317 are pinned** by `tests/test_run_service_entry_gates.py:116-118` (`MEASURED_LOCATION_SITES`). Any store edit above line 317 that changes the line count turns that gate red. All store additions must go below line 317 (best: the end of the file) and the layout-docstring edit must be line-neutral (§ Pitfall 1).
3. **Decisions D44-01..19 force edits to pinned assertions outside D44-17's three sites.** They are listed in § Pinned-Assertion Ledger. D44-17's last bullet makes any such edit a new developer stop, so this is stop **DS-1**. The sharpest case is **DS-1e**: the Phase 43 `LEDGER_LIMITATION` sentence (R43-13) says no ledger records consumption, which D44-01 makes false for new runs; it is a schema `const` (three places), a golden, a validator equality and test constants.
4. **D44-10 needs a `cause_code` on BLOCKED records, but the terminal schema pins BLOCKED `cause_code` to null** (`schemas/run_service_terminal_record.schema.json`, BLOCKED branch) and `CAUSED_CODES` lists only two FAILED codes (`run_service_terminal.py:93-95`). The schema reason-code enums are closed lists in the root and in all 21 rows of each branch.
5. **D44-11 says "the existing expired or already-consumed code"**, but the code-table test asserts the stop codes are disjoint from the stage-3 refusal codes (`tests/test_run_service_terminal.py:460-463`). Recommended resolution: a new BLOCKED reason with the existing code as its `cause_code` (DS-3).
6. **D44-14 (rebuild by `build_document`) collides with D44-16 ("at most one acquisition in total")** if the counter sits on `fixture_run.build_document` itself. Recommended resolution: two entry-level seams, `_acquire_document` (counted) and `_rebuild_document` (not counted), both calling `fixture_run.build_document` through the module attribute (§ Pitfall 4).
7. **SC3's wording "leave the store byte-identical" cannot hold literally** for a fresh refused request (D42-19 journals it) or for a resume that seals BLOCKED (it writes a terminal record). DS-2 asks the developer how the criterion is to be read.

**Primary recommendation:** Plan 8 strictly sequential plans (§ Recommended Plan Shape), put every store addition after line 317 and every new store/entry code under the existing first-match-chain and `globals()`-seam patterns, ask the developer DS-1/DS-2/DS-3 in one batch before plan 4 (terminal codes) is dispatched, and drive the crash matrix from a single `_publish_exclusive` wrapper that both counts and crashes.

## Architectural Responsibility Map

There is no browser, SSR or CDN tier. The tiers are the repository's own layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Consumption record build and validate (closed shape) | Pure core (`run_service_chain`) | Schema `schemas/run_service_consumption_record.schema.json` | D44-18: "The ledger record builder and checker go in `run_service_chain`". Chain closure `CHAIN_TOPS` already has json/hashlib/re/datetime. |
| Ledger publish, ledger read, `consumed/` link-free walk | Store (`run_service_store`) | Pure core for the record check | Only the store writes (D43-01); gates (a)-(g) apply. |
| Recovery decision table (what is on disk -> next action) | Pure core (`run_service_recovery`, new) | - | D44-18. No I/O; input is a closed dict of primitives. |
| Manifest drift compare (stored vs recomputed) | Pure core (`run_service_recovery`) | Entry recomputes via `chain.manifest_for` | A dict-to-dict compare needs no I/O; keeping it pure makes it table-testable. |
| Duplicate / resume / recovery orchestration, seals, envelopes | Impure entry (`run_service_entry`) | Store (every write) | D43-01 one write path; entry already owns `_seal`, `_envelope`, `exit_code_of`. |
| Ledger read for the `-m` command | Impure entry (`main`) | Store (`read_consumed_ids`) | D44-03: replaces `frozenset()` at `:1007`. |
| New SVC codes, `CAUSED_CODES`, reason enums | Pure core (`run_service_terminal`) | Terminal schema | D44-19: the closed table. |
| Crash injection and counting | Test only (wrapper over `store._publish_exclusive`; stand-in over the entry's acquisition seam) | - | D44-16. |

## Standard Stack

No new dependency is allowed (SVC-02; `pyproject.toml` stays byte-unchanged).

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| CPython stdlib (`json`, `hashlib`, `re`, `os`, `tempfile`, `pathlib`) | 3.12.10 [VERIFIED: `./.venv/Scripts/python.exe --version`] | Ledger record, store, entry | The exact closures `STORE_TOPS` / `CHAIN_TOPS` already allow. |
| `jsonschema` | 4.26.0 [VERIFIED: pip list] | Tests only (`Draft202012Validator`) | Every schema test uses it. Pure modules must not import it. |
| pytest | 8.4.2 [VERIFIED: pip list] | Tests | Project framework. |
| ruff | 0.16.3 [VERIFIED: pip list] | File-scoped lint only (C4) | Project lint. |

### Supporting (first-party, imported, never copied)
| Module | Use |
|--------|-----|
| `run_service_chain` | `record_bytes`, `sha256_hex`, `manifest_for`, `manifest_document`, `verify_chain`, `current_state`, `event_for`, `MANIFEST_FIELDS` (`:102-117`), `RUN_ID_PATTERN`, `REASON_CODE_PATTERN` |
| `run_service_lifecycle` | State constants, `FINAL_STATES`, `is_legal`. The recovery module's only first-party import (proposed). |
| `run_service_request` | `run_id_for`, `check_request`, `evaluate_request`, `AUTHORIZATION_ID_PATTERN` (`:60`), `is_utc_instant` |
| `run_service_terminal` | `seal_problems` (`:557`), `terminal_record_for`, `STATE_OF_CODE`, `CAUSED_CODES` |
| `run_service_store` | `read_run`, `read_sealed_files`, `append_event`, `publish_package`, `publish_terminal_record`, `StoreRefusedError`; plus the new ledger functions |
| Test helpers (import, never copy) | `import_closure`, `assert_pure` (`tests/test_aa4_launcher_purity.py`); `network_reach_problems`, `DISCOVERY_TOKENS` (`tests/test_demo2_layer_confinement.py`); `clock_reads` (`tests/test_run_service_authorization.py`); `closure_problems`, `first_party_imports`, `CHAIN_TOPS` (`tests/test_run_service_chain_gates.py`); `discovery_token_hits`, `outcome_token_hits`, `service_modules` (`tests/test_run_service_gates.py`); `environment_reads`, `BANNED_CALLS`, `record_mutation_problems`, `module_level_import_problems` (`tests/test_run_service_store_gates.py`); `open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems`, `canonical_text` (`tests/demo3_schema_checks.py`); fixtures `_case`, `_run`, `_sealed_state`, `_checker`, `_files_under`, `_listing`, `VALID_REQUEST`, `VALID_AUTHORIZATION`, `NOW` (`tests/test_run_service_entry.py`, `tests/test_run_service_authorization.py`) |

**Installation:** none. **Version verification:** versions above were read from the venv in this session.

## Package Legitimacy Audit

No external package is installed by this phase. `pyproject.toml` must stay byte-unchanged; `git diff --quiet -- pyproject.toml` exits 0 at HEAD `d7643fe6fc` [VERIFIED]. slopcheck was not needed.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | - | - | - | - | - | - |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

Flow of one invocation of the `-m` command after Phase 44. Boxes marked NEW are added by this phase. Numbers on a write are the 11 boundaries of the clean path.

```
argv -> main() -- parse, absolute paths, request/auth files, instant, commit ------------> exit 35
          |-- pinned applicability file, five bound files ---------------------------------> exit 34
          |-- NEW store.read_consumed_ids(roots)  (read-only; creates nothing)
          |        malformed / mismatched ledger file ---> STORE_LEDGER_* ---------------> exit 33
          v
        run(request, authorization, consumed_ids=<ledger set>, now, ...)   [signature unchanged]
          1. now must be a Z instant (ValueError, caller error)                 [unchanged :653]
          2. NEW stage-1 gate: check_request(request) is None ?
                no  -> fall through (no identity; journaled by submit_request as today)
                yes -> run_id = run_id_for(request); probe store.read_run(run_id)
                         STORE_RUN_ABSENT (no manifest) ---------------------> fresh path (3.)
                         other store refusal ------------------------------> envelope, exit 33
                         manifest present -> read events, sealed files, ledger record of
                                              request["run_authorization_id"] (read-only)
                                           -> run_service_recovery.decide(on_disk) -> action
                  RETURN_DUPLICATE   -> verify_chain + seal_problems + package sha (read-only)
                                        intact: envelope(submission=RUN_EXISTS, original state/exit)
                                        not intact: STORE_LOG_NOT_INTACT, exit 33       [writes 0]
                  RESUME             -> [publishes 2-4 if missing] -> drift compare + re-evaluate at
                                        resume `now` + ledger -> BLOCKED seal  OR  join the tail (5.)
                  SEAL_FAILED_INTERRUPTED -> [CONSUMED if missing] -> _seal(FAILED)
                  VERIFY_PACKAGE_THEN_SEAL -> _rebuild_document (uncounted) -> SEALED or FAILED
                  FINISH_SEAL        -> append final event citing the stored terminal.json
                  REFUSE_NOT_INTACT  -> STORE_LOG_NOT_INTACT, exit 33
          3. fixture digest (_acceptance_digest)            -> exit 35 if unreadable   [unchanged]
          4. _pre_run_applicability_refusal                 -> exit 34, nothing written [unchanged]
             store.submit_request:  manifest (1) RECEIVED (2) VALIDATED (3) AUTHORIZED (4)
                                    or ONE journal entry (12th publish) + exit 32
          5. tail shared by the fresh path and RESUME:
             read_run, bound-file checks, input checks ---> BLOCKED seal at AUTHORIZED  (terminal, event)
             NEW store.publish_consumption (5)  <- the consumption boundary (D44-02)
             append CONSUMED (6), ACQUIRING (7), EVALUATING (8)
             _acquire_document -> fixture_run.build_document  [counted]
             rechecks -> publish_package (9) -> _seal: terminal.json (10), final event (11)
```

### Recommended Project Structure
```
src/hayes_verify/
|-- run_service_chain.py      # + consumption record builder / checker (pure)
|-- run_service_store.py      # + publish_consumption, read_consumed_ids, read_consumption (below line 317)
|-- run_service_terminal.py   # + new SVC codes in the closed table (DS-1 gated)
|-- run_service_recovery.py   # NEW, pure: decide(), manifest_drift(), actions
|-- run_service_entry.py      # + duplicate/resume/recovery wiring; main reads the ledger
schemas/
|-- run_service_consumption_record.schema.json   # NEW, closed (D41-14)
tests/
|-- test_run_service_identity.py             # IDEM-01
|-- test_run_service_consumption.py          # record builder + schema (pure)
|-- test_run_service_ledger.py               # store ledger, CR42-01 'consumed', at-most-once
|-- test_run_service_recovery.py             # decision table totality
|-- test_run_service_recovery_gates.py       # closure pin, planted impure module
|-- test_run_service_duplicate.py            # IDEM-02, SC2
|-- test_run_service_resume.py               # IDEM-03/04/05, SC3/SC4
|-- test_run_service_crash_matrix.py         # IDEM-06, SC5
```

### Pattern 1: Identity tests (IDEM-01, SC1)
**What:** Reuse Phase 41's constants; add the two missing legs.
**Facts:** `identity_of` returns exactly the six `REQUEST_FIELDS` with sorted `control_ids` (`run_service_request.py:277-294`); `request_digest` and `run_id_for` call it through a plain module-global lookup (`:297-304`), so `monkeypatch.setattr(request_module, "identity_of", planted)` is observed.
**Existing coverage:** `tests/test_run_service_request.py:735-762` changes each member and asserts a different digest, and checks `_VOLATILE_WORDS` on the key names (`:721-739`). It does **not** (a) submit the same request twice at different `now` and compare run ids and stored manifests, or (b) plant a volatile member and show the check fails.
**Phase 44 adds (new file, leaving the old one byte-unchanged):**
```python
# Source: tests/test_run_service_request.py:735-762 (extended, not edited)
def test_the_identity_is_the_same_across_two_submissions_at_different_times(tmp_path):
    first = run(..., now="2026-10-24T12:00:00Z")   # fresh store each, same request
    second = run(..., now="2026-10-24T12:00:07Z")  # different instant
    assert first["run_id"] == second["run_id"] == request_contract.run_id_for(VALID_REQUEST)

def test_a_planted_volatile_identity_member_is_detected(monkeypatch):
    real = request_contract.identity_of
    def volatile(request):
        return dict(real(request), submitted_at_utc="2026-10-24T12:00:00Z")
    monkeypatch.setattr(request_contract, "identity_of", volatile)
    assert volatile_members(request_contract.identity_of(VALID_REQUEST)) != set()
```
The detector (`volatile_members`) is a pure function in the test file: a key whose `_`-split words meet `_VOLATILE_WORDS`, **plus** a behavioural leg (digest differs between two `now` values when the planted member carries `now`). Prove the detector load-bearing in memory (disarm by rebinding it to a no-op through the `monkeypatch` fixture, never `with ... as monkeypatch`).

### Pattern 2: Existence probe and duplicate path (IDEM-02)
**What:** The probe is `store.read_run(run_id=..., **roots)`. It returns `(manifest_bytes, events)` or raises `StoreRefusedError`; `STORE_RUN_ABSENT` is raised exactly when `manifest.json` is not a file (`run_service_store.py:451-458`). A run directory that exists without a manifest (crash before publish 1) therefore reads as "no run", and `submit_request` then proceeds: `_write_manifest` calls `mkdir(parents=True, exist_ok=True)` (`:558`) and publishes the manifest.
**Where it sits in `run()`** (`run_service_entry.py`): after the instant check (`:653-654`) and **before** `_acceptance_digest` (`:655`). Reasons, all measured:
- Before `:658` (`_pre_run_applicability_refusal`) because that copy returns `SVC_APPLICABILITY_NOT_BOUND` for changed records, and for a request `evaluate_request` refuses (expired, consumed) it returns None and then `submit_request` journals (`run_service_store.py:748-770`). A duplicate must do neither.
- Before `_acceptance_digest` because tests count calls of the `_fixture_manifest` seam (`_first_call_then`, `tests/test_run_service_entry.py:338-348`: "the clean manifest on its first call, then `later()`"). The probe must not call the fixture seam on the fresh path.
- Only stage 1 is needed: `run_id_for` requires `check_request(request) is None` (`identity_of` raises `ValueError` otherwise, `:279-281`). A request that fails stage 1 skips the probe and is journaled as today (D44-05).
**Precedence side effect (minor):** the probe calls `_require_root`, so a refused store root now surfaces (exit 33) before an applicability (34) or fixture (35) refusal for the same call. No existing test combines a bad store root with another refusal (`tests/test_run_service_entry.py:191`, `tests/test_run_service_command.py:207-225` use otherwise-valid inputs). `main()` still runs its own exit-34 file checks first, so a duplicate through the `-m` command still needs the pinned files intact; the library `run()` answers duplicates regardless. State this in the plan; no ruling needed.
**Read-only verification (D44-08):** `terminal.seal_problems(manifest_bytes, events, terminal_bytes, package_bytes)` (`run_service_terminal.py:557`) already checks chain intact, single final event last, citation equal, state/reason/instant/stopped_at/manifest binding and package presence. It does **not** check `record["package_sha256"] == sha256(package.json bytes)` (its docstring: "Only presence is judged here, never the package's content"). D44-08's "the terminal record cites the package's" therefore needs one extra equality, which belongs in the recovery module as a pure function over bytes.
**Envelope (D44-07):** `_envelope(submission=<RUN_EXISTS>, run_id=..., terminal_state=record["terminal_state"], terminal_record_sha256=sha256(terminal bytes), package_sha256=record["package_sha256"], reason_code=record["reason_code"])`. `exit_code_of` (`:803-825`) maps by `terminal_state` first, so 0/30/31 follow with no change; the not-intact envelope has `terminal_state=None` and `reason_code=STORE_LOG_NOT_INTACT`, which is in `_STORE_CODES` -> 33.

### Pattern 3: The consumption ledger (IDEM-03, IDEM-04)
**Store additions (all below line 317, ideally appended at the end of the file):**
- `CONSUMED_DIRECTORY_NAME = "consumed"`, a new code (recommended `STORE_LEDGER_NOT_INTACT`) in a **separate** tuple `LEDGER_REFUSAL_CODES`, not in `WRITE_REFUSAL_CODES` (otherwise `tests/test_run_service_store.py:51-60` and `:476-484`, which pin 8 write codes and `len(codes) == 13`, go red).
- `publish_consumption(data, *, authorization_id, store_root, repository_root)`: validate the id against `request_contract.AUTHORIZATION_ID_PATTERN` with `re.fullmatch` and raise `ValueError` before any path is built (caller error, like `_run_directory`, `:417-421`); `_require_root`; `_require_link_free(root, consumed_dir, record_path)`; `consumed_dir.mkdir(exist_ok=True)`; `_require_link_free` again (the `_write_manifest` shape, `:556-561`); `_publish_exclusive(data, record_path=...)`. A second publish of the same id raises `StoreRefusedError(STORE_RECORD_EXISTS)` from `os.link` (`:403-405`) whichever `run_id` is in the data.
- `read_consumed_ids(*, store_root, repository_root) -> frozenset[str]`: `_require_root`, then `_records_in(root / "consumed", store_root=root, code=STORE_LEDGER_NOT_INTACT)`; for every `(name, bytes)` require name `== <id>.json` with the id matching the pattern and the record passing the pure checker with `authorization_id == stem`; anything else raises. Returns `frozenset()` without creating the directory when `consumed/` is absent (`_records_in` returns `()` for a non-directory, `:439-440`).
- `read_consumption(*, authorization_id, store_root, repository_root) -> bytes | None`: the one record, so the entry can tell **this run's** ledger record from **another run's** (§ Pitfall 5).
**Pure additions (`run_service_chain`):** `CONSUMPTION_RECORD_KIND = "RUN_SERVICE_CONSUMPTION_RECORD"`, `consumption_record_for(*, authorization_id, run_id, manifest_sha256, consumed_at_utc)`, `consumption_record_problems(record)` (total, never raises), `consumption_name(authorization_id)`.
**Record and schema (D44-04, D41-14):** six members `record_kind`, `schema_version`, `authorization_id`, `run_id`, `manifest_sha256`, `consumed_at_utc`; `additionalProperties: false`; every string constrained (pattern + min/max length); canonical text equal to the file bytes; `$id` `https://hayes-verify.local/schemas/run_service_consumption_record.schema.json` (contains neither `result` nor `evidence`, which DEMO-0 item 11 scans for in `schemas/`). Copy the closedness test shape of `tests/test_run_service_chain.py:169-186` into the new test file; do not edit `SCHEMA_STEMS` there.
**Entry write (D44-02):** inside the existing `try` of `run()` (`:691-721`), immediately before the CONSUMED `append_event` (`:715-717`) and after the input checks (`:700-714`): `store.publish_consumption(chain.record_bytes(chain.consumption_record_for(...)), authorization_id=request["run_authorization_id"], ...)`. Placing it after the input checks keeps `test_an_exception_before_consumption_is_not_caught` (`:1096`) byte-valid: its planted `KeyError` is raised inside `_INPUT_CHECKS`, so the run still stops at AUTHORIZED with no ledger record.
**IDEM-04 / "failed run's authorization is spent":** after any run reaches FAILED the ledger record is already there, so the same authorization id is in `read_consumed_ids`; a request that names it is refused by stage 3 (`SVC_AUTHORIZATION_ALREADY_CONSUMED`, journaled) and a request with a new `run_authorization_id` has a new `run_id` (identity member, `:293`).

### Pattern 4: Resume, drift and recovery (IDEM-05, D44-09..14)
**Decision table (pure, total).** Proposed input: a closed dict of primitives; proposed output: one of eight action constants.

| manifest | chain intact | last state | ledger record | package | terminal | final event last | Action |
|---|---|---|---|---|---|---|---|
| absent | - | - | - | - | - | - | `START_FRESH` |
| present | yes | none / RECEIVED / VALIDATED / AUTHORIZED | absent | absent | absent | no | `RESUME` |
| present | yes | none / R / V / A | other run | absent | absent | no | `SEAL_BLOCKED_SPENT` (D44-11, already consumed) |
| present | yes | none / R / V / A | this run | absent | absent | no | `SEAL_FAILED_INTERRUPTED` (append CONSUMED first, D44-13) |
| present | yes | CONSUMED / ACQUIRING / EVALUATING | this run (or absent, pre-Phase-44 run) | absent | absent | no | `SEAL_FAILED_INTERRUPTED` |
| present | yes | EVALUATING | this run | present | absent | no | `VERIFY_PACKAGE_THEN_SEAL` (D44-14) |
| present | yes | not final | - | any | present | no | `FINISH_SEAL` (D44-14) |
| present | yes | SEALED / BLOCKED / FAILED | - | consistent | present | yes | `RETURN_DUPLICATE` |
| anything else (package without EVALUATING, terminal without chain, ledger of another run past AUTHORIZED, final event without terminal, ...) | | | | | | | `REFUSE_NOT_INTACT` |

Write the table out by hand as a literal, as `LEGAL_TRANSITIONS` is (`run_service_lifecycle.py:44-45`: "a generated table would let the totality test pass vacuously against its own generator"). Totality test: enumerate the full product of input domains (2 x 2 x 10 x 3 x 2 x 2 x 2 = 960 combinations; last state includes None and the nine states), assert each returns one of the eight actions and never raises, and assert the hand-written lawful rows return the table's action.
**Manifest drift (D44-10).** Recompute `chain.manifest_for(request, authorization, hayes_code_commit=<supplied>, fixture_corpus_sha256=<fresh digest>)` and compare field by field with the stored manifest in `MANIFEST_FIELDS` order. The first difference names the binding; its upper-cased field name is the `cause_code` (all are valid under `CAUSE_CODE_PATTERN`; checked in § Naming).

| Manifest field | Computed today at | Source of the fresh value at resume |
|---|---|---|
| `record_kind`, `run_id` | `chain.manifest_for` (`run_service_chain.py:200-201`) | constants / `run_id_for(request)`; equal by construction (the probe found the run by that id) |
| `request_digest` | `request_contract.request_digest(request)` (`:202`) | supplied request |
| `request_record_sha256` | `sha256_hex(record_bytes(request))` (`:203`) | supplied request bytes. A reordered `control_ids` has the **same** run id but a different record sha, so it is drift at resume and a duplicate on a sealed run (D44-06) |
| `authorization_record_sha256` | `sha256_hex(record_bytes(authorization))` (`:204`) | supplied authorization |
| `profile_document_sha256` | `identity["profile_digest"]` (`:205`) | supplied request |
| `ems_authority_pin` | `identity["ems_authority_pin"]` (`:206`) | supplied request |
| `control_ids` | `identity["control_ids"]` (`:207`) | supplied request (sorted) |
| `target_repository`, `commit_sha` | identity (`:208-209`) | supplied request |
| `hayes_code_commit` | argument (`:210`) | `run(..., hayes_code_commit=)` |
| `fixture_corpus_sha256` | argument; computed by `_acceptance_digest` (`run_service_entry.py:269-277`) | a fresh `_acceptance_digest(fixture_directory)`; `None` (manifest unreadable) is drift on this binding |

After the manifest compare passes, resume runs the existing post-open checks unchanged: `_RUN_BOUND_FILE_CHECKS` then `_INPUT_CHECKS` (`:700-714`), which already seal BLOCKED with their own codes. Then re-evaluate the authorization at the resume `now` with `request_contract.evaluate_request(request, authorization, consumed_ids, now)` (`:448-459`); a non-None code seals BLOCKED (DS-3 for the code naming). Do this **only** for ledger state `absent`; if the ledger names this run the table sends the run to `SEAL_FAILED_INTERRUPTED` and no re-evaluation happens (the set `consumed_ids` would contain the run's own id and refuse it spuriously).
**Missing accept events (D44-12).** Append whichever of RECEIVED / VALIDATED / AUTHORIZED is missing through `store.append_event` at the resume `now`, before the drift and authorization checks. This records what already happened: the manifest is only ever written after `evaluate_request` returned None (`run_service_store.py:730-738`), so its existence proves acceptance. A manifest with zero events needs RECEIVED first anyway (`_step_legal`: with no events only RECEIVED is legal, `:497-498`), so appending first gives one uniform path.
**Shared tail.** Resume continues into exactly the code after the input checks. Refactor `run()` so the fresh path and RESUME both call one tail function; otherwise there will be a second `except Exception` handler, and `tests/test_run_service_entry_gates.py:541-550` pins `handler_profile(ENTRY) == {"exception": 1, "base": 0, "bare": 0}`.
**Finish-the-seal details.** The final event must carry `entered_at_utc == record["sealed_at_utc"]` (not the resume `now`) and `reason_code == record["reason_code"]`, or `seal_problems` reports `TERMINAL_INSTANT_MISMATCH` / `TERMINAL_REASON_MISMATCH` (`run_service_terminal.py:~520-535`). Build it with `store.append_event(..., entered_state=record["terminal_state"], terminal_record_sha256=sha256(terminal.json bytes), reason_code=record["reason_code"])`.
**Replay.** `replay` (`:828-966`) is not changed by D44, but a BLOCKED run sealed by the new resume codes would be re-derived as `derived is None` -> `REPLAY_STOP_DIFFERS` (`:927-930`), because no supplied input reproduces a resume-time drift. Add the new BLOCKED resume codes to the "no input reproduces" class beside `SVC_PACKAGE_PUBLISH_REFUSED` (`:942-946`), with a replay test per new code; do not refactor `replay` otherwise. The `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` FAILED seal already falls in that `else` branch.

### Pattern 5: Crash seam and counting (IDEM-06, D44-15/16)
**The seam already exists.** `append_event` (`:610`), `_write_manifest` (`:562`), `_publish_run_file` (`:649`) and the journal branch of `submit_request` (`:769`) all call the module-global `_publish_exclusive(data, record_path=...)`. A module-global lookup at call time is what makes `monkeypatch.setattr(store, "_publish_exclusive", wrapper)` work; the precedent is `test_the_records_are_published_in_the_ruled_order` (`tests/test_run_service_store_records.py:275-290`), which wraps and records `record_path.name`. No source change and no `globals()["..."]` is needed in the store, and adding one would invite the literal-lookup rules of the store gate.
```python
# Source: pattern of tests/test_run_service_store_records.py:275-290, extended
class SimulatedCrash(BaseException):  # test-only; never caught by `except Exception`
    pass

def crashing_seam(real, target_index, side, log):
    count = itertools.count(1)
    def wrapper(data, *, record_path):
        n = next(count)
        log.append(record_path.name)
        if n == target_index and side == "before":
            # hard-kill residue: only a temp file exists, and `finally` did not run
            (record_path.parent / f".record-crash{n}.tmp").write_bytes(data)
            raise SimulatedCrash
        real(data, record_path=record_path)
        if n == target_index and side == "after":
            raise SimulatedCrash
    return wrapper
```
**Completeness test (SC5).** Run one clean SEALED `run()` through a recording wrapper (no crash) and take `names = log`; assert `len(names) == 11`; build the required set `{(i, name, side) for i, name in enumerate(names, 1) for side in ("before", "after")}`; assert it equals the matrix's row keys. Two in-memory controls, each a named test: (a) drop one row from the table -> the completeness assertion fails; (b) plant an extra publish in the clean path (rebind the wrapper to publish a phantom name, or monkeypatch `run` to call `store.publish_package` twice) -> the assertion fails. Never disarm on disk.
**Acquisition counter (D44-16, Pitfall 4).** A stand-in bound at the entry's acquisition seam counts calls and delegates to `fixture_run.build_document`.
**Where the next invocation runs.** Each row: crash invocation under `pytest.raises(SimulatedCrash)`, `monkeypatch.undo()`-free restore of the seams via a second `setattr` back to the originals (do not use a `with` block target named `monkeypatch`), snapshot residue (`_listing` plus bytes), then a second `run()` with the same inputs and a later `now`, then assert envelope, residue and counts.

### Anti-Patterns to Avoid
- **Reading the ledger inside `run()` instead of the argument** - D44-03 rejected it; it would change the signature.
- **Using `consumed_ids` to decide whether the ledger belongs to this run.** After a crash the set contains this run's own id. Read the record (`read_consumption`) and compare `run_id`.
- **A second `except Exception`** in `entry` for the resume path (`handler_profile` pins one).
- **A store function that builds the ledger path from an unchecked id.** The id is a file name; validate the pattern first.
- **`str.replace`, `list.remove` or `.truncate` anywhere in the store**: the AST gate matches the call name (`record_mutation_problems`, `BANNED_CALLS`), not the receiver. Use slicing or `removesuffix`.
- **Counting at `fixture_run.build_document` itself** while D44-14 rebuilds through it.
- **Editing the demo1b consumption sweep or `.gitignore`** (developer stop).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Write-once publish of the ledger record | A second `mkstemp`/`os.link` site or an existence pre-check | `_publish_exclusive` (`run_service_store.py:383-409`) | The gate requires exactly one `unlink` site and one `_remove_temporary` caller; the link is the enforcement (no pre-check, R42-01). |
| Canonical bytes and digests | New serializers | `chain.record_bytes`, `chain.sha256_hex` | One canonical form (`canonical_text`, `run_service_request.py:272-274`). |
| Run consistency judgement | A new "is the run intact" walker | `chain.verify_chain` + `terminal.seal_problems` + one package-sha equality | They are total and already test-covered. |
| Manifest drift | Per-field recomputation | `chain.manifest_for` on the supplied inputs, compare dicts | One source of truth for how each binding is computed. |
| Crash injection | `os.kill`, subprocess or a process pool | In-process `BaseException` from the publish wrapper (D44-16) | Deterministic, no process, no network; the closure gates forbid a process anyway. |
| Closure / network / clock / env gates | Copies of the gate helpers | The imported helpers listed in § Standard Stack | `test_the_helpers_are_imported_not_copied` fails on a copy. |
| Closed-schema checks | A bespoke walker | `open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`, `discovery_id_problems` | The same four helpers every run-service schema uses. |

**Key insight:** every new behaviour here is a composition of existing primitives. The risk is not missing machinery; it is the number of pinned gates and tables (§ Pinned-Assertion Ledger) that the composition touches.

## Runtime State Inventory

Not a rename/refactor/migration phase. One note that behaves like runtime state: stores created by Phase 43 code have **no `consumed/` directory**, and a sealed Phase 43 run has a CONSUMED event but no ledger record. Fixture-only scope means no such store exists outside tests, but the decision table must still be total over it: a duplicate of a sealed run needs no ledger (RETURN_DUPLICATE), and an unsealed run whose events show CONSUMED or later with no ledger record is `SEAL_FAILED_INTERRUPTED` (the safe direction: it is never re-run). Record this as an accepted limitation row in the threat model rather than writing a retroactive ledger record.

## Common Pitfalls

### Pitfall 1: The store's pinned location-site line numbers
**What goes wrong:** `tests/test_run_service_entry_gates.py:116-118` pins `(run_service_store, "absolute", 200)`, `("absolute", 317)` and `("realpath", 167)`, compared by `assert sites == list(MEASURED_LOCATION_SITES)` (`:393`). Adding even one line above line 317 of `run_service_store.py` (a constant, a code, a docstring line) turns `test_the_entry_closure_reads_no_environment_variable` red. Measured today: `realpath` at `:167`, `.absolute()` at `:200` and `:317` [VERIFIED: grep].
**How to avoid:**
- Put every new constant, code, tuple and function **after line 317**, preferably at the end of the file under a new section banner.
- The layout docstring (`:7-14`) must gain `consumed/` **without changing the line count**: merge the two adjacent bullets `package.json` and `terminal.json` (`:11-12`) into one line, then add the `consumed/` line. A plan task must state "the file has the same number of lines above 317".
- Verification: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_entry_gates.py -k environment`.
- Avoid `resolve`, `absolute`, `abspath`, `realpath`, `home`, `cwd`, `getcwd` as attribute or name anywhere in the store, chain, terminal, recovery or entry additions (`LOCATION_NAMES`, `:130-142`); `is_absolute` is allowed.

### Pitfall 2: Module-level asserts in `test_run_service_entry.py` fail at collection
**What goes wrong:** `tests/test_run_service_entry.py:234` asserts `{row[3] for row in STOPPED} == set(terminal.STATE_OF_CODE)` and `:235` asserts `(len(MATRIX), len(POST_ACCEPTANCE), len(PRE_RUN)) == (17, 11, 6)`, both at import time. Adding any key to `STATE_OF_CODE` makes the whole file (34 tests) fail to import until `MATRIX` gains a row per new code. This is in DS-1.
**How to avoid:** the plan that adds the codes also adds the MATRIX rows (resume-drift BLOCKED, resume-authorization BLOCKED, interrupted FAILED) and updates `:235`, after the developer rules on DS-1. The rows need drivers: extend `_drive` additively.

### Pitfall 3: In-process "before" crash is not a hard kill
**What goes wrong:** if the crash is injected by making `os.link` raise inside the real `_publish_exclusive`, the function's `finally: _remove_temporary(tmp_name)` (`:408-409`) runs and removes the temp file, so the "only a temp file exists" residue D44-15 asks for does not exist.
**How to avoid:** the "before" wrapper must not call the real function; it fabricates the residue (`.record-<n>.tmp` in `record_path.parent`, same prefix/suffix as `_TEMPORARY_PREFIX` / `_TEMPORARY_SUFFIX`, `:125-126`) and raises. State this fidelity limit in the matrix docstring and in the threat model as `accept`: a real kill between `mkstemp` and `os.link` is modelled, not executed. Assert that the next invocation neither deletes the fabricated temp nor lists it (`_is_record_name` is False for names starting with `.`, `:424-425`; `_name_taken` looks for `NNNN-` prefixes, `:461-466`).

### Pitfall 4: The rebuild is not an acquisition
**What goes wrong:** D44-16 requires "at most one acquisition in total, and zero once the run is consumed", counted at `build_document`. D44-14 re-verifies a durable package by calling `build_document` again. Row P9-after (package published, crash before the terminal record) would count 2.
**How to avoid:** introduce two small entry seams and bind the counter to the first only:
- `_acquire_document(**arguments)` used where `run()` calls `fixture_run.build_document` today (`:734`), and
- `_rebuild_document(**arguments)` used by the new recovery verification,
both calling `fixture_run.build_document(...)` through the module attribute at call time so that existing tests that rebind `fixture_run.build_document` (for example `tests/test_run_service_entry.py:1119` and the matrix drivers at `:411-425`) keep working. Phase 45 puts the real fetch behind `_acquire_document` and the retained-response replay behind `_rebuild_document`. Surface the definition of "acquisition" to the developer as part of DS-1 so it is not a silent reinterpretation of D44-16.

### Pitfall 5: `consumed_ids` cannot say whose record it is
**What goes wrong:** after a crash at P5-after (ledger written, no CONSUMED event) `main` reads the ledger and passes a set that already contains this run's authorization id. Resume's `evaluate_request` would return `SVC_AUTHORIZATION_ALREADY_CONSUMED` for the run's own consumption and seal BLOCKED, which is wrong (the run is consumed, so it must seal FAILED and Q10 says the id stays spent).
**How to avoid:** classify the ledger record by reading it (`read_consumption`) and comparing its `run_id` with the probe's `run_id` **before** any call to `evaluate_request`. The table's `this run` / `other run` / `absent` input is that classification.

### Pitfall 6: Ledger publish loses the race
**What goes wrong:** with an injected `consumed_ids=frozenset()` (fixture tests) or a concurrent process, `publish_consumption` can raise `STORE_RECORD_EXISTS` for a run that has just been opened (AUTHORIZED) and passed the input checks. Today the `except store.StoreRefusedError` at `:718-721` returns exit 33 and leaves the run at AUTHORIZED (a run with no outcome until the next invocation resumes it into BLOCKED).
**How to avoid:** catch exactly this case at the ledger step, read the record, and if it names another run seal BLOCKED immediately with the D44-11 already-consumed reason (same code path as `SEAL_BLOCKED_SPENT`). This is Q-OQ3 below; the SC3 "second consumption" test needs it either way (two runs with different identities and the same authorization id).

### Pitfall 7: Terminal schema edits
**What goes wrong:** `schemas/run_service_terminal_record.schema.json` is 2696 lines; the BLOCKED/FAILED branches carry the reason-code `enum` once at the root and once per row for 21 rows (`"enum": ["SVC_APPLICABILITY_NOT_BOUND", ...]`); the BLOCKED branch pins `"cause_code": {"type": "null"}`; the limitation `const` appears three times. There is no generator script in the tree [VERIFIED: grep of `scripts/`, `tests/`, `src/`]. `tests/test_run_service_terminal.py` asserts 67 object nodes, canonical text equality, and a 46-mutation agreement between the schema and `terminal_record_problems`.
**How to avoid:** edit by a throwaway script in the scratchpad that loads the JSON, updates the enums and the BLOCKED `cause_code`, and rewrites with `canonical_text`; then run the whole `test_run_service_terminal.py`. Add `SVC_RESUME_INPUT_CHANGED` (and the authorization one) to `CAUSED_CODES`.

### Pitfall 8: Long literals and the E501 carve-out
**What goes wrong:** a ruff-clean long string goes red only in `tests/test_lint_line_length_regression.py` in the full suite (memory: "ruff clean is not the lint contract").
**How to avoid:** split long literals; run `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py` after lint of each plan.

### Pitfall 9: Windows file-name facts
**What goes wrong:** `consumed/<id>.json` is a file name built from user input.
**How to avoid:** `AUTHORIZATION_ID_PATTERN = RSA-[A-Z0-9][A-Z0-9-]{2,62}` allows only upper-case letters, digits and hyphen, so there is no separator, no dot, no reserved device name and no case-fold collision. Validate with `re.fullmatch` before building the path, and add a planted-id test (`..\\x`, `RSA-a`, an over-long id, an id with a trailing dot) that raises `ValueError` and writes nothing.

## Code Examples

### The 11 publishes of a clean run (derived from source)
```
#  record_path.name            called from                                   store line
1  manifest.json               submit_request -> _write_manifest              :562
2  0001-RECEIVED.json          submit_request -> append_event                 :610
3  0002-VALIDATED.json         submit_request -> append_event                 :610
4  0003-AUTHORIZED.json        submit_request -> append_event                 :610
5  <authorization_id>.json     NEW store.publish_consumption (consumed/)      new
6  0004-CONSUMED.json          run() -> append_event                          :610
7  0005-ACQUIRING.json         run() -> append_event                          :610
8  0006-EVALUATING.json        run() -> append_event                          :610
9  package.json                run() -> publish_package -> _publish_run_file  :649
10 terminal.json               _seal -> publish_terminal_record               :649
11 0007-SEALED.json            _seal -> append_event                          :610
(12) NNNNNN-<REASON>.json      submit_request refused branch (journal)        :769   [not on the clean path]
```
Source: `run_service_entry.py:670-732, 770-786`, `:454-503`; `run_service_store.py:537-563, 571-611, 637-650, 696-770` [VERIFIED: read].

### The 22-row crash matrix with the next invocation's action
| # | Boundary | Side | Residue left on disk | Next invocation (same command) | Acquisitions (this / total) | Ledger records |
|---|---|---|---|---|---|---|
| 1 | manifest | before | `runs/<id>/events/` dir, temp in `runs/<id>/`, no manifest | `START_FRESH`: runs to SEALED (probe reads STORE_RUN_ABSENT) | 0 / 1 | 1 |
| 2 | manifest | after | manifest, no events | `RESUME`: appends R, V, A, then to SEALED | 0 / 1 | 1 |
| 3 | RECEIVED | before | manifest, temp in `events/` | RESUME | 0 / 1 | 1 |
| 4 | RECEIVED | after | [R] | RESUME | 0 / 1 | 1 |
| 5 | VALIDATED | before | [R] + temp | RESUME | 0 / 1 | 1 |
| 6 | VALIDATED | after | [R, V] | RESUME | 0 / 1 | 1 |
| 7 | AUTHORIZED | before | [R, V] + temp | RESUME | 0 / 1 | 1 |
| 8 | AUTHORIZED | after | [R, V, A] | RESUME | 0 / 1 | 1 |
| 9 | ledger | before | [R, V, A], `consumed/` dir with temp, no record | RESUME | 0 / 1 | 1 |
| 10 | ledger | after | [R, V, A] + ledger record | `SEAL_FAILED_INTERRUPTED`: appends CONSUMED, seals FAILED, stopped_at CONSUMED | 0 / 0 | 1 |
| 11 | CONSUMED | before | ledger + [R, V, A] + temp | SEAL_FAILED_INTERRUPTED | 0 / 0 | 1 |
| 12 | CONSUMED | after | ledger + [..C] | SEAL_FAILED_INTERRUPTED, stopped_at CONSUMED | 0 / 0 | 1 |
| 13 | ACQUIRING | before | ledger + [..C] + temp | SEAL_FAILED_INTERRUPTED | 0 / 0 | 1 |
| 14 | ACQUIRING | after | ledger + [..C, Acq] | SEAL_FAILED_INTERRUPTED, stopped_at ACQUIRING | 0 / 0 | 1 |
| 15 | EVALUATING | before | ledger + [..Acq] + temp | SEAL_FAILED_INTERRUPTED | 0 / 0 | 1 |
| 16 | EVALUATING | after | ledger + [..Eval]; `build_document` not yet called | SEAL_FAILED_INTERRUPTED, stopped_at EVALUATING | 0 / 0 | 1 |
| 17 | package | before | [..Eval], `build_document` called once, temp in run dir | SEAL_FAILED_INTERRUPTED | 0 / 1 | 1 |
| 18 | package | after | package, no terminal | `VERIFY_PACKAGE_THEN_SEAL` (rebuild uncounted): SEALED from the durable package | 0 / 1 | 1 |
| 19 | terminal | before | package + temp, no terminal | VERIFY_PACKAGE_THEN_SEAL | 0 / 1 | 1 |
| 20 | terminal | after | package + terminal, no final event | `FINISH_SEAL`: appends SEALED citing terminal | 0 / 1 | 1 |
| 21 | final event | before | = row 20 + temp | FINISH_SEAL | 0 / 1 | 1 |
| 22 | final event | after | complete sealed run | `RETURN_DUPLICATE` (zero publishes) | 0 / 1 | 1 |

"Acquisitions" is the count at `_acquire_document` in the next invocation / across crash plus next. Row totals prove SC5: **every row has at most one acquisition and exactly one ledger record at the end**; rows 10-17 end FAILED, rows 1-9 and 18-22 end SEALED. Rows are derived by hand from the write order and must be re-derived by the planner from the final code, which the completeness test enforces.
**Journal path (not in D44-15's list):** the twelfth publish. Recommended: two more rows on the refusal path (before: nothing visible except a temp; after: one journal entry), where the next invocation journals the same refusal again (a second entry, harmless: no run, no consumption). The completeness universe is then "clean run publishes + refusal-branch publish". If the developer prefers 22 rows, the journal boundary becomes an `accept` threat row with this rationale.

### Planted drift (SC4) in the shape the rest of the suite uses
```python
# Source: pattern of tests/test_run_service_entry.py:1034-1093 (in-memory disarm legs)
@pytest.mark.parametrize("binding", DRIFTABLE_BINDINGS)   # 10 manifest fields
def test_resume_refuses_a_changed_binding(tmp_path, monkeypatch, binding):
    store_root, repository_root = _case(tmp_path)
    crash_after(publish_index=8)               # [R, V, A] durable, no ledger record
    envelope = _run(store_root, repository_root, **changed_input(binding))
    assert envelope["terminal_state"] == "BLOCKED"
    assert envelope["reason_code"] == "SVC_RESUME_INPUT_CHANGED"
    assert record_of(envelope)["cause_code"] == binding.upper()
    assert ledger_names(store_root) == []      # nothing consumed
```

## State of the Art

| Old approach (Phase 43) | Current approach (Phase 44) | When changed | Impact |
|---|---|---|---|
| Consumption is the CONSUMED event only; `main` passes `frozenset()`; an identical request is refused by the manifest's `STORE_RECORD_EXISTS` (exit 33) | Write-once ledger by authorization id; `main` reads it; an identical request returns the existing record | D44-01, D44-03, D44-05 (2026-10-24) | Three tests re-pointed (D44-17); the terminal limitation sentence is stale (DS-1e). |
| A store refusal or interrupt mid-run leaves the run unsealed forever (T-43-12, T-43-52) | The next invocation seals or finishes it | D44-13/14 | The two Phase 43 deferred items close in the matrix. |
| No resume | Implicit resume before consumption | D44-09 | One entry path, no flag. |

**Deprecated/outdated:** `LEDGER_LIMITATION` (`run_service_terminal.py:135-139`) and the `known_limitations` golden entry say "no consumed-authorization ledger exists before Phase 44, so a different request naming the same authorization is not refused as already consumed". After D44-01 the clause "recorded as consumed only by this run's CONSUMED event" is false for new runs.

## Pinned-Assertion Ledger

Everything below was found by grep and by reading the gates, with the file and line at HEAD `d7643fe6fc`. Column "Class": **A** = one of D44-17's three sites; **B** = edit authorized by another D44 decision's text; **C** = forced by the decisions but **not** named in any D44 text (developer stop DS-1); **D** = a constraint to satisfy without editing the pin.

| # | Pinned site | What it asserts now | Why Phase 44 touches it | Class |
|---|---|---|---|---|
| 1 | `tests/test_run_service_entry.py:645-646` in `test_a_second_seal_is_refused` (`:609`) | `again["reason_code"] == "STORE_RECORD_EXISTS"`, `exit_code_of(again) == 33` after re-running the same request | Duplicate now returns the existing SEALED record, exit 0 | A |
| 2 | `tests/test_run_service_entry.py:1073-1074` in `test_the_pre_run_applicability_check_is_load_bearing` (`:1034`) | `occupied["reason_code"] == "STORE_RECORD_EXISTS"`, exit 33 after a BLOCKED run | Duplicate of the BLOCKED run: token `RUN_EXISTS`, exit 30 | A |
| 3 | `tests/test_run_service_command.py:717` `test_the_command_passes_an_empty_consumed_set`; asserts at `:738-739` (`frozenset()` passed) and `:752` (`(33, "STORE_RECORD_EXISTS")`) | `main` passes an empty set; a reordered-controls request gets 33 | Command reads the ledger; reordered request is a duplicate (exit 0). The `:762` leg (other commit -> `SVC_AUTHORIZATION_OUT_OF_SCOPE`, exit 32) still holds: scope precedes consumed in stage 3 (`run_service_request.py:419-421`) | A |
| 4 | `tests/test_demo1a_profile_boundaries.py:1148` `== 58`; `new_since_phase_23` (`:1120-1144`); `:1151` `== 35`; docstring (`:1056-1117`) | Count of outside-glob modules is 58, 35 are non-new | New module `run_service_recovery.py` -> 59; add the name to the frozenset; add one docstring paragraph | B (D44-18) |
| 5 | `tests/test_run_service_terminal.py:443-470` `test_the_code_table_is_complete_and_shaped` | 4 BLOCKED + 4 FAILED, `8 + 6 + 13` codes, schema enums equal `BLOCKED_CODES` / `FAILED_CODES`, `CAUSED_CODES` is exactly two codes, stop codes disjoint from stage-1..3 and journal codes | New SVC codes join the closed table | B (D44-19 "its completeness test covers them") |
| 6 | `tests/test_run_service_entry.py:234-235` (module level) | `{row[3] for row in STOPPED} == set(STATE_OF_CODE)`; `(17, 11, 6)` | New keys in `STATE_OF_CODE` | **C** |
| 7 | `tests/test_run_service_entry_gates.py:60-69` `ENTRY_FIRST_PARTY`; `:71-89` `MEASURED_CLOSURE`; `:389` `len(closure) == 16` | Entry imports exactly six first-party modules; closure is exactly 16 | The entry imports `run_service_recovery` (D44-18 wiring); the gate itself is already scheduled by D44-18 ("entry-closure env-read gate must still hold") but the edit of these constants is not named | **C** |
| 8 | `tests/test_run_service_entry_gates.py:116-118` (store line numbers 167/200/317) | Exact `(module, name, line)` location sites | Store edits | D (stay line-neutral above 317, § Pitfall 1) |
| 9 | `tests/test_run_service_entry_gates.py:541-550` | exactly one `except Exception` in the entry | Resume/recovery code in the entry | D (shared tail, § Pattern 4) |
| 10 | `tests/test_run_service_entry_gates.py:552-556` | every `terminal.SVC_*` stop code the entry references is in `STATE_OF_CODE`, and the entry references all of them | New codes must be referenced as `terminal.<CODE>` in the entry | D |
| 11 | `tests/test_run_service_store.py:51-60`, `:476-484` | exactly 8 write codes, 13 store codes in total, equal to their names | A new `STORE_LEDGER_*` code | D (keep the new code outside `WRITE_REFUSAL_CODES`; the entry's `_STORE_CODES` spreads the new tuple explicitly) |
| 12 | `tests/test_run_service_store.py:335-342` `PUBLIC_FUNCTIONS` and `:381` | the five public functions exist and every public function with roots has them keyword-only; only `submit_request` reaches `_write_manifest` | New public functions | D (they satisfy it: `>=`, keyword-only roots, no path to `_write_manifest`) |
| 13 | `tests/test_run_service_store_gates.py:69-89, 1596` | `STORE_TOPS`, `STORE_FIRST_PARTY`, no delete/overwrite, module-level imports only | New store code | D (no new import; no `replace`/`remove`/`rename`/`truncate`/write-mode `open`; one `unlink`, one `_remove_temporary` caller) |
| 14 | `tests/test_run_service_terminal.py:93` and `:359`, `schemas/run_service_terminal_record.schema.json` lines 971, 1827, 2696, `docs/run_service/TERMINAL_RECORD_GOLDEN.json:238`, `run_service_terminal.py:135-140, _scalars_ok` | `known_limitations` equals the two ruled texts; a record with another text is `TERMINAL_VALUE_MALFORMED` | The second text is now false for new runs | **C** (DS-1e) |
| 15 | terminal schema BLOCKED `cause_code: {"type": "null"}`; `CAUSED_CODES`; reason `enum`s | BLOCKED never has a cause | D44-10 wants a cause on the resume BLOCKED code | **C** (mechanical consequence of D44-10; DS-1d) |
| 16 | `tests/test_run_service_replay.py` (BLOCKED/FAILED replays, `:269-348`) | replay re-derives a BLOCKED stop from inputs | New BLOCKED resume codes cannot be re-derived | **C** (additive: DS-1f) |

Checked and **not** affected (so nothing to ask): `tests/test_run_service_pins.py` (D41-15 certified set; only `aa4_/demo1a_/demo1b_/demo2_/demo3_` prefixes plus two named files); `tests/test_demo1b_run.py:292` and `test_run_service_entry_gates.py:530-538` (exit values `0,30..35` unchanged); `tests/test_run_service_chain.py` (`MANIFEST_FIELDS`, `SCHEMA_STEMS` untouched); the T-43-12/52 tests (`:1096`, `:1131`, `:1155`) hold byte-unchanged because the ledger step sits after the input checks and inside the existing `try`; `tests/test_run_service_store.py` link tests (`BELOW_ROOT_COMPONENTS = ("runs","run","events","journal")`, `:1037`) stay valid and a **new** test file adds the `consumed` component rather than editing that tuple; tests asserting `_files_under(store_root) == []` all cover refusals before any write (`tests/test_run_service_command.py:397,505,598,843,863`, `test_run_service_entry.py:1013,1031,1056,1082`) and are unaffected because main's ledger read creates nothing.

## Naming (Claude's Discretion): measured safe set

All candidates below were run through `is_success_shaped` (substring match against the 13 `SUCCESS_SHAPED_WORDS`, `demo1a_contracts.py:303-325`), `CONTROL_OUTCOMES`, the "taken" sets (`STATE_OF_CODE`, stage-1..3 and journal codes, store codes) and `REASON_CODE_PATTERN` [VERIFIED: probe run in the venv; `hayes_verify` resolved to this tree]:

| Purpose | Name | Result |
|---|---|---|
| BLOCKED, drift at resume | `SVC_RESUME_INPUT_CHANGED` (24 chars) | legal, unused, SVC pattern ok |
| BLOCKED, authorization refused at resume | `SVC_RESUME_AUTHORIZATION_REFUSED` (32) | legal, unused |
| FAILED, interrupted | `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` (37) | legal, unused |
| submission token | `RUN_EXISTS` | not success-shaped, not an outcome |
| store ledger codes | `STORE_LEDGER_NOT_INTACT`, `STORE_LEDGER_RECORD_MISMATCH` | legal, unused (or one code only) |
| record kind | `RUN_SERVICE_CONSUMPTION_RECORD` | legal |
| cause codes for drift | `REQUEST_DIGEST`, `REQUEST_RECORD_SHA256`, `AUTHORIZATION_RECORD_SHA256`, `PROFILE_DOCUMENT_SHA256`, `EMS_AUTHORITY_PIN`, `CONTROL_IDS`, `TARGET_REPOSITORY`, `COMMIT_SHA`, `HAYES_CODE_COMMIT`, `FIXTURE_CORPUS_SHA256` | all match `CAUSE_CODE_PATTERN` `[A-Z][A-Z0-9_]{2,63}`, none success-shaped |

Optional: `RUN_RESUMED` as the `submission` token for resume / recovery outcomes so the matrix can assert the action at envelope level (`test_the_envelope_carries_codes_only` only iterates the 17-row MATRIX, `:1213`, so a new token breaks nothing). Discretion.

## v4.1 consumption-record sweeps (task item 8): result

`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (`:1195`) walks **every `.py` under `tests/`** (not `src/`, not `schemas/`) and flags, by exact, case-sensitive substring on string constants and by AST (rules (a)-(u)):
- the fragments `"DEMO1B-" + "CONSUMPTION"`, `"v4.1-MILESTONE-" + "AUDIT"`, `"hayes_verify." + "demo1b_run"` (`:402-406`);
- `"CONSUMPTION" + ".json"`, `"AUDIT" + ".md"`, `"demo1b-" + "riskmvp-"` outside named home files (`:669-690`);
- reach for `demo1b_run.CONSUMPTION_RECORD_PATH`, `V41_CLOSE_MARKER_PATH`, `RUN_DIRECTORY`, `RUN_COMMAND`, and any rebinding of the names `monkeypatch` or `inspect` except as a test parameter (rule (u), `:924-959`).

Measured consequence for Phase 44 [VERIFIED by reading the needles and grepping the tests tree]:

| Candidate | Trips a sweep? |
|---|---|
| record kind `RUN_SERVICE_CONSUMPTION_RECORD` | No. It never contains `CONSUMPTION.json` or `DEMO1B-CONSUMPTION`. |
| path `consumed/<id>.json`, test strings like `"consumed"` | No. |
| schema file `run_service_consumption_record.schema.json` | No (lower case; not `CONSUMPTION.json`; sweep reads `tests/` only). |
| module `run_service_recovery.py` | No. No sweep scans `src/` for "consum". |
| a test file named `test_run_service_consumption*.py` | No (names are not needles). Content must not spell the three needle fragments contiguously. |
| `with ... as monkeypatch:` anywhere | **Yes** (shard 2, full suite only). Never write it; in the crash matrix use `monkeypatch.setattr(...)` calls with explicit re-`setattr` of the originals, or `monkeypatch.undo()` only where existing tests already do (`tests/test_run_service_entry.py:601,1081`; it is allowed outside the demo1b run-path context). |

Run, after each test-file edit, the single node: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (about 20 s per memory).

## Other gates and pins checked (task items 7, 9, 10, 11)

**Item 7 - tripwire and gates for `run_service_recovery.py`.**
- Tripwire: `tests/test_demo1a_profile_boundaries.py:1148` is `== 58`; `new_since_phase_23` lists 23 names ending `run_service_terminal.py`, `run_service_entry.py` (`:1139-1143`); `:1151` is `== 35`. The recovery commit makes it 59 and appends `"run_service_recovery.py"`. `test_the_outside_glob_routing_exemptions_are_the_measured_set` (`:1047`) is unaffected provided the module assigns no outcome. The `_profile_consumption_arms` consumer sweep (`:842`) is triggered only by profile-consumer names/paths/rule ids; the module must not spell them.
- Proposed pinned closure for the recovery module: `RECOVERY_TOPS = {"__future__", "typing", "hayes_verify"}` and `RECOVERY_FIRST_PARTY = {"hayes_verify.run_service_lifecycle"}` (lifecycle itself is `{__future__, typing}`, `tests/test_run_service_gates.py:85-89`). It needs no `json`, `hashlib` or `re`: its input is primitives and its drift compare is dict equality. Enforce with `closure_problems(path, name, RECOVERY_TOPS) == []` and `first_party_imports(path) == RECOVERY_FIRST_PARTY`, plus planted impure modules `adds_os`, `adds_socket`, `calls_open` and an `adds_chain` plant (the D43-15 shape, `tests/test_run_service_terminal_gates.py:119-140`). Add the module to the same sweeps the terminal gate file covers: network (auto-glob `run_service_*`, `tests/test_run_service_gates.py:103-110`), clock (`clock_reads`), environment (`environment_reads`), discovery and outcome tokens, and "calls no writing function" (`_writing_calls`).
- Entry-closure env-read gate: the entry's closure gains `hayes_verify.run_service_recovery` (pure, no environ or location read), so `MEASURED_CLOSURE` gets one name and `len(closure)` becomes 17 (Ledger #7); `MEASURED_LOCATION_READS` and `MEASURED_LOCATION_SITES` are unchanged if Pitfall 1 is observed.
- Clock-read gate: `consumed_at_utc` is the injected `now`; no `datetime.now` / `time` anywhere.

**Item 9 - D41-14 closed-schema pattern and population pins.** Closed schema = `additionalProperties: false`, every string has `pattern`+`minLength`/`maxLength` (or `const`/`enum`), canonical text equal to the file (`canonical_text`), `$id` under `https://hayes-verify.local/schemas/`, no `result`/`evidence` in `$id`, Draft 2020-12 `check_schema`. No test counts files in `schemas/` or enumerates `run_service_*.schema.json`: the only glob counts are prefixed (`demo1a_*`, `demo1b_*`, `portfolio_*`) [VERIFIED: grep of `glob(` in `tests/` and `src/`]. DEMO-0 item 11 scans `schemas/` `$id`s for `result`/`evidence`; item 14 reads a top-level `record_kind` equal to `AUTHORIZATION_OF_RECORD`; neither matches. Cheap extra: a parallel of the D43-09 quarantine test - the AA4 sealed-run-record schema rejects a consumption record.

**Item 10 - shard manifest and estimates.** `tests/suite_shards.json` shard-6 `files` list holds every `tests/test_run_service_*.py` in sorted order (lines ~290-312 at HEAD); `tests/suite_estimates.json` has one `{"path", "seconds", "summary_line"}` entry per file, the rule being "the seconds of the file's own single-file run, with its summary line" (`tests/test_suite_shard_six_tools.py:186`). Phase 43's precedent (commit `819efe0d1e`): add the new file to shard-6 `files` in sorted position, add its estimate entry, **refresh the estimate (seconds and `N passed in S.SSs`) of every existing file whose test count or time changed**, leave shard-6 `collected`/`seconds` (1735 / 2923.06) unchanged. Every plan edits both files, which is why the waves are strictly sequential. Shard-6 is recorded at 2923.06 s against a 3600 s ceiling; Phase 45 re-measures. New files should stay in the low tens of seconds each; the crash matrix is the largest (22 rows x two `run()` calls; each `run()` is dominated by `_case()` file copies and `_records()` and `build_document` at about 0.04 s) - measure it in plan 7 and record it.

**Item 11 - DEMO-0 discovery tokens.** Read the 17 signatures (`src/hayes_verify/demo0_component_discovery.py:195-440`): module stem and symbol searches (`aa4_*`), the source token `applicability_state` under `src/hayes_verify` (item 3), `EvaluatorRegistry`, `collect_repository_evidence`, `run_evaluation` (also in `DISCOVERY_TOKENS`, `tests/test_demo2_layer_confinement.py:55-61`), `live_evaluat`, schema `$id` containing `result`/`evidence` (item 11), directory shape, registry keys and file content. `run_service_recovery`, `decide`, `manifest_drift`, `RUN_SERVICE_CONSUMPTION_RECORD`, the new schema `$id` and the codes in § Naming hit none [VERIFIED by reading the signatures]. Rules for names: never spell `applicability_state` or `run_evaluation`; keep the new schema `$id` free of `result`/`evidence`. The 13 expected failures of the full suite (`EXPECTED_FAILED_IDS`) include two `test_demo0_summary.py` provenance tests that recur whenever EMS HEAD has moved (memory); run every `tests/test_demo0_*.py` in the background in the final plan and compare to that set.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| Repo venv Python (`./.venv/Scripts/python.exe`) | everything (C3) | yes | 3.12.10 | - |
| jsonschema | schema tests | yes | 4.26.0 | - |
| pytest | tests | yes | 8.4.2 | - |
| ruff | file-scoped lint | yes | 0.16.3 | - |
| git | pin tests, `git diff --quiet -- pyproject.toml` | yes | 2.54.0.windows.1 | - |
| Sibling `../ems` | only existing DEMO-0 provenance and the pinned-records drift test (Phase 43 `test_run_service_applicability_pin.py`) | not touched by this research | - | Out of scope for new code; the 13 known failures stand |
| Directory junction creation (`_winapi.CreateJunction`) | the new `consumed` link-below-root test | yes (existing store tests already create junctions and clean them with `os.rmdir`) | - | skip case as the existing symlink case does |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** none.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (`addopts` carries a fixed `--basetemp=.pytest-temp`, ignored by `.gitignore`; never pass `--basetemp` on the command line - the guard denies it) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <the task's own new test file>` |
| Phase subset (background) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_run_service_*.py tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set tests/test_lint_line_length_regression.py` (measured: the eight files in § Summary take 74.11 s; the whole `run_service_*` set is several minutes - background it) |
| Sweep node (after every test-file edit) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` |
| Full suite | Not run by plans: six serial shards of about 49-60 min (about 5.5 h), background only, a separate developer decision (Phase 45 re-measures) |

One pytest process at a time. Background anything over a minute with `run_in_background`. Check `ps -W | grep -i venv | grep -ic "pytho[n]"` is 0 first. Judge pass/fail from the summary line, never from a pipe's exit code.

### Phase Requirements -> Test Map
Names are recommendations unless marked existing; every file marked "new" is created by the plan that owns the behaviour.

| Req ID | Behavior | Test Type | Automated Command (prefix `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`) | File |
|--------|----------|-----------|-------------------|------|
| IDEM-01 | each bound field changes the identity (existing, Phase 41) | unit | `tests/test_run_service_request.py::test_each_identity_member_changes_the_digest` | exists |
| IDEM-01 | same run id across two submissions at different `now`; planted volatile member detected; detector load-bearing | unit + integration | `tests/test_run_service_identity.py` | new |
| IDEM-02 | duplicate of SEALED / BLOCKED / FAILED returns the existing record, new token, original exit, zero publishes, store byte-identical | integration | `tests/test_run_service_duplicate.py` | new |
| IDEM-02 | duplicate of a tampered run is `STORE_LOG_NOT_INTACT`, exit 33, store byte-identical | integration | `tests/test_run_service_duplicate.py -k not_intact` | new |
| IDEM-02 | duplicate check precedes pre-run applicability and journaling (planted: expired auth, changed records) | integration | `tests/test_run_service_duplicate.py -k precedes` | new |
| IDEM-03 | second consumption of one authorization id by a different run id fails `STORE_RECORD_EXISTS`; ledger record untouched | unit + integration | `tests/test_run_service_ledger.py -k at_most_once` | new |
| IDEM-03 | planted ids (`..`, lower case, over-long) raise before any path is built | unit | `tests/test_run_service_ledger.py -k planted_id` | new |
| IDEM-03 | malformed / mismatched ledger file refused, never skipped; absent dir returns empty set and creates nothing | unit | `tests/test_run_service_ledger.py -k read_consumed_ids` | new |
| IDEM-03 | link at `consumed/` or its record refused with `STORE_ROOT_IS_A_LINK`; check load-bearing | integration | `tests/test_run_service_ledger.py -k link` | new |
| IDEM-03 | expired authorization and consumed authorization each refused (journaled once), run blocked before consumption writes no ledger record | integration | `tests/test_run_service_resume.py -k authorization` | new |
| IDEM-04 | FAILED run's id is in the ledger; new `run_authorization_id` is a new run id | integration | `tests/test_run_service_resume.py -k failed_then_new_request` | new |
| IDEM-05 | planted drift per manifest binding (10) seals BLOCKED `SVC_RESUME_INPUT_CHANGED`, cause = the binding, nothing consumed | integration | `tests/test_run_service_resume.py -k drift` | new |
| IDEM-05 | drift check load-bearing (disarm in memory) | load-bearing | `tests/test_run_service_resume.py -k drift_is_load_bearing` | new |
| IDEM-05 | resume after consumption seals FAILED interrupted, no acquisition | integration | `tests/test_run_service_resume.py -k after_consumption` | new |
| IDEM-05 | decision table total over 960 input combinations; hand-written rows | unit | `tests/test_run_service_recovery.py` | new |
| IDEM-06 | 22 rows (24 with the journal boundary) with residue, next action, acquisition and ledger counts | table-driven integration | `tests/test_run_service_crash_matrix.py` | new |
| IDEM-06 | completeness: rows == 2 x publishes of a clean run; dropped row fails; added publish fails | unit | `tests/test_run_service_crash_matrix.py -k complete` | new |
| IDEM-06 / T-43-12 / T-43-52 | the two deferred Phase 43 items close: store-refusal-mid-run and pre-CONSUMED exception are sealed by the next invocation | integration | `tests/test_run_service_crash_matrix.py -k t_43` | new |
| D44-17 | the three superseded sites re-pointed | integration | `tests/test_run_service_entry.py::test_a_second_seal_is_refused tests/test_run_service_entry.py::test_the_pre_run_applicability_check_is_load_bearing tests/test_run_service_command.py -k ledger` | exists, edited |
| D44-17 | the T-43-12/52 tests byte-unchanged and green | regression | `tests/test_run_service_entry.py -k "exception_before_consumption or refusal_mid_run or refusal_while_sealing"` | exists |
| D44-18 | recovery closure exact; planted impure fires; tripwire 59 / 35 | unit | `tests/test_run_service_recovery_gates.py`; `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | new / edited |
| D44-04 | consumption record builder, schema closed and canonical, builder agrees with schema | unit | `tests/test_run_service_consumption.py` | new |
| D44-19 | exit table unchanged; code table complete and disjoint; new codes referenced by the entry | unit | `tests/test_run_service_terminal.py -k code_table`; `tests/test_run_service_entry_gates.py -k "stop_code or exit_codes"` | exists, edited (DS-1) |
| D44-01 | store layout docstring names `consumed/` and the file keeps the same line count above 317 | unit | `tests/test_run_service_entry_gates.py -k environment` | exists |
| SVC-02 carry | `pyproject.toml` byte-unchanged | command | `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml` exits 0 | - |
| discovery | no DEMO-0 reclassification | existing | every `tests/test_demo0_*.py`, background, about 77 min; known fails only in `EXPECTED_FAILED_IDS` | exists |

### Sampling Rate
- **Per task commit:** the task's own new test file, plus the one gate file it touches, plus the sweep node. One process; background when over a minute.
- **Per module commit (chain, store, terminal, recovery, entry):** `tests/test_run_service_*.py` subset (background), `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`, `tests/test_lint_line_length_regression.py`, `tests/test_run_service_pins.py`.
- **Per wave merge:** the phase subset above plus `git diff --quiet -- pyproject.toml`.
- **Phase gate:** subset green; every `tests/test_demo0_*.py` in the background, differing from the thirteen only by the known set; `git diff --quiet -- pyproject.toml`; `git status --porcelain` count compared before and after each executor (scratch files escape a tracked-only baseline, memory); the full suite is a separate developer decision.

### Wave 0 Gaps
- [ ] `tests/test_run_service_identity.py` (IDEM-01)
- [ ] `tests/test_run_service_consumption.py` and `schemas/run_service_consumption_record.schema.json` (D44-04)
- [ ] `tests/test_run_service_ledger.py` (IDEM-03 at-most-once, link walk)
- [ ] `tests/test_run_service_recovery.py`, `tests/test_run_service_recovery_gates.py` (D44-18)
- [ ] `tests/test_run_service_duplicate.py` (IDEM-02)
- [ ] `tests/test_run_service_resume.py` (IDEM-03/04/05)
- [ ] `tests/test_run_service_crash_matrix.py` (IDEM-06)
- [ ] For each new file: a shard-6 `files` row and an `entries` estimate in `tests/suite_estimates.json`; refresh the estimate of each edited existing file. Leave shard-6 `collected`/`seconds` unchanged (Phase 43 precedent).
- [ ] No framework install needed.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | No credential exists (§ Scope). |
| V3 Session Management | no | - |
| V4 Access Control | yes (authorization spend) | Write-once ledger by authorization id; stage-3 chain; resume re-check at resume `now`. |
| V5 Input Validation | yes | `AUTHORIZATION_ID_PATTERN` `fullmatch` before the id becomes a file name; closed Draft 2020-12 schema for the ledger record; `is_utc_instant` on `consumed_at_utc`. |
| V6 Cryptography | integrity only | sha256 via `hashlib` (tamper evidence, not authenticity; the chain carries no key, T-42-05 stands). |
| V7 Errors & Logging | yes | Envelope carries codes and digests only (D43-17); `StoreRefusedError` detail carries only the type name. |
| V12 Files | yes | Exclusive `os.link`, `_require_link_free` on `consumed/` and its record, store-root refusals, no delete/overwrite gate. |
| V14 Configuration | yes | No env, cwd, `__file__` or clock input; `pyproject.toml` unchanged. |

### Threat Seeds (for each plan's `<threat_model>`; every `mitigate` names a check; CLAUDE.md rule)

| Threat (suggested id) | STRIDE | Disposition | Enforcing check (a task in the named plan creates it) |
|-------|--------|-------------|------------------|
| T-44-01 Second consumption of one authorization by a different run | Elevation | mitigate | `test_a_second_consumption_of_one_authorization_is_refused_whichever_run_attempts_it` (ledger plan); `test_the_store_offers_no_delete_and_no_overwrite` exists |
| T-44-02 Authorization id used as a path escapes `consumed/` | Tampering | mitigate | `test_a_planted_authorization_id_is_refused_before_any_path_is_built` (ledger plan) |
| T-44-03 Link or junction at `consumed/` redirects the ledger | Tampering | mitigate | `test_a_link_at_consumed_is_refused_on_every_path` and `test_the_consumed_link_check_is_load_bearing` (ledger plan) |
| T-44-04 Malformed or foreign ledger file skipped, spending an id silently | Tampering | mitigate | `test_a_malformed_or_mismatched_ledger_file_is_refused_never_skipped` (ledger plan) |
| T-44-05 Duplicate request writes or journals | Tampering / Repudiation | mitigate | `test_a_duplicate_leaves_the_store_byte_identical_and_publishes_nothing` (duplicate plan) |
| T-44-06 Duplicate path returns a record of a tampered run | Spoofing | mitigate | `test_a_duplicate_of_a_tampered_run_is_refused_with_exit_33` (duplicate plan) |
| T-44-07 Resume runs on changed inputs | Tampering | mitigate | `test_resume_refuses_a_changed_binding` x10 and `test_the_drift_check_is_load_bearing` (resume plan) |
| T-44-08 Resume spends an expired or already-consumed authorization | Elevation | mitigate | `test_an_expired_authorization_at_resume_seals_blocked_and_consumes_nothing`, `..._consumed_...` (resume plan) |
| T-44-09 Crash after the ledger record re-runs the run (double spend, second acquisition) | Elevation | mitigate | `test_crash_matrix_rows` rows 10-17 assert acquisition total and one ledger record; `test_every_write_boundary_has_two_rows` (crash plan) |
| T-44-10 Accepted run left without a terminal outcome on the next invocation | Repudiation | mitigate (closes T-43-12, T-43-52) | `test_crash_matrix_rows` asserts `terminal_state` final and `seal_problems == ()` for all rows; the three Phase 43 tests stay byte-unchanged |
| T-44-11 Matrix silently loses a boundary | Repudiation | mitigate | `test_the_completeness_check_fires_when_a_row_is_dropped` and `..._when_a_publish_is_added` (crash plan) |
| T-44-12 Recovery table undefined for a state | DoS / Repudiation | mitigate | `test_the_decision_table_is_total_over_every_input` (recovery plan) |
| T-44-13 Recovery module gains I/O, network, clock or env reads | Elevation | mitigate | `test_the_recovery_closure_is_exactly_the_declared_set`, `test_the_exact_set_check_fires_on_planted_impure_modules`, network/clock/env sweeps (recovery plan) |
| T-44-14 A late crash rewrites a record or writes a second package | Tampering | mitigate | `test_finish_and_verify_paths_publish_only_missing_files` asserts publish names in the next invocation never repeat an existing name (crash plan); store no-overwrite gate exists |
| T-44-15 Terminal limitation text no longer true (stale consumption sentence) | Repudiation | per DS-1e ruling | per ruling (keep: `accept` with rationale; amend: `test_the_known_limitations_are_the_ruled_texts` updated) |
| T-44-16 In-process crash models but does not execute a hard kill | Repudiation | accept | Rationale: temp residue fabricated by the wrapper; real kill between `mkstemp` and `os.link` leaves exactly that residue and `_is_record_name` ignores it; checked by `test_a_stray_temp_is_ignored_and_never_deleted` |
| T-44-17 Journal write is a twelfth boundary | Repudiation | mitigate (two extra rows) or accept per OQ-6 | `test_the_refusal_journal_boundary_rows` or the accept rationale |
| T-44-18 Store root and journal order change for duplicates | Information | accept | Rationale: probe is read-only; bad-root precedence moves to exit 33, no existing test combines them |
| T-44-19 Pre-Phase-44 stores lack ledger records | Elevation | accept | Rationale: fixture-only scope; the table seals such unsealed runs FAILED and never re-runs them |
| T-44-20 Wrong-worktree interpreter (T-1-28) | Spoofing | mitigate | every verify command uses `./.venv/Scripts/python.exe`; guard hook denies bare `python` |
| T-44-21 Protected worktree damaged by an executor (T-1-11) | Tampering | mitigate | `git status --porcelain` count compared before/after each executor; dispatch prompts name the hand-revert path |

## Open Questions and Developer Stops (RESOLVED: see 44-RULINGS-RESEARCH.md R44-01..10 and 44-RULINGS-PLAN.md R44-11..14; OQ-2 is plan discretion, RUN_OPENED; OQ-5 is R44-01 (d))

**Developer stops (D44-17 rule: a pinned assertion outside the three sites, or a ruled wording that cannot hold literally). Recommend one batched AskUserQuestion before the terminal-code plan is dispatched.**

- **DS-1 (pinned assertions outside D44-17's three).** The Ledger rows 6, 7, 14, 15 and 16 are edits no D44 text names. Proposed ruling text: "Extend D44-17 to cover (a) `tests/test_run_service_entry.py:234-235` (MATRIX gains rows; counts updated), (b) `tests/test_run_service_entry_gates.py` `ENTRY_FIRST_PARTY`, `MEASURED_CLOSURE` and `len == 16` for the new import, (c) the terminal schema reason enums and the BLOCKED `cause_code` plus `CAUSED_CODES`, (d) `replay`'s non-reproducible class and its tests, and (e) one of: **keep** the R43-13 consumption sentence byte-unchanged (recommended: schema, golden, validator and `TERMINAL_SHA256` constants stay; the sentence's own words "before Phase 44" stay literally true and the new FAILED/BLOCKED semantics are documented in the entry docstring and the record's ledger) **or amend** it (re-pins three schema consts, the golden, `_scalars_ok`, the SEALED/BLOCKED/FAILED digests in the entry tests)." The recommended option is least invasive; honest cost: a Phase 44 terminal record then carries a sentence that understates the ledger. [VERIFIED the footprint by grep.]
- **DS-2 (SC3 wording).** ROADMAP SC3 says a second consumption attempt, an expired authorization and a consumed authorization "are each refused and leave the store byte-identical". A fresh refused request is journaled (D42-19/R42-03): one new journal entry. A second consumption attempt that has already opened a run (the loser of the ledger race) cannot leave the store unchanged either: it has written a manifest and three events and will write a BLOCKED terminal record. Proposed reading to rule: "byte-identical" applies to `consumed/` and to `runs/` for the refused-before-run cases, with exactly one new journal entry as the ruled outcome; for the race loser, `consumed/` is byte-identical and the loser's run is sealed BLOCKED. The alternative (refuse before writing anything) would need the ledger read ahead of `submit_request` for every request and a no-journal rule for consumed authorizations, which contradicts D42-19.
- **DS-3 (D44-11 "existing code").** Using `SVC_AUTHORIZATION_EXPIRED` / `SVC_AUTHORIZATION_ALREADY_CONSUMED` themselves as seal reason codes puts them in `STATE_OF_CODE` and breaks the pinned disjointness `code not in taken` (`tests/test_run_service_terminal.py:460-463`). Recommended reading: reason code `SVC_RESUME_AUTHORIZATION_REFUSED` (BLOCKED) with `cause_code` equal to the existing stage-3 code. Needs the developer's confirmation because D44-11 literally says the existing code is the seal code.

**Open questions with a recommendation (planner may proceed unless the developer objects).**

- **OQ-1 Acquisition definition.** Recommended: count `_acquire_document` only; the D44-14 rebuild goes through `_rebuild_document` (§ Pitfall 4). Ask together with DS-1 so D44-16's "at most one acquisition in total" is not silently reinterpreted.
- **OQ-2 Submission token for resume outcomes.** Recommended `RUN_RESUMED`; alternative reuse `RUN_OPENED`. Discretion.
- **OQ-3 Ledger race loser.** Recommended: seal BLOCKED at once (already-consumed reason via DS-3) instead of returning exit 33 with the run at AUTHORIZED (§ Pitfall 6).
- **OQ-4 Ordering of the missing accept events vs the drift check.** Recommended: append R/V/A first (D44-12 literally), then drift, then authorization (§ Pattern 4).
- **OQ-5 Replay of new outcomes.** Recommended: extend `replay`'s non-reproducible class (DS-1d), one replay test per new code.
- **OQ-6 Journal boundary.** Recommended two extra rows (24 total). If the developer wants 22, rule it `accept`.
- **OQ-7 Legacy CONSUMED-without-ledger runs.** Recommended `SEAL_FAILED_INTERRUPTED`, never write a retroactive ledger record.
- **OQ-8 What `-m` does for a duplicate whose pinned files changed.** Today `main` returns exit 34 before `run()`. Recommended: leave `main`'s order unchanged (no D44 ruling reorders it) and document it.

## Recommended Plan Shape (planner's discretion; strictly sequential waves)

| Plan | Content | Gates |
|---|---|---|
| 44-01 | `tests/test_run_service_identity.py` (IDEM-01) | shard/estimates |
| 44-02 | chain: consumption record builder/checker + closed schema + `tests/test_run_service_consumption.py` | chain closure unchanged; schema tests |
| 44-03 | store: ledger publish/read/record read, new code(s), layout docstring line-neutral, `tests/test_run_service_ledger.py` incl. `consumed` link walk and at-most-once | store gates (a)-(g), Pitfall 1 verification, entry-gates `-k environment` |
| 44-04 | **after DS-1/DS-3 rulings**: terminal codes, `CAUSED_CODES`, schema enums and BLOCKED cause, MATRIX rows, terminal tests | `test_run_service_terminal.py`, entry file collection |
| 44-05 | pure `run_service_recovery.py` + totality + closure gates; tripwire 58 -> 59 in the same commit | tripwire node, network/clock sweeps, every `test_demo0_*.py` later |
| 44-06 | entry wiring: shared tail, ledger write before CONSUMED, `main` reads the ledger, duplicate/resume/recovery paths, `_acquire_document`/`_rebuild_document`, replay extension; D44-17's three sites; entry-gates constants | entry, command, replay, entry gates |
| 44-07 | `tests/test_run_service_duplicate.py`, `test_run_service_resume.py` (SC2, SC3, SC4) | each file |
| 44-08 | `tests/test_run_service_crash_matrix.py` (SC5) + phase gate (subset, DEMO-0 in background, line-length, pyproject) | phase gate |

## Sources

### Primary (HIGH confidence: read or measured in this session)
- `src/hayes_verify/run_service_entry.py` (all 1018 lines), `run_service_store.py` (all 770), `run_service_chain.py` (`:1-265, 440-573`), `run_service_terminal.py` (`:1-587`), `run_service_request.py` (`:30-60, 200-460`), `run_service_lifecycle.py`, `demo1a_contracts.py:265-325`, `demo0_component_discovery.py:150-460`.
- `tests/test_run_service_store_gates.py`, `test_run_service_gates.py`, `test_run_service_terminal_gates.py`, `test_run_service_entry_gates.py`, `test_run_service_entry.py` (`:100-460, 600-660, 1030-1300`), `test_run_service_command.py` (`:700-775`), `test_run_service_store.py` (`:40-75, 325-500, 1030-1180`), `test_run_service_store_records.py:260-310`, `test_run_service_request.py:700-770`, `test_run_service_terminal.py:1-60, 255-300, 425-475`, `test_demo1b_consumption_record.py` (needles, rules, sweep), `test_demo1a_profile_boundaries.py:740-1180`, `suite_shards.json`, `suite_estimates.json`.
- Measurements: baseline run of 8 files, 207 passed in 74.11 s; name probe in the venv (`is_success_shaped`, `CONTROL_OUTCOMES`, taken sets, patterns); `grep` of store line numbers 167/200/317; `git diff --quiet -- pyproject.toml` exit 0; `pip list` versions.
- Planning inputs: `44-CONTEXT.md`, `44-DISCUSSION-LOG.md`, `REQUIREMENTS.md:98-112`, `ROADMAP.md` § Phase 44, `STATE.md`, `43-RESEARCH.md`, `43-PATTERNS.md`, `43-VERIFICATION.md:57-62, 140-160`, project `CLAUDE.md`, auto-memory index.

### Secondary / Tertiary
- None. No web sources were needed: the domain is this repository and the stdlib.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `tempfile.mkstemp` names have the form `<prefix><random><suffix>` with the given prefix, so a fabricated `.record-crashN.tmp` is name-compatible with real residue [ASSUMED from stdlib behaviour; the store passes `_TEMPORARY_PREFIX`/`_SUFFIX`] | Pitfall 3 | Row residue assertions would not match real kills; low, because only the leading dot and suffix matter to `_is_record_name` |
| A2 | New test files cost low tens of seconds each; the crash matrix is the largest [ASSUMED from the 74 s / 8 files baseline] | Item 10 | Shard-6 budget; remeasured in Phase 45 and by each plan's single-file run |
| A3 | DEMO-0 reclassification risk is nil for the proposed names [VERIFIED by reading 17 signatures; not yet run] | Item 11 | Caught by the background `test_demo0_*` run in the gate plan |
| A4 | A real SIGKILL leaves exactly the residue the fabricated "before" row creates [ASSUMED; language semantics: `finally` does not run on a kill] | Pitfall 3, T-44-16 | Accepted threat row; no test can execute a kill in-process |
| A5 | Directory mtime changes are not needed for byte-identity checks if the counting seam proves zero publishes [ASSUMED] | Duplicate tests | A snapshot test could miss a created-then-removed temp; mitigated by also asserting zero `_publish_exclusive` calls |
| A6 | The recommended recovery-table rows for "pre-Phase-44 run with CONSUMED but no ledger" and for the journal boundary are not covered by any D44 text | Pattern 4, OQ-6, OQ-7 | Developer may prefer a different disposition; both are flagged as open questions |

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH - no new dependency; versions read from the venv.
- Architecture: MEDIUM-HIGH - the primitives and their pins were read and measured; the decision table, seam names and plan shape are recommendations inside Claude's Discretion.
- Pitfalls: HIGH - each is a measured line number, a read assertion or a probe result.
- Pinned-assertion ledger: HIGH for what is listed; the planner must re-run a grep for `STATE_OF_CODE`, `known_limitations`, `MEASURED_CLOSURE`, `WRITE_REFUSAL_CODES` after the code changes, because the ledger is a snapshot at `d7643fe6fc`.

**Research date:** 2026-10-24
**Valid until:** the next change to any `run_service_*` module, to `schemas/run_service_*`, to `tests/test_run_service_entry_gates.py` or to the shard files, or 30 days, whichever is first.
