# Phase 88: Console Core & Fixture-Only Boundary - Context

**Gathered:** 2026-12-16
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 88 delivers a pure console core. It has no HTTP and no `http.server` import, and is driven by direct function
calls. The core can:
- create or reopen a console workspace;
- build a sandbox repository root;
- prepare a review (request plus authorization);
- record a console approval;
- start one fixture run through the run service;
- list the workspace's runs.

The phase also delivers the fixture-only boundary tests. No core path may reach the network, a subprocess, a live
acquisition or a spent authorization (RCBND-01..04; rulings Q5, OQ-1, OQ-4, OQ-9).

Out of scope:
- the stdlib server adapter, the Host and token checks, HTML and escaping, and the preparation screens (Phase 89,
  including OQ-5 and OQ-8);
- the inspection screens and Export (Phase 90);
- the human checkpoint and the end suite (Phase 91);
- any run-service change (OQ-1);
- any change to the authorization schema (OQ-4);
- any edit to `cli.py` or `pyproject.toml` (Q2).

</domain>

<decisions>
## Implementation Decisions

These are developer selections from this discussion. Every one was the Recommended option. The binding rulings are
OQ-1 (sandbox root, tested), OQ-4 (a separate console record, approve and start as two clicks) and OQ-9 (bump per
phase, named). They are in `.planning/v8.0-RESEARCH-RULINGS.md` and are not restated as new decisions here.

### Workspace and sandbox (OQ-2)
- **D88-01:** The developer passes the workspace as an **absolute path at launch**. The core refuses each of these
  with a coded refusal:
  - a relative or empty path;
  - a link;
  - any path inside the real repository.

  The workspace holds the run store and the sandbox root. It always sits outside the repo, which keeps the credential
  sweep green. No machine path is hardcoded in src.
- **D88-02:** **Create the workspace and write a console marker.**
  - If the directory does not exist but its parent does, the core creates it and writes a console marker file.
  - A directory that already carries the marker is reopened.
  - A non-empty directory without the marker is refused with a code.

  The marker is also what D88-14 checks.
- **D88-03:** **One sandbox repository root per workspace**, built once at creation, next to a single run store. It is
  a src re-implementation of the tests' `_case` (`tests/test_run_service_entry.py:279-297`), with no `tests` import.
  It holds:
  - an empty `.git/`, plus `docs/`, `evidence/`, `generated/` and `.planning/`;
  - byte copies of the five bound demo3 files;
  - **also** `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, because `main` reads the pinned applicability
    bytes from `--repository-root` (`run_service_entry.py:2264`). The tests' `_case` does not need this file because
    they call `run`. Research should confirm the full file list that `main` reads under the root.

  The store root must pass `store.store_root_refusal` against the sandbox root. If the real bound files later drift,
  the run service's own pinned check refuses the start, and that refusal is visible. The console does not re-copy.

### Run call and commit stamp (OQ-10, OQ-3)
- **D88-04:** The core starts a run with **`run_service_entry.main(argv)`**:
  - the request and authorization JSON are written into the workspace;
  - the seven flags point at workspace files, the sandbox root, the store, the corpus, `now` and the commit;
  - `--retained-set` is never passed;
  - the single envelope line is captured with `contextlib.redirect_stdout`, under a single-flight lock.

  Every pre-check stays in service code. `main` calls `run` by its module global (`:2286`), so the RCBND-03 spy on
  `run_service_entry.run` sees the call.
- **D88-05:** `hayes_code_commit` is read from **the real repository's `.git` as plain files**, with no subprocess:
  - read `HEAD`;
  - then read the ref file, or `packed-refs` when there is no loose ref;
  - a value that is not 40 lowercase hex, or a ref that cannot be resolved, refuses the start with a code.

  The run records the commit the console actually ran from. The core's closure must still contain no `*_git_reader`
  module (RCBND-01 denylist).
- **D88-06:** **Single-flight.** A start that arrives while a run is in progress is refused with a coded "busy"
  result. Nothing is queued.
- **D88-07:** **The core catches every exception at each stage boundary** and returns a coded result in the C7 form
  `error <stage>: <ExcType>` (`.planning/v7.2-CLOSE-RULINGS.md:126-135`). The result carries no traceback, path or
  value. Phase 89 and Phase 90 render these results, so the core's contract is fixed in Phase 88.

### Approval record and ids (OQ-4 details)
- **D88-08:** **A fresh authorization id is minted for each review** when the review is created, in the form
  `RSA-CONSOLE-<UTC yyyymmddThhmmss>-<8 random hex>`. It must match `AUTHORIZATION_ID_PATTERN`
  (`RSA-[A-Z0-9][A-Z0-9-]{2,62}`), so the hex is uppercase. Because the id is new for each review, the console never
  meets `RUN_EXISTS` for a new review.
- **D88-09:** **Spent-id refusal before any start.** The core refuses an id that:
  - equals the v6.7 id `V67_RUN_AUTHORIZATION_ID` (read from `run_service_entry`);
  - equals the v4.1 id;
  - is already in the workspace store's ledger (`store.read_consumed_ids`).

  Its named test is `test_console_refuses_the_spent_authorization_ids` (RCBND-03). The v4.1 id must be sourced
  without importing `demo1b_*`, which is on the RCBND-01 denylist. Research picks the route and records it, for
  example a literal checked by a test against its home.
- **D88-10:** **The approver name is typed in with the approve action.** It is required, non-empty, and stored as
  given. Phase 89 escapes it at render. The core reads no environment and no OS account.
- **D88-11:** **The authorization window is 1 hour.** `window_start_utc` is the approval instant and `window_end_utc`
  is one hour later, using the schema's field names in `schemas/run_service_authorization.schema.json`. The run
  service's own start-inclusive, end-exclusive check refuses a late start. The console adds no window logic of its
  own beyond building the record.
- **D88-12:** **A new closed JSON schema for the console approval record.**
  - Fields: `record_kind` (a console approval kind), `approver`, `approved_at`, `review_id`, `authorization_id`.
  - `additionalProperties: false`, with a negative-control test proving that rejection fires.
  - The record is **write-once per review**: a second approve is refused with a code.
  - A start without an approval record is refused. The negative test for that belongs here or in Phase 89
    (RCPREP-02); the planner places it.
  - The authorization schema is unchanged.

  Research must check whether any test pins the population of `schemas/` or `docs/`, before the planner picks the
  schema's home.

### Corpus and store scope (OQ-6, OQ-7)
- **D88-13:** **Both corpora, clean and mismatch.** The reviewer picks one at review creation, and the review records
  the choice. The run reads the corpus **from the real repo's path**, `tests/demo3_run_fixtures/<name>`, passed as
  `--fixture-dir`. This follows the precedent of `scripts/demo5_real_render.py:51`. The core never imports `tests` and
  never spells a `tests/demo3_*.py` stem (governance item 9).
- **D88-14:** **Foreign stores are refused with a code.** Only a workspace that carries the console marker (D88-02) is
  opened. Any other store is refused, including the sealed v6.7 store.
- **D88-15:** **Run listing walks the workspace store's `runs/<run_id>/` directories**, and reads each one through
  `store.read_run`, so the store's own link and path checks apply. There is no second index file.

### Claude's Discretion (agent picks under Q8, recorded as picks, not rulings)
- **Module split.** One core module or more, and their names, are open within the research § 5.1 and § 7 constraints:
  - no `run_service_` or `demo5_` prefix and no `aa4_` prefix;
  - no subpackage;
  - each module is named in the plan, with the `tests/test_demo1a_profile_boundaries.py` count bumped in the same
    plan (OQ-9).

  The research suggests `demo6_console.py` for the core.
- **The review record's shape** (review id, target, commit, corpus choice, authorization id) and the workspace's
  internal layout.
- **The marker file's name and content.**
- **Test file names, and the shard placement in `tests/suite_shards.json`** (RCBND-04). The RCBND-01..03 names are
  *(proposed)* and may be renamed, with the rename recorded.
- **The core's function-level API.** It returns coded results for the Phase 89 adapter to render.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope and rulings
- `.planning/v8.0-MILESTONE-START-RULINGS.md`: Q2 (stdlib, no new dependency, no `pyproject.toml` edit), Q3
  (fixture stores; approval cannot unlock a live run), Q5 (fixture-only, enforced by a named test) and Q8
  (unattended; picks are recorded as picks)
- `.planning/v8.0-RESEARCH-RULINGS.md`: OQ-1, OQ-4 and OQ-9, verbatim
- `.planning/REQUIREMENTS.md`: RCBND-01..04 and their enforcement text, plus Out of Scope
- `.planning/ROADMAP.md` § Phase 88: the four success criteria
- `.planning/v7.2-CLOSE-RULINGS.md:126-135`: the C7 form `error <stage>: <ExcType>` (D88-07)
- `CLAUDE.md`: § Scope (not amended), the threat-model rule (every `mitigate` row names its test), interpreter
  binding and the protected worktree

### Research
- `.planning/research/v8.0/RESEARCH.md`:
  - § 0: findings 1, 3, 4 and 5;
  - § 1: the run-service surface, `main` versus `run`, and the closure table;
  - § 4: the paths the console must never call;
  - § 5.2-5.4: `main`, the sourced values and socketless testing;
  - § 6: the two Q5 tests, the companions and the test-style constraints of the sweeps;
  - § 7: the 17 governance checks;
  - § 8: the Phase 88 sketch.

### Code the core calls or mirrors
- `src/hayes_verify/run_service_entry.py`:
  - `main` (`:2224-2301`): the flags and the pinned and bound-file pre-checks;
  - `run` (`:1878`);
  - `_v67_start_refusal` (`:1851-1858`);
  - `V67_RUN_AUTHORIZATION_ID` (`:217`).
- `src/hayes_verify/run_service_store.py`: `store_root_refusal` (`:332`), `read_run` (`:620`), `read_consumed_ids`
  (`:882`), `v67_consumption_record_exists`, and `V67_CONSUMPTION_RECORD_NAME`.
- `src/hayes_verify/run_service_request.py`: `REQUEST_FIELDS`, `AUTHORIZATION_ID_PATTERN`, `check_request`,
  `check_authorization`, and the window fields.
- `schemas/run_service_authorization.schema.json`: unchanged. `window_start_utc` / `window_end_utc`.
- `tests/test_run_service_entry.py:279-297` (`_case`): the sandbox shape to re-implement in src.
- `tests/test_aa4_launcher_purity.py:104-141` (`import_closure`), `tests/test_demo2_layer_confinement.py`
  (`network_reach_problems`) and `tests/test_demo5_purity.py` (`CLOSURE_PINS`): reuse them by import, never by copy.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `run_service_entry.main`: the one `-m` start, with all its pre-checks. It takes seven flags plus an optional
  `--retained-set`, which the console never passes. It writes one envelope line to stdout.
- `store.read_run`, `read_sealed_files`, `read_journal` and `read_consumed_ids`: the public readers. There is no
  list-runs reader (D88-15).
- `tests/demo3_run_fixtures/clean` and `.../mismatch`: the tracked corpora (D88-13).
- `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`: it must sit under the sandbox root for `main` (D88-03).

### Established Patterns
- Load-bearing legs run in memory (`test_<rule>_is_load_bearing`) and are RED by `AssertionError` first.
  `monkeypatch` may appear only as a test parameter (sweep rule (u)).
- The runtime journey test uses **recording** stubs, not raising ones, because the netblock's `OSError` would be
  swallowed. It must not call `install_network_block()`.
- No `repository_root=REPO_ROOT` in any `run`, `main` or `replay` call (v6.7 sweep rule (d)). The real repo's v6.7
  start refusal is shown by a call that does not trip rule (d); research picks the form.
- No string containing the v6.7 consumption or audit file names, even `+`-folded (rules (a) and (q)). Use
  `store.V67_CONSUMPTION_RECORD_NAME` and `store.v67_consumption_record_exists`.
- Express the `demo1b` denylist by prefix, never by the run module's full name (rule (l)).
- Use `./.venv/Scripts/python.exe` only. Lint only the edited files. Never pass `--basetemp`.

### Integration Points
- The Phase 89 adapter imports only the core. The core's coded results (D88-06, D88-07, D88-09, D88-12, D88-14) are
  what Phase 89 and Phase 90 render.
- From Phase 87 IN-03: a package that lacks a key and is unbound is now refused UNREADABLE, not NOT_BOUND. Phase 90's
  refusal views should note this. There is no Phase 88 action.

</code_context>

<specifics>
## Specific Ideas

- Under Q8, the choices the developer did not discuss are recorded as agent picks, never as rulings.
- Every value the console writes into a record (the approver name, the target) is stored as given. Escaping is the
  renderer's job (Phase 89, RCSRV-03).

</specifics>

<deferred>
## Deferred Ideas

None came up in discussion. OQ-5 (classification) and OQ-8 (access control and accessibility split) belong to Phase
89 by the roadmap, and are not deferred ideas.

</deferred>

---

*Phase: 88-console-core-fixture-only-boundary*
*Context gathered: 2026-12-16*
