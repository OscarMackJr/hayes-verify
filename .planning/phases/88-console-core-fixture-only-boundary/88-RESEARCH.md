# Phase 88: Console Core & Fixture-Only Boundary - Research

**Researched:** 2026-12-16 (HEAD feb9c13c1d, branch `planning/aa4-d8-milestone`)
**Domain:** a network-free, stdlib-only console core over the run service (`run_service_entry.main`), with
fixture-only boundary tests. No HTTP, no new dependency, no run-service change.
**Confidence:** HIGH for every code fact (each cited at file:line and, where marked "probed", measured by a
read-only script run from the session scratchpad under `./.venv/Scripts/python.exe`: a fixture run in a
throwaway directory outside the repository, nothing written under the repo). MEDIUM for the module split and
the plan/wave breakdown (recommendations, agent picks under Q8).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

These are developer selections from the discussion. Every one was the Recommended option. The binding rulings are
OQ-1 (sandbox root, tested), OQ-4 (a separate console record, approve and start as two clicks) and OQ-9 (bump per
phase, named). They are in `.planning/v8.0-RESEARCH-RULINGS.md` and are not restated as new decisions here.

**Workspace and sandbox (OQ-2)**
- **D88-01:** The developer passes the workspace as an **absolute path at launch**. The core refuses each of these
  with a coded refusal: a relative or empty path; a link; any path inside the real repository. The workspace holds
  the run store and the sandbox root. It always sits outside the repo, which keeps the credential sweep green. No
  machine path is hardcoded in src.
- **D88-02:** **Create the workspace and write a console marker.** If the directory does not exist but its parent
  does, the core creates it and writes a console marker file. A directory that already carries the marker is
  reopened. A non-empty directory without the marker is refused with a code. The marker is also what D88-14 checks.
- **D88-03:** **One sandbox repository root per workspace**, built once at creation, next to a single run store. It
  is a src re-implementation of the tests' `_case` (`tests/test_run_service_entry.py:279-297`), with no `tests`
  import. It holds: an empty `.git/`, plus `docs/`, `evidence/`, `generated/` and `.planning/`; byte copies of the
  five bound demo3 files; **also** `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, because `main` reads the
  pinned applicability bytes from `--repository-root` (`run_service_entry.py:2264`). The tests' `_case` does not
  need this file because they call `run`. Research should confirm the full file list that `main` reads under the
  root. The store root must pass `store.store_root_refusal` against the sandbox root. If the real bound files later
  drift, the run service's own pinned check refuses the start, and that refusal is visible. The console does not
  re-copy.

**Run call and commit stamp (OQ-10, OQ-3)**
- **D88-04:** The core starts a run with **`run_service_entry.main(argv)`**: the request and authorization JSON are
  written into the workspace; the seven flags point at workspace files, the sandbox root, the store, the corpus,
  `now` and the commit; `--retained-set` is never passed; the single envelope line is captured with
  `contextlib.redirect_stdout`, under a single-flight lock. Every pre-check stays in service code. `main` calls
  `run` by its module global (`:2286`), so the RCBND-03 spy on `run_service_entry.run` sees the call.
- **D88-05:** `hayes_code_commit` is read from **the real repository's `.git` as plain files**, with no
  subprocess: read `HEAD`; then read the ref file, or `packed-refs` when there is no loose ref; a value that is not
  40 lowercase hex, or a ref that cannot be resolved, refuses the start with a code. The run records the commit the
  console actually ran from. The core's closure must still contain no `*_git_reader` module (RCBND-01 denylist).
- **D88-06:** **Single-flight.** A start that arrives while a run is in progress is refused with a coded "busy"
  result. Nothing is queued.
- **D88-07:** **The core catches every exception at each stage boundary** and returns a coded result in the C7 form
  `error <stage>: <ExcType>` (`.planning/v7.2-CLOSE-RULINGS.md:126-135`). The result carries no traceback, path or
  value. Phase 89 and Phase 90 render these results, so the core's contract is fixed in Phase 88.

**Approval record and ids (OQ-4 details)**
- **D88-08:** **A fresh authorization id is minted for each review** when the review is created, in the form
  `RSA-CONSOLE-<UTC yyyymmddThhmmss>-<8 random hex>`. It must match `AUTHORIZATION_ID_PATTERN`
  (`RSA-[A-Z0-9][A-Z0-9-]{2,62}`), so the hex is uppercase. Because the id is new for each review, the console
  never meets `RUN_EXISTS` for a new review.
- **D88-09:** **Spent-id refusal before any start.** The core refuses an id that: equals the v6.7 id
  `V67_RUN_AUTHORIZATION_ID` (read from `run_service_entry`); equals the v4.1 id; is already in the workspace
  store's ledger (`store.read_consumed_ids`). Its named test is `test_console_refuses_the_spent_authorization_ids`
  (RCBND-03). The v4.1 id must be sourced without importing `demo1b_*`, which is on the RCBND-01 denylist.
  Research picks the route and records it, for example a literal checked by a test against its home.
- **D88-10:** **The approver name is typed in with the approve action.** It is required, non-empty, and stored as
  given. Phase 89 escapes it at render. The core reads no environment and no OS account.
- **D88-11:** **The authorization window is 1 hour.** `window_start_utc` is the approval instant and
  `window_end_utc` is one hour later, using the schema's field names in
  `schemas/run_service_authorization.schema.json`. The run service's own start-inclusive, end-exclusive check
  refuses a late start. The console adds no window logic of its own beyond building the record.
- **D88-12:** **A new closed JSON schema for the console approval record.** Fields: `record_kind` (a console
  approval kind), `approver`, `approved_at`, `review_id`, `authorization_id`. `additionalProperties: false`, with a
  negative-control test proving that rejection fires. The record is **write-once per review**: a second approve is
  refused with a code. A start without an approval record is refused. The negative test for that belongs here or
  in Phase 89 (RCPREP-02); the planner places it. The authorization schema is unchanged. Research must check
  whether any test pins the population of `schemas/` or `docs/`, before the planner picks the schema's home.

**Corpus and store scope (OQ-6, OQ-7)**
- **D88-13:** **Both corpora, clean and mismatch.** The reviewer picks one at review creation, and the review
  records the choice. The run reads the corpus **from the real repo's path**, `tests/demo3_run_fixtures/<name>`,
  passed as `--fixture-dir`. This follows the precedent of `scripts/demo5_real_render.py:51`. The core never
  imports `tests` and never spells a `tests/demo3_*.py` stem (governance item 9).
- **D88-14:** **Foreign stores are refused with a code.** Only a workspace that carries the console marker (D88-02)
  is opened. Any other store is refused, including the sealed v6.7 store.
- **D88-15:** **Run listing walks the workspace store's `runs/<run_id>/` directories**, and reads each one through
  `store.read_run`, so the store's own link and path checks apply. There is no second index file.

### Claude's Discretion (agent picks under Q8, recorded as picks, not rulings)
- **Module split.** One core module or more, and their names, are open within the research section 5.1 and 7
  constraints: no `run_service_` or `demo5_` prefix and no `aa4_` prefix; no subpackage; each module is named in
  the plan, with the `tests/test_demo1a_profile_boundaries.py` count bumped in the same plan (OQ-9). The research
  suggests `demo6_console.py` for the core.
- **The review record's shape** (review id, target, commit, corpus choice, authorization id) and the workspace's
  internal layout.
- **The marker file's name and content.**
- **Test file names, and the shard placement in `tests/suite_shards.json`** (RCBND-04). The RCBND-01..03 names are
  *(proposed)* and may be renamed, with the rename recorded.
- **The core's function-level API.** It returns coded results for the Phase 89 adapter to render.

### Deferred Ideas (OUT OF SCOPE)
None came up in discussion. OQ-5 (classification) and OQ-8 (access control and accessibility split) belong to
Phase 89 by the roadmap, and are not deferred ideas. Out of scope for Phase 88: the stdlib server adapter, Host and
token checks, HTML and escaping, the preparation screens (Phase 89); the inspection screens and Export (Phase 90);
the human checkpoint and the end suite (Phase 91); any run-service change (OQ-1); any change to the authorization
schema (OQ-4); any edit to `cli.py` or `pyproject.toml` (Q2).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RCBND-01 | No console code path reaches the network, a subprocess or a live acquisition; static closure test plus runtime journey test with recording stubs, each with an in-memory load-bearing leg | Measured closure of the run-service modules (Finding 3); helper reuse (`import_closure`, `network_reach_problems`); recorder pattern (Finding 8); the aa4 denylist conflict (Finding 3) |
| RCBND-02 | Runs start only in a console-built sandbox root; real repo's v6.7 refusal still fires; no consumption record under the sandbox | Exact file list `main` reads (Finding 1); real-repo refusal form that avoids sweep rule (d) (Finding 7); probed fixture run leaves `.planning/` empty |
| RCBND-03 | Never passes `retained_set_directory`, never passes `consumption=`, never calls `publish_v67_consumption_record`, never uses a spent or ledgered id | Spent-id sources and the v4.1 finding (Finding 2); signatures for the spies (Finding 9); `main` omits the retained key entirely |
| RCBND-04 | Every new src module in the module-count pin, bumped in the plan that adds it; every new test file in one shard | Pin location and the exact edit (Finding 4); shard manifest mechanics and traps (Finding 5) |
</phase_requirements>

## Summary

The core can be built on `run_service_entry.main` exactly as D88-04 decides, and a probed fixture run in a
throwaway sandbox ends `SEALED`, exit 0, with `.planning/` empty and the ledger written only in the workspace
store. Six files, not five, are read under `--repository-root` (the five bound demo3 files plus the pinned
applicability file); nothing else is opened (probed with an audit hook over `open`).

Four findings change the plan and are not in CONTEXT.md. (1) **`tmp_path` is inside the real repository**:
`pyproject.toml` `addopts = "--basetemp=.pytest-temp"` makes every pytest temp directory a child of the repo, so
D88-01's "refuse any path inside the real repository" would refuse every `tmp_path` workspace. Workspace tests
must use an outside-repo directory (`tempfile.TemporaryDirectory`, precedent in 6 test files). (2) **The v4.1
authorization has no `RSA-` id at all**: `.planning/v4.1-DEMO1B-CONSUMPTION.json` carries no authorization id and
no RSA string exists for v4.1 anywhere in src, docs or schemas; D88-09's "the v4.1 id" has no literal to check.
A route is proposed (structural prefix rule plus named literals). (3) **The run-service closure already contains
`aa4_run_record_sink` and `run_service_retained`** (18 first-party modules), so the RCBND-01 denylist for the
`aa4_` prefix and `run_service_retained` can only apply to the core's direct imports, with
`aa4_run_record_sink` allowlisted by name for the closure. (4) **A new test file must be committed in the same
commit that adds it to `tests/suite_shards.json`**: `test_the_manifest_untracked_files_are_pinned` fails on any
manifest file that is untracked at HEAD.

**Primary recommendation:** two modules (pure records, impure core), three plans in three waves, the module-count
pin bumped 67 to 68 to 69 in the plan that commits each module, boundary tests in a separate third plan, and
every guard in the core called by a module-global name so an in-memory `monkeypatch` disarm can reach it.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Workspace create/reopen, marker, path refusals | Console core (filesystem) | -- | Phase 88 core owns D88-01/02/14; the adapter (Phase 89) only passes a string |
| Sandbox repository root build | Console core (filesystem) | Run service (verifies bytes) | Core copies six files; run service's pinned checks refuse drift (D88-03) |
| Review record, id minting, approval record, spent-id predicate | Console core (pure part) | -- | Deterministic given inputs; testable without disk |
| Run start | Run service (`main`) | Console core (argv, lock, capture) | Every pre-check stays in service code (D88-04) |
| Commit stamp | Console core (reads real `.git` files) | -- | No subprocess allowed (D88-05) |
| Run listing | Run store readers | Console core (walk) | D88-15; store's link and path checks apply |
| Rendering coded results | Phase 89/90 adapter | -- | Out of scope here; the core's result contract is what Phase 88 fixes |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python stdlib (`json`, `pathlib`, `os`, `re`, `contextlib`, `io`, `threading`, `secrets`, `datetime`, `hashlib`) | 3.12.10 (venv, probed) | Everything in the core | Q2: no new dependency; all already used by the run-service closure except `contextlib`, `io`, `threading`, `secrets` |
| `hayes_verify.run_service_entry` / `run_service_store` / `run_service_request` / `run_service_lifecycle` | in tree | The run, the store readers, the request constants, the states | The only supported start (`main`) and readers |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| pytest | 8.4.2 (`>=8,<9`) | Tests | All tests; `monkeypatch` only as a test parameter |
| jsonschema | 4.26.0 (project dependency `>=4.23,<5`, `pyproject.toml:12`) | `Draft202012Validator` in the schema test only | Tests; the src hand-check does not import it (the run service hand-checks its schemas, `run_service_terminal.py:4`) |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| `main(argv)` | `run(...)` with re-implemented pre-checks | Ruled in D88-04; `run` would let a bound-file drift seal BLOCKED instead of exit 34 |
| `tempfile.TemporaryDirectory` in tests | injecting a stand-in "real root" parameter | Both are recommended together (Finding 6); the parameter lets a hermetic test avoid the real `.git` |

**Installation:** none. **Version verification:** `./.venv/Scripts/python.exe --version` printed 3.12.10;
`jsonschema` 4.26.0 imported from the venv; pytest 8.4.2 per the milestone research.

## Package Legitimacy Audit

No external package is installed or recommended in this phase. `jsonschema` and `pytest` are existing project
dependencies (`pyproject.toml`). slopcheck not run (nothing to check).

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
developer string (absolute path)                      Phase 89 adapter (later)
        |                                                    |
        v                                                    v
[open_workspace] --refuse--> coded result (relative/empty/link/inside repo/foreign/non-empty)
        | marker written (new) or checked (reopen)
        v
 <workspace>/ console marker + store/ + repo/ (sandbox: .git/ docs/ evidence/ generated/ .planning/ + 6 byte copies)
        |
[create_review(target, commit, corpus)] -> mint RSA-CONSOLE-... id -> request.json (pure checks: evaluate_request stage 1/2)
        |
[approve_review(review, approver)] -> write-once approval.json (closed record) -> authorization.json (window now..now+1h)
        |
[start_run(review)] -> refuse: no approval | spent id (V67, V66 draft, ledger, non-console prefix) | busy (lock)
        |                    read real .git HEAD/ref as plain files -> hayes_code_commit (40 hex)
        v
   lock held: redirect_stdout( run_service_entry.main(argv 7 flags, no --retained-set) )
        |   main: pinned file (exit 34), five bound files (exit 34), ledger read, run(...) -> store
        v
   envelope line -> parse -> coded result (C7 form on any exception)
        |
[list_runs] -> workspace store runs/<run_id>/ -> store.read_run (+ read_sealed_files) -> rows
```

### Recommended Project Structure (recommendation; agent pick under Q8)
```
src/hayes_verify/
  demo6_console_records.py   # pure: review/approval record shape + hand checks, id minting format,
                             #   spent-id predicate inputs, C7 result builder, coded-result constants
  demo6_console.py           # impure: workspace, marker, sandbox, commit reader, start (main), listing
schemas/
  console_approval.schema.json   # closed approval record (D88-12); no run_service_ prefix
tests/
  test_demo6_console_records.py
  test_demo6_console_core.py
  test_demo6_console_boundary.py   # RCBND-01..03 named tests and their load-bearing legs
```
One-module alternative: everything in `demo6_console.py` (pin 67 to 68 once). Two modules mirror the repo's
pure/impure precedent (`run_service_chain` pure / `run_service_store` impure, D42-08/09) and keep the records
module's closure tiny; the cost is a second pin bump. Either satisfies OQ-9 if each bump is named.

### Pattern 1: guard called by module-global name (so an in-memory disarm reaches it)
**What:** every refusal the tests must prove load-bearing (`_spent_id_problem`, `_sandbox_problem`,
`_workspace_path_problem`, `_approval_problem`) is a module-level function invoked as a bare global name.
**Example (the existing form to copy):** `tests/test_demo5_read_model.py:1631-1645`
`test_the_missing_key_refusals_are_load_bearing`: `monkeypatch.setattr(read_model, "_records_shape_problem",
no_shape_problem)`, assert the disarmed outcome is the raw failure, `monkeypatch.undo()`, assert the coded
refusal returns. `monkeypatch` appears only as the test parameter (sweep rule (u)).
**Do not** use `globals()["name"]` with a non-literal key, `getattr/setattr/hasattr` with non-literal names,
`vars()`, `locals()`, `__dict__` (crash-matrix dynamic-access pin, `tests/test_run_service_crash_matrix.py:5812-6070`).

### Pattern 2: C7 stage guard
`step + ": " + type(error).__name__`, printed as `error <stage>: <ExcType>`
(`scripts/demo5_real_render.py:221-223`, ratified at `.planning/v7.2-CLOSE-RULINGS.md:126-135`). Never `str(error)`,
never a path. Implement as one pure function in the records module and one `try/except Exception` per stage in the
core (`# noqa: BLE001` is NOT allowed to be added casually: D12-08 bars new `# noqa`; check whether BLE is even
selected: `pyproject.toml` ruff config selects only the defaults plus E501, so no noqa is needed).

### Pattern 3: single-flight
No lock pattern exists in src (grep for `threading`, `Lock(`, `acquire(` over `src/hayes_verify` found none). Use
one module-level `threading.Lock`, `acquire(blocking=False)`, `try/finally release`. Busy returns a coded result;
nothing is queued (D88-06). A test holds the lock itself (`console._START_LOCK.acquire()`) and asserts the busy
code, then releases; no real thread is needed.

### Anti-Patterns to Avoid
- **Passing the real repository root to `run`/`main`/`replay`** (sweep rule (d); also the v6.7 refusal would fire).
- **`repository_root=REPO_ROOT` spelled in any test call** to `run`/`main`/`replay`/publish (rule (d) matches the
  name `REPO_ROOT` as Name or Attribute, `tests/test_v67_consumption_record.py:697-712`).
- **A string constant equal to an outcome word** (`PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`,
  `AUTHORITY_GAP`, `NOT_APPLICABLE`) in any src module (pinned 13 sites, `test_demo1a_profile_boundaries.py:590-604,1093-1109`).
  Terminal states `SEALED`/`BLOCKED`/`FAILED` are fine; read them from `lifecycle`.
- **Text-mode copies of the bound files.** Use `read_bytes()`/`write_bytes()`; the pins are sha256 of exact bytes
  (autocrlf risk, memory note).
- **`Path.open`/`open`/`print`/`os.open` call sites in the core.** `import_closure` records any call whose name is
  `open`, `print`, `compile`, `eval`, `exec`, `input`, `breakpoint`, `__import__`, `import_module` as a "dynamic"
  site (`tests/test_aa4_launcher_purity.py:51-63,137-140`); the closure pin includes the dynamic set, so each new
  site changes the pin. Use `Path.read_bytes`/`write_bytes`; for write-once use `Path.touch(exist_ok=False)` then
  `write_bytes` (or `os.link` from a temp name as the store does, `run_service_store.py:939-975`).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Request/authorization validation | own checks | `request_contract.evaluate_request` / `check_request` / `check_profile_and_control_set` (`run_service_request.py:286-293,496`) | Pure, already the run's own stage checks |
| Store root checks | own link/overlap checks for the store | `store.store_root_refusal(store_root=, repository_root=)` (`run_service_store.py:332`) | Refuses evidence/generated/.planning/root/link/no-`.git`/non-local drive |
| Workspace-vs-repo overlap | own path comparison | `run_service_entry.paths_overlap(str, str)` (`:1021`, Windows case-folded, component-wise, lexical) | Refuses workspace inside the repo and an ancestor of the repo in one call |
| Ledger read | own listing of `consumed/` | `store.read_consumed_ids(...)` (`:882`) | Validates every record |
| Run read | own file reads | `store.read_run`, `read_sealed_files`, `read_journal` | Link-free and path checks |
| Authorization id pattern | own regex | `request_contract.AUTHORIZATION_ID_PATTERN` (`:63`) with `re.fullmatch` | Single source |
| Closure and network analysis in tests | copies of the analysers | import `import_closure`, `_spec_path`, `_targets` from `test_aa4_launcher_purity`, `network_reach_problems`, `FORBIDDEN_TOPS` from `test_demo2_layer_confinement` | `tests/test_demo5_purity.py:14-15,359-367` asserts imported-not-copied; do the same |
| Envelope exit code | own mapping | `run_service_entry.exit_code_of(envelope)` (`:2011`), `ENVELOPE_KEYS` (`:188-197`) | Ruled table |

**Key insight:** the only genuinely new code is the filesystem workspace, the sandbox copy, the plain-file commit
reader, the lock/capture wrapper, and the closed approval record. Everything that refuses is already in service code.

## Runtime State Inventory

Not a rename/refactor/migration phase: omitted.

## Common Pitfalls

### Pitfall 1: `tmp_path` workspaces are inside the real repository
**What goes wrong:** D88-01 refuses a workspace inside the real repo; every `tmp_path` test workspace is refused.
**Why:** `pyproject.toml` `[tool.pytest.ini_options] addopts = "--basetemp=.pytest-temp"` (probed: `.pytest-temp`
is a real, gitignored directory at the repo root, `.gitignore:9`). CLAUDE.md and the guard hook forbid passing
`--basetemp` on the command line, so the base cannot be moved.
**How to avoid:** positive-path tests build the workspace under `tempfile.TemporaryDirectory()` (system temp,
outside the repo; precedent `tests/test_aa4_suite_credential_sweep.py:458`,
`tests/test_demo0_execution_path_reconciliation.py:159,612`, `tests/test_demo0_summary_mutation_kills.py:344`). The
"inside the real repository" refusal test uses a path under the real root and asserts nothing was created.
Also give the core's public functions a keyword-only `repository_root` default derived from
`Path(__file__).resolve().parents[2]` (precedent: `riskmvp_fetch.py:158`, `aa4_run_record_sink.py:43`,
`demo0_authority_record.py:136`), so a hermetic test can inject a stand-in. **Warning sign:** a workspace test
passing under `tmp_path` and failing in the end suite, or the reverse.

### Pitfall 2: the closure contains modules the RCBND-01 text lists as denied
**What goes wrong:** a naive "closure disjoint from `aa4_` prefix and `run_service_retained`" is red from day one.
**Why:** probed closure of `run_service_entry` (first-party, 18): `aa4_run_record_sink`, `demo1a_assessment_package_writer`,
`demo1a_contracts`, `demo2_evidence_acquisition`, `demo2_supplied_artifact_seam`, `demo3_comparison_kinds`,
`demo3_control_collectors`, `demo3_control_evaluators`, `demo3_fixture_run`, `hayes_verify`, `run_service_chain`,
`run_service_entry`, `run_service_lifecycle`, `run_service_recovery`, `run_service_request`, `run_service_retained`,
`run_service_store`, `run_service_terminal`. `run_service_entry.py:181` imports `run_service_retained` directly;
`demo3_fixture_run.py:34` imports `aa4_run_record_sink`.
**How to avoid:** apply the denylist as two checks. Direct imports of the core (and records module) must not name
`run_service_retained`, any `aa4_*`, or anything below. The whole closure must be disjoint from `riskmvp_fetch`,
prefix `demo1b_`, `fixture_package_launcher`, suffix `_git_reader`, `provenance`, `cli`, `demo1a_run_entrypoint`,
and from every `aa4_*` module except the one allowlisted name `aa4_run_record_sink` (tops: `__future__`, `hashlib`,
`json`, `jsonschema`, `pathlib`, `typing`; no forbidden top, probed). Record this as an agent pick: it narrows the
literal reading of RCBND-01 only where the run service itself forces it. Then pin the closure exactly (Finding 3).

### Pitfall 3: a new test file must be tracked when the manifest edit lands
**What goes wrong:** `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`
(`:424-433`) fails for any file listed in `tests/suite_shards.json` that is not tracked at HEAD (13 pinned
exceptions are Wave 2D files; "never commit a Wave 2D file to make this pass").
**How to avoid:** the plan's commit of the new test file includes the manifest edit in the same commit; never run
the partition tests between editing the manifest and committing.

### Pitfall 4: spent-id test disarm that really runs a V67-id run
**What goes wrong:** disarming the spent-id refusal and then calling the real `main` with the V67 id writes a v6.7
consumption record under the sandbox (`run_service_entry.py:1706-1708`). It is a throwaway sandbox, but it is the
exact write the milestone forbids, performed deliberately.
**How to avoid:** the load-bearing leg replaces `entry.main` (or `entry.run`) with a recording stub returning a
canned envelope, so the disarmed refusal is shown by "the stub was called with the V67 id" and nothing executes.

### Pitfall 5: `redirect_stdout` is process-global
The lock in D88-06 protects the capture; under a threaded server (Phase 89) any other thread printing to stdout
during a start leaks into the capture. The core must not print; Phase 89 must not write to stdout. Note for the
Phase 89 plan; no Phase 88 action beyond the lock and "core never prints" (a test: the core module has no `print`
call, covered by the dynamic-site pin).

### Pitfall 6: RED by ImportError (memory)
For new modules, an executor writes tests, sees `ImportError`, and calls that RED. The ruled-out shortcut
(`85-02-SUMMARY` "RED evidence"). Either create the module skeleton with coded `NOT_IMPLEMENTED` results in the
first task so tests fail by `AssertionError`, or take RED from the in-memory disarm legs (which are RED by
`AssertionError` by construction). Make "RED by AssertionError, never ImportError" a hard acceptance line.

### Pitfall 7: junction cleanup
Link-refusal tests create junctions with `_winapi.CreateJunction` (precedent `tests/test_run_service_store.py:91-99`
with a registry that removes them). Remove with `os.rmdir`, never `shutil.rmtree` (follows into the target); a
dangling junction in the repo broke six tests before (memory). Keep junctions under the outside-repo temp
directory. Symlinks may be unavailable (precedent returns None and skips that row).

### Pitfall 8: the module-count pin counts TRACKED modules at HEAD
`test_the_module_scope_figures_are_the_measured_set` (`test_demo1a_profile_boundaries.py:1450-1586`) reads the
tracked set (`_tracked_module_names()`, Phase 66/71), so an untracked new module does not move it; the bump to 68
must be committed together with the module commit or the test is red in one direction or the other. Edit the
docstring history paragraph too (every prior bump added one).

## Code Examples

### Sandbox builder (src re-implementation of `_case`, probed to produce a SEALED run)
```python
# Source: tests/test_run_service_entry.py:279-297 (shape); run_service_entry.py:229-258 (the six paths)
BOUND = tuple(entry.PINNED_BOUND_FILE_SHA256S)          # five 'docs/demo3/...' relative paths
PINNED = entry.PINNED_APPLICABILITY_RELATIVE_PATH       # 'docs/run_service/PINNED_APPLICABILITY_RECORDS.json'

def build_sandbox(sandbox: Path, real_root: Path) -> None:
    for name in (".git", "docs", "evidence", "generated", ".planning"):
        (sandbox / name).mkdir(parents=True)
    for relative in (*BOUND, PINNED):
        target = sandbox / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((real_root / relative).read_bytes())   # bytes, never text mode
```
Reading the constants from `entry` keeps the six paths single-sourced; a test asserts the sandbox listing equals
exactly those six files plus the five empty directories.

### The seven flags (`run_service_entry.py:923-954`, probed)
```python
argv = ["--request", str(request_path), "--authorization", str(authorization_path),
        "--fixture-dir", str(real_root / "tests" / "demo3_run_fixtures" / corpus_name),
        "--store-root", str(store), "--repository-root", str(sandbox),
        "--now", now_z, "--hayes-commit", commit40]       # exactly 14 tokens; never --retained-set
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    code = entry.main(argv)
envelope = json.loads(buffer.getvalue())                    # one line
assert set(envelope) == set(entry.ENVELOPE_KEYS) and code == entry.exit_code_of(envelope)
```
All five path flags must be absolute and non-empty or `main` answers exit 35 (`_paths_absolute`, `:957-976`).
`corpus_name` must be checked against `("clean", "mismatch")` before the path is built (D88-13).

### Commit from `.git` as plain files (D88-05; no existing src analog)
Both existing readers use `subprocess` (`demo0_git_reader.py:103,320`, `demo1a_git_reader.py:95,265`), so this is
new code. Probed on this checkout: `.git/HEAD` = `ref: refs/heads/planning/aa4-d8-milestone`, the loose ref file
exists, and `.git/packed-refs` also exists.
```python
def read_commit(git_dir: Path) -> str | None:
    head = (git_dir / "HEAD").read_bytes().decode("ascii").strip()
    if head.startswith("ref: "):
        ref = head[5:]
        loose = git_dir / ref
        value = loose.read_bytes().decode("ascii").strip() if loose.is_file() else _packed(git_dir, ref)
    else:
        value = head                                     # detached
    return value if value and re.fullmatch("[0-9a-f]{40}", value) else None
```
`_packed` reads `packed-refs`, skips `#` and `^` lines, splits `"<sha> <ref>"`. Refuse (coded) when `.git` is a
file (a linked worktree's `gitdir:` pointer) or when any read raises: agent pick, avoids reimplementing
`commondir`. Reject a `ref:` value containing `..` or an absolute path before joining.

### Recording call-through spy on `run` (journey test)
```python
real_run = entry.run
calls: list[dict] = []
def spy(request, authorization, **keywords):
    calls.append(keywords)
    return real_run(request, authorization, **keywords)
monkeypatch.setattr(entry, "run", spy)   # main resolves `run` by module global at call time (:2286)
...
assert "retained_set_directory" not in calls[0]    # main passes **{} when --retained-set is absent (:2279-2283)
assert Path(calls[0]["repository_root"]) == sandbox
```
For the read-model leg, recorders on `demo5_read_model.build_results`, `demo5_report.render_report` and
`store.publish_v67_consumption_record` must stay empty (the Phase 88 core calls none of them). The signatures:
`build_results(*, package, manifest, terminal, events, fixture_manifest, retained_set=None, consumption=None,
_table=None, _schema=None)` (`demo5_read_model.py:496-507`), `render_report(*, package, manifest, terminal, events,
fixture_manifest, retained_set=None, consumption=None) -> str` (`demo5_report.py:356-365`),
`store.read_run(*, run_id, store_root, repository_root) -> (manifest_bytes, ((name, bytes), ...))`
(`run_service_store.py:620-622`), and `run(request, authorization, *, applicability_records, fixture_directory,
consumed_ids, now, hayes_code_commit, store_root, repository_root, retained_set_directory=None)`
(`run_service_entry.py:1878-1890`). Note the read model's parameter is `retained_set` (a tuple of bytes) and the
run's is `retained_set_directory`; the spy must assert on both spellings plus `consumption`.

### Id minting (D88-08, probed against the pattern)
`"RSA-CONSOLE-" + now.strftime("%Y%m%dT%H%M%S") + "-" + secrets.token_hex(4).upper()` is 36 characters, all in
`[A-Z0-9-]`, and `re.fullmatch(request_contract.AUTHORIZATION_ID_PATTERN, ...)` holds. The id is minted in the
core (clock and entropy are impure); the records module only validates the shape.

## Specific Research Items (answers)

### 1. Every file the sandbox must contain (probed, `sys.addaudithook` on `open` during a real `main` call)
Opened under `--repository-root`: exactly six files and nothing else.
- `docs/demo3/PER_CONTROL_DESIGN_RECORD.json`, `docs/demo3/DESIGN_RULING_RECORD.json`,
  `docs/demo3/CRITERIA_RULING_RECORD.json`, `docs/demo3/FIXTURE_RUN_PACKAGE.schema.json`,
  `docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.schema.json` (`PINNED_BOUND_FILE_SHA256S`, `run_service_entry.py:242-258`;
  read by `_bound_files_pinned` `:662-676`, `main` `:2267`, and again by `run` through `_RUN_BOUND_FILE_CHECKS` `:315-317`,
  and by `demo3_fixture_run.py:50-54,169-187`).
- `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` (`PINNED_APPLICABILITY_RELATIVE_PATH`, `:229-231`; read at
  `:865-870` called from `:2264`; sha256 pinned at `:232-234`).
Directories required: `.git` (existence only: `store._is_repository_root` checks `.git` exists,
`run_service_store.py:258-265`), and `evidence`, `generated`, `.planning` (the store's protected-tree checks
resolve them; the tests' `_case` creates all four, `docs/` comes from the copies). Existence-only probes with no
open: `.planning/` close marker and record (`store.v67_close_marker_exists`, `v67_consumption_record_exists`,
`:918-936`). The probe run: exit 0, `SEALED`, `.planning/` empty afterwards, store has `consumed/` and `runs/`.
Not read: `RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` (constants live in `run_service_request.py:75-100`),
`TERMINAL_RECORD_GOLDEN.json`. The mismatch corpus also seals (exit 0); run id is the sha256 of the six request
fields, so the same request and id gives the same `run_id` for either corpus: the fresh id per review (D88-08)
is what keeps runs distinct. Negative control for the test: deleting the applicability file gives exit 34
(`SVC_APPLICABILITY_FILE_UNREADABLE`); altering one bound byte gives `SVC_BOUND_FILE_DIGEST_MISMATCH`.

### 2. Spent-id sources (and a finding against D88-09's premise)
- v6.7: `run_service_entry.V67_RUN_AUTHORIZATION_ID = "RSA-V67-RISKMVP-42AA362C"` (`:217`). Read it from the module
  (no new literal needed). `run` writes the repository record when a request carries it (`:1706-1708`), even in a
  sandbox, so the console refusal is the only thing that stops that write.
- v6.6 draft: `RSA-V66-RISKMVP-42AA362C` (never run; window unset): `docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json`.
  Test files already carry it (`tests/test_v67_run_package.py:1097`, `tests/test_v66_run_package.py:55`).
- **v4.1: there is no id.** `.planning/v4.1-DEMO1B-CONSUMPTION.json` has no `authorization_id`; its authorization is
  a ruling record (`ruling_record.commit e92a5c7ad69653a36d3b977fa19e79033edbba5c`), item ids `AUTHZ`/`SCOPE`. A
  search for `RSA-[A-Z0-9][A-Z0-9-]{2,62}` over src, docs, schemas and scripts finds only the v6.6 and v6.7 ids.
  `AA4-BLUTO-ONE-RUN-002` (expired unused; `src/hayes_verify/aa4_real_evidence.py:8`) does not match the
  authorization pattern at all. `demo1b_*` has no authorization-id constant.
- Ledger: `store.read_consumed_ids(store_root=, repository_root=)` (`:882`), per workspace store; the sealed v6.7
  store is never opened (D88-14).
**Recommended route (agent pick, record as a pick; not a ruling):** the refusal predicate is the conjunction of
(a) a structural rule: a console-minted id must fullmatch `RSA-CONSOLE-[0-9]{8}T[0-9]{6}-[0-9A-F]{8}`, which
excludes every id that exists in the repository, v4.1 included; (b) named exact refusals for the V67 id (read from
`entry`) and the V66 draft id (a literal built from fragments, checked by a test against its home file
`docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json`); (c) the ledger. The test names the v4.1 case honestly:
"the v4.1 authorization carries no id, so it is excluded by rule (a)". **Open Question 1 asks the orchestrator to
confirm** this wording, because D88-09 and RCBND-03 both say "the v4.1 id".

### 3. `schemas/` and `docs/` population pins
No test pins the file set of `schemas/` or of `docs/run_service/` (searched `glob`, `iterdir`, `ls-files`,
`rglob` in `tests/`). The pins that touch a new `schemas/*.json`:
- `tests/test_demo1a_adoption_manifest.py:530-543`: the collision scan globs (`schemas/*.json` included) are pinned
  `==`, and a new schema is scanned for byte-copies of origin blobs; a fresh schema does not match. No action.
- `tests/test_aa4_evidence_contract.py:473-529`: every `*.json` under `schemas`, `src`, `tests` must parse and must
  not be a forbidden duplicate (`$id`/title of the two wave2d schemas). Valid JSON, own `$id`/title: green.
- `tests/test_aa4_one_run_authorization_artifact.py:188-206`: no reserved fixture prefix in any `*.json` outside
  fixture dirs. The id prefix `RSA-CONSOLE-` is not it.
- `tests/test_demo0_component_discovery.py:85-106`: a loose `*.schema.json` glob must match at least 2 files
  (`>= 2`), unaffected.
- `tests/test_demo1a_phase27_governance.py:362-672` pins `generated/demo` and `docs/demo` only; do not put the
  schema under `docs/demo*`.
**Recommended home:** `schemas/console_approval.schema.json` (sibling of `run_service_authorization.schema.json`,
which the authorization record already uses), no `run_service_` prefix, `$id`
`https://hayes-verify.local/schemas/console_approval.schema.json`, draft 2020-12, `additionalProperties: false`,
every field `required`, `record_kind` a `const`, patterns copied from the authorization schema
(`authorization_id` pattern, 20-character Z instants). It must be committed, plain ASCII, LF, and pass
`Draft202012Validator.check_schema` (the pattern at `tests/test_run_service_authorization.py:335-336`). The src hand
check does not import jsonschema; one parametrised test feeds the same positive and negative records to both and
asserts they agree (the negative control: an extra key, a missing key, wrong kind, bad id, bad instant).

### 4. Module-count pin and every list a new src module must update
- **Pin:** `tests/test_demo1a_profile_boundaries.py:1581` `assert len(outside) == 67`. A new `demo6_*.py` module is
  "outside the glob" (not `demo1a_`-prefixed). Edit in the same commit as each module: `67` to `68`, then `69`;
  add the stem to the `new_since_phase_23` frozenset (`:1544-1579`) so `len(outside - new_since_phase_23) == 35`
  still holds (`:1584`); append a "Phase 88 (OQ-9, ...)" paragraph to the docstring (`:1450-1539`). Counts only the
  modules tracked at HEAD (Pitfall 8).
- **Other lists:** a `demo6_` name matches none of the prefix lists that pin names: `run_service_*` (crash matrix
  `:4809-4830,4970-4990,5422,7951,8054`), `demo5_*` (`tests/test_demo5_purity.py:370-374` pins the `demo5_*` set),
  `demo3_*`/`demo2_*` (layer confinement and seam sweeps), `aa4_*` (suite offline/lint surface), `stream_*`
  (`test_stream_phase_governance.py:118,1005`), `demo1a_*`/`demo1b_*` (adoption, phase 30 governance). No
  `demo6` string exists anywhere in src, tests, scripts, schemas or docs today (searched).
- **Sweeps that read every src module and can go red on content, not on name:** outcome-literal routing and
  profile-consumer sweep (`test_demo1a_profile_boundaries.py:590-604,765-791,860-919,1068,1093-1109`); no test-only
  module spelling (`tests/test_demo3_seam_isolation.py:179-203` and `test_demo3_debt_seam_and_schema.py:122-131`:
  the banned stems are the top-level `tests/demo3_*.py` files; the directory name `demo3_run_fixtures` is NOT a
  stem, and `scripts/demo5_real_render.py:51` already spells it); DEMO-0 discovery tokens
  (`demo0_component_discovery.py:223-300`); activation-fact guard (`test_demo0_authority_record.py:1240-1330`);
  entry exit-code namespace (`test_run_service_entry_gates.py:155,680-688`: no module-level `EXIT_* = int` outside
  0, 2-14, 20-27); line length 100, no tabs, no wide characters, no new `# noqa`
  (`test_lint_line_length_regression.py:555,744,953-1003`); dynamic-name access pin (crash matrix `:5812-6070`).
- **Import-closure allowlists:** none exist for a new non-aa4, non-demo5 module. The closure pin is the one this
  phase creates (Finding 3 / test design).
- **Byte pins:** `tests/test_demo0_execution_path_reconciliation.py:273-286` pins the `evaluate` closure to tag `v2.1`;
  the console imports nothing from `cli`, so unaffected. `output_regen` pins candidate test files to exact bytes
  (memory): only relevant if an existing test file is edited; the bump edits `test_demo1a_profile_boundaries.py`
  (a ruled edit under OQ-9). Run the verify set below after the edit.

### 5. Shard partition mechanics
`tests/suite_shards.json`: keys `manifest_version` (1), `measured` (true), `unsharded_collected` (10117), `shards`
(six, `shard-1`..`shard-6`, each `name`, `files`, `collected`, `seconds`). Rules enforced by
`tests/test_suite_shard_partition.py`: `files` sorted lexicographically and unique (`partition_problems`, `:118-138`);
every `tests/test_*.py` on disk (and `*_test.py`) in exactly one shard (`:338-348`); `sum(collected) ==
unsharded_collected` while `measured` is true (`count_problems`, `:180-195`); each shard's `collected >=` its AST
floor of `test_` functions (`:156-177`). Measured margins are 396..1203, so a new file cannot breach the floor.
**Procedure per new test file (one commit):** `--collect-only -q` the file for its count N; insert its path in
sorted position in one shard; add N to that shard's `collected` and to `unsharded_collected` (precedent
`25839e429f`, 85-10: two changed lines). Phase 87-02 instead disclosed the drift and left it for the end suite; either
passes the tests, reconciling keeps the manifest honest. **Recommended shard:** `shard-6` (1747.43 s, lowest; ceiling
3600 s, `test_every_measured_shard_is_under_the_sixty_minute_ceiling`). Console tests are fast (seconds), so the
choice is not load-sensitive. Same commit must track the test file (Pitfall 3). Also green-check
`tests/test_demo3_debt_pins.py` (it compares the manifest to a fixed `BASE_COMMIT` blob, so it is unaffected by
new rows) and `tests/test_suite_shard_completeness.py`.

### 6. Network block and the "opens no connection, starts no process" proof
The governed shard command loads `-p tests.aa4_suite_netblock`, which stubs seven targets with raising stubs
(`socket.socket.connect`, `connect_ex`, `sendto`, `bind`, `socket.create_connection`, `socket.getaddrinfo`,
`socket.socketpair`; `tests/aa4_suite_netblock.py:67-75`). It does not touch `urllib.request.urlopen` or
`subprocess.Popen`, and its stubs raise `NetworkAccessBlockedError(OSError)`, which a core `except OSError` would
swallow. So the journey test uses **recording** stubs installed with `monkeypatch.setattr` (test parameter only) on
`socket.socket.connect`, `socket.create_connection`, `socket.getaddrinfo`, `urllib.request.urlopen`,
`subprocess.Popen` (plus `socket.socket.bind` is not needed in Phase 88; Phase 89 adds it). Do not call
`install_network_block()` (nested install raises, `:223-231`). Existing analogs: the static side
`tests/test_demo5_purity.py` (`module_problems` `:262-303`, `closure_pin_problems` `:337-350`, load-bearing legs
`:386-463`); netblock use in provider tests (`tests/test_demo1a_platform_evidence_provider.py:310-320`); the leg
pattern `tests/test_v67_consumption_record.py:848-860` (`test_each_v67_sweep_rule_is_load_bearing` plants per rule,
drops the rule, expects `AssertionError`, restores). No test combines recording stubs over `urlopen`/`Popen` with a
whole-journey run, so the journey test is new.
A static test file may import `socket`, `subprocess`, `urllib.request`: the aa4 import-confinement gate only covers
files named `aa4_*`/`test_aa4_*` (`tests/test_aa4_suite_offline.py:524-535`), and rule (l) only bites files whose
strings name the demo1b run module. Build denylist names from fragments and by prefix (`"demo1b" + "_"`), as the
existing sweeps do.

### 7. The real repository's v6.7 refusal, and proving it
How it fires: `run` calls `_existing_run` first, then `_v67_start_refusal(repository_root)` (`:1944-1946`) which
returns `SVC_AUTHORIZATION_EXPIRED` when `store.v67_close_marker_exists` (`:1855-1856`; markers
`.planning/v6.7-MILESTONE-AUDIT.md` or `.planning/milestones/...`, `run_service_store.py:912-927`), else
`SVC_CONSUMPTION_RECORD_EXISTS` (`:1857-1858`). Probed here: `entry._v67_start_refusal(<real root>)` returns
`SVC_AUTHORIZATION_EXPIRED`; both the marker and `.planning/v6.7-RISKMVP-CONSUMPTION.json` are tracked files.
**Test form that avoids rule (d) and rule (a):** assert, in the RCBND-02 test, (i)
`entry._v67_start_refusal(real_root) == entry.SVC_AUTHORIZATION_EXPIRED` (the function `run` itself calls; a pure
existence check, nothing written; its callee name is not in `RUN_CALL_NAMES`); (ii) after a console fixture start
SEALED, `store.v67_consumption_record_exists(repository_root=sandbox)` is False, `store.v67_close_marker_exists(
repository_root=sandbox)` is False and `sorted((sandbox / ".planning").iterdir()) == []`; (iii) the spy on
`entry.run` shows `repository_root` equals the sandbox and `paths_overlap(str(sandbox), str(real_root))` is False.
Do not call `run`/`main` with the real root (rule (d), and the refusal needs no run). No string naming the record or
audit file appears in the test: use `store.V67_CONSUMPTION_RECORD_NAME`, `store.v67_*_exists` (rules (a), (q)).
Existing proof that `run` itself refuses with planted markers is in `tests/test_v67_consumption_record.py:397-424`
(not duplicated).

### 8. Signatures for the journey spy
See "Recording call-through spy" above: `read_run`, `build_results` (`retained_set`, `consumption`),
`render_report`, `run` (`retained_set_directory`). `main` builds `retained_flag = {}` when `--retained-set` is
absent (`:2279-2283`), so the recorded keyword set of `run` lacks `retained_set_directory` entirely.

### 9. Reading the commit without a subprocess
No stdlib reader exists in src (searched `packed-refs`, `refs/heads`, `"HEAD"`): see the code example. Constraint:
the core's closure must not contain `demo0_git_reader`/`demo1a_git_reader` (both import `subprocess`); the
`FORBIDDEN_TOPS` check would also catch it. `Path(__file__).resolve().parents[2]` is the established way to find the
checkout (11 src modules). Test it hermetically with fabricated `.git` trees under the outside-repo temp
directory: detached HEAD, loose ref, packed-only ref, `# pack-refs` comment and `^` peeled lines, 39-hex, uppercase
hex, missing ref, `.git` as a file, `..` in a ref. One test of the real repo's read (`len == 40`) is enough.

### 10. Single-flight, C7 and RSA id formats
Lock: none exists, new `threading.Lock` (Pattern 3). C7: `scripts/demo5_real_render.py:221-223,518-521`. RSA id:
`request_contract.AUTHORIZATION_ID_PATTERN` (`run_service_request.py:63`), schema pattern
`^(?!.*\n)RSA-[A-Z0-9][A-Z0-9-]{2,62}$` (`schemas/run_service_authorization.schema.json`). Ledger file name form:
`<id>.json` under `consumed/` (`store.read_consumed_ids`, `:893-903`).

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (`>=8,<9`) |
| Config file | `pyproject.toml` (`testpaths=["tests"]`, `addopts="--basetemp=.pytest-temp"`; never pass `--basetemp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_demo6_console_records.py tests/test_demo6_console_core.py tests/test_demo6_console_boundary.py` |
| Full suite command | none in this phase (Q7: one governed suite at Phase 91; the full suite takes hours) |

### Phase Requirements to Test Map (names are recommendations; rename with a recorded note)
| Req ID | Behavior | Test Type | Automated Command (file) | File Exists? |
|--------|----------|-----------|--------------------------|-------------|
| RCBND-01 | Core closure reaches no network, denylist by prefix, exact closure pin | static | `test_console_core_closure_reaches_no_network`, `test_console_core_closure_matches_its_pin` (`tests/test_demo6_console_boundary.py`) | Wave 0 |
| RCBND-01 | Each static rule is load-bearing (planted source, pin changed in memory, each raises `AssertionError` when its rule is dropped) | in-memory leg | `test_console_core_closure_is_load_bearing`, `test_console_denylist_is_load_bearing` | Wave 0 |
| RCBND-01 | Whole journey opens no connection and starts no process | runtime | `test_console_journey_opens_no_connection_and_starts_no_process` | Wave 0 |
| RCBND-01 | Recorders detect a reach (planted call lands in a recorder; recorder disarmed gives an empty record) | in-memory leg | `test_console_journey_recorders_are_load_bearing` | Wave 0 |
| RCBND-02 | Sandbox never the real repo; real refusal fires; no record under sandbox | integration | `test_console_sandbox_root_is_never_the_repository` | Wave 0 |
| RCBND-02 | Sandbox guard load-bearing (disarm `_sandbox_problem` in memory, a workspace whose sandbox overlaps the repo is accepted) | in-memory leg | `test_console_sandbox_guard_is_load_bearing` | Wave 0 |
| RCBND-02 | Sandbox holds exactly the six files and the five directories; each of the six is needed | unit | `test_console_sandbox_holds_exactly_the_files_main_reads` | Wave 0 |
| RCBND-03 | V67, V66 draft, a ledgered id and a non-console id are refused before any start | unit | `test_console_refuses_the_spent_authorization_ids` | Wave 0 |
| RCBND-03 | Spent-id guard load-bearing (disarmed, a recording stub for `entry.main` sees the V67 id) | in-memory leg | `test_console_spent_id_refusal_is_load_bearing` | Wave 0 |
| RCBND-03 | Spy: `run` gets no `retained_set_directory`; read-model/report/publish recorders empty | runtime | `test_console_journey_passes_no_retained_set_and_no_consumption` | Wave 0 |
| RCBND-03 | Core source never names the forbidden reach (AST over the core) | static | `test_console_core_never_names_the_forbidden_reach` plus a plant leg | Wave 0 |
| RCBND-04 | Console module set is the expected one | static | `test_the_demo6_module_set_is_the_expected_one` | Wave 0 |
| RCBND-04 | Count pin names every module | existing | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | yes (edited) |
| RCBND-04 | Each new test file in exactly one shard | existing | `tests/test_suite_shard_partition.py` (whole file), `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` | yes (manifest edited) |

Decision-level tests the planner should also place (each in the plan that builds the behavior): D88-01 refusals
(`test_workspace_path_refusals`, parametrised: relative, empty, drive-relative, junction, inside repo, ancestor of
repo, parent missing); D88-02 (`test_workspace_create_reopen_and_foreign_directory`); D88-03/14 (foreign and sealed
v6.7 store refused: use a directory with a `runs/` tree but no marker); D88-04/05/06 (`test_start_uses_main_with_fourteen_tokens`,
`test_commit_reader_cases`, `test_start_is_busy_while_the_lock_is_held`); D88-07 (`test_every_stage_returns_the_c7_form`
with a raising stub per stage, asserting the exact string and that no path or value appears); D88-08 (`test_minted_id_matches_the_pattern`);
D88-10/11 (`test_approval_window_is_one_hour`, `test_approver_required_and_stored_as_given`); D88-12
(`test_approval_schema_is_closed_and_agrees_with_the_hand_check`, `test_second_approve_is_refused`,
`test_start_without_approval_is_refused`; placement: here, so RCPREP-02 inherits it); D88-13 (`test_corpus_choice_clean_and_mismatch_both_seal`,
`test_unknown_corpus_refused`); D88-15 (`test_list_runs_reads_through_store_read_run`, with an empty store and with a
planted bad directory). Every decision test that touches a workspace uses the outside-repo temp directory.

### Sampling Rate
- **Per task commit:** the quick run command (all three files, seconds).
- **Per wave merge (verify set):** the quick run plus `tests/test_demo1a_profile_boundaries.py`,
  `tests/test_suite_shard_partition.py`, `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned`,
  `tests/test_demo5_purity.py`, `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`,
  `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`,
  `tests/test_lint_line_length_regression.py`, `tests/test_demo3_seam_isolation.py`,
  `tests/test_demo3_debt_seam_and_schema.py`, `tests/test_aa4_evidence_contract.py::test_no_duplicate_contracts_schema_exists_under_schemas_src_or_tests`,
  `tests/test_demo0_component_discovery.py`, `tests/test_demo0_authority_record.py` (activation guard); plus
  `ruff check` on only the edited files (never repo-wide, never `--fix`). Run long pytest in the background
  (memory: executor watchdog); never pipe pytest to `tail` for the exit code (memory).
- **Phase gate:** the verify set green; `test_the_real_render_matches_the_pinned_sha256` stays out (D78-10).

### Wave 0 Gaps
- [ ] `tests/test_demo6_console_records.py`, `tests/test_demo6_console_core.py`, `tests/test_demo6_console_boundary.py`
- [ ] `schemas/console_approval.schema.json`
- [ ] `src/hayes_verify/demo6_console_records.py` and `demo6_console.py` (skeleton first so RED is by `AssertionError`)
- [ ] an outside-repo temp-directory fixture inside the test files (no `conftest.py` exists and none is required)
- [ ] module-count pin edit and shard rows, each in the commit that adds the file

## Security Domain

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no (Phase 89 token) | -- |
| V3 Session Management | no | -- |
| V4 Access Control | partly: no code path may reach a spent authorization | spent-id predicate + `test_console_refuses_the_spent_authorization_ids` |
| V5 Input Validation | yes: workspace path, corpus name, target, commit, approver, ids | hand checks in the records module; `evaluate_request`; closed approval record |
| V6 Cryptography | no (no hashing beyond the run service's) | `secrets.token_hex` for the id entropy (not a secret) |
| V7 Error handling | yes | C7 form; no traceback, path or value |
| V12 Files and resources | yes: link/junction, traversal, write-once | `paths_overlap`, link refusal, `store_root_refusal`, `touch(exist_ok=False)` |

### Known Threat Patterns (STRIDE register skeleton; each `mitigate` row must name its enforcing test, CLAUDE.md)
| Pattern | STRIDE | Mitigation (named check) |
|---------|--------|--------------------------|
| Core reaches network or starts a subprocess | Tampering/Elevation | `test_console_core_closure_reaches_no_network`, `test_console_journey_opens_no_connection_and_starts_no_process` (+ legs) |
| Run starts in the real repository | Tampering | `test_console_sandbox_root_is_never_the_repository`, `test_console_sandbox_guard_is_load_bearing` |
| Spent or ledgered id reused (including a V67-id run writing a record in the sandbox) | Repudiation/Tampering | `test_console_refuses_the_spent_authorization_ids`, `test_console_spent_id_refusal_is_load_bearing` |
| Retained set or consumption passed | Information disclosure/Tampering | `test_console_journey_passes_no_retained_set_and_no_consumption`, `test_console_core_never_names_the_forbidden_reach` |
| Workspace is a link, relative, inside the repo, or a foreign store | Tampering | `test_workspace_path_refusals`, `test_foreign_store_is_refused` |
| Approval forged, replaced or skipped | Spoofing/Repudiation | `test_second_approve_is_refused`, `test_start_without_approval_is_refused`, schema test |
| Concurrent starts corrupt stdout capture or the store | DoS/Tampering | `test_start_is_busy_while_the_lock_is_held`; accepted residual: another thread printing (Phase 89) |
| Exception text leaks a path or value | Information disclosure | `test_every_stage_returns_the_c7_form` |
| Stale bound-file drift | Tampering | accept: the run service's pinned check refuses (exit 34); disposition `accept` with that rationale, or the sandbox-files test |
| Time-of-check/time-of-use on the workspace link check | Tampering | accept: same class as T-42-44/T-71-08 (lexical checks, accepted residual); `accept` row required |
| Real-browser behavior | -- | not in this phase (Phase 91 human checkpoint, never auto-approved) |

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Tests start fixture runs with `entry.run` over a `_case` root | Console starts runs with `entry.main` over a console-built sandbox | v8.0 OQ-1, OQ-10 | `main` needs the sixth file (applicability) in the sandbox |
| Pin 67 bumped by ruling per module (R80-33) | Bump per phase, named (OQ-9) | 2026-12-16 | No per-bump ruling; name each module in the plan |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Refusing a `.git` that is a file (linked worktree) is acceptable; the core will be run from the main checkout | Code Examples | A developer running from a worktree gets a coded refusal instead of a start; low, visible |
| A2 | Refusing links on the workspace path and its created children only (not every ancestor) is acceptable | Pitfall/D88-01 | A junction in an ancestor (e.g. a synced profile folder) is not refused; the store re-checks below its own root; low |
| A3 | The structural `RSA-CONSOLE-` rule is an acceptable stand-in for "the v4.1 id" | Item 2 | If the developer wants a literal, D88-09 needs a ruling that names one; see Open Question 1 |
| A4 | `shard-6` is the right shard | Item 5 | Any shard passes; only balance differs |
| A5 | Two modules rather than one | Structure | One module is also valid; costs one fewer bump |

**All other claims are tagged by file:line or "probed" above.**

## Open Questions

1. **Which "v4.1 id" does D88-09 mean?**
   - What we know: the v4.1 DEMO-1B authorization has no `authorization_id`; no RSA-form id for v4.1 exists in the
     repository (searched src, docs, schemas, scripts, `.planning/v4.1-*`).
   - What's unclear: whether the developer expects a literal.
   - Recommendation: implement the structural rule plus the V67 and V66-draft literals, state the v4.1 case in the
     test name and docstring, and surface it in the plan as an agent pick (Q8). If a literal is wanted, it is a
     ruling for a later checkpoint; it does not block Phase 88.
2. **Real-repo refusal form.** `entry._v67_start_refusal(real_root)` is a private function. The public alternative is
   `store.v67_close_marker_exists(repository_root=real_root)`. Recommendation: assert both (the private call proves
   the exact function `run` uses; the public pair is the fallback if the private name is ever renamed).
3. **Shard-count reconciliation vs disclosure** (85-10 vs 87-02). Recommendation: reconcile in the same commit.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (never bare `python`) |
| jsonschema | schema test | yes | 4.26.0 | none needed |
| pytest | tests | yes | 8.x (milestone research: 8.4.2) | -- |
| `_winapi.CreateJunction` | link-refusal test | yes (Windows) | -- | skip a symlink row if `os.symlink` is denied |
| Network, `git` binary | not needed | -- | -- | the core reads `.git` as plain files |

No missing dependency blocks execution.

## Project Constraints (from CLAUDE.md)

- Interpreter: always `./.venv/Scripts/python.exe`; never bare `python`/`pytest` (T-1-28). Substitute it in any
  workflow-suggested `python -m ...` command.
- Protected worktree: never `git clean`, `reset`, `stash`, `checkout --`, `restore --`; never `ruff check --fix` or
  repo-wide ruff; lint only the files a task edits (T-1-11). Never pass `--basetemp`; never touch `../ems`.
- Threat models: every `mitigate` row names the executable check (test function, schema constraint, or command);
  otherwise `accept` with rationale. A gate the plan describes must be created by a task in the same plan.
  `checkpoint:human-verify` is never auto-approvable and never satisfied by agent text.
- Scope: no live run, evidence acquisition, result persistence beyond fixture stores, GitHub App use, workflow
  dispatch, push, merge or binding activation. Every criterion checkable by fixture test, code inspection or written
  record. The v4.1 and v6.7 amendments are spent and permit nothing here.
- GSD hook: read GSD workflow files with the Read tool, not `cat`; do not run the full suite (hours).
- Executors reach for forbidden git undo (memory): name the hand-revert path in each plan.

## Recommended plan and wave breakdown (recommendation, agent picks under Q8)

| Plan | Wave | Content | Requirements | Pin bump |
|------|------|---------|--------------|----------|
| 88-01 | 1 | `demo6_console_records.py` (pure): record shapes, hand checks, id shape, spent-id predicate inputs, C7 builder, coded-result constants; `schemas/console_approval.schema.json`; `tests/test_demo6_console_records.py` (schema/hand-check agreement, id pattern, spent-id predicate, C7 form); shard row | RCBND-03 (predicate), RCBND-04 | 67 to 68 |
| 88-02 | 2 | `demo6_console.py` (impure): workspace/marker/refusals, sandbox build, commit reader, create/approve/start via `main` under the lock, list runs; `tests/test_demo6_console_core.py` with the RCBND-02 tests; shard row | RCBND-02, RCBND-04 | 68 to 69 |
| 88-03 | 3 | `tests/test_demo6_console_boundary.py`: closure and journey tests with recorders and spies, spent-id test, forbidden-reach AST sweep, module-set test, every load-bearing leg; shard row; verify set | RCBND-01, RCBND-03, RCBND-04 | none |
Dependencies: 88-02 needs 88-01's module; 88-03 needs both (the closure pin is measured on the final core). Task
order inside each plan: skeleton and RED-by-`AssertionError` tests first, then implementation, then the pin bump
and shard row in the commit that tracks the files.

## Sources

### Primary (HIGH confidence; read at the cited lines in this session)
- `src/hayes_verify/run_service_entry.py` (main, run, constants, parsers, path checks)
- `src/hayes_verify/run_service_store.py` (root refusal, readers, v6.7 markers)
- `src/hayes_verify/run_service_request.py`, `demo5_read_model.py`, `demo5_report.py`, `demo3_fixture_run.py`
- `tests/test_run_service_entry.py:279-315`, `test_run_service_authorization.py:80-113`, `test_v67_consumption_record.py:577-860`,
  `test_demo5_purity.py`, `test_aa4_launcher_purity.py:40-165`, `test_demo2_layer_confinement.py:20-100`,
  `test_aa4_suite_offline.py:300-600`, `aa4_suite_netblock.py`, `test_suite_shard_partition.py`, `test_demo1a_profile_boundaries.py:1450-1586`,
  `test_demo3_seam_isolation.py`, `test_demo3_debt_seam_and_schema.py`, `test_demo3_debt_suite_measurement.py:424-433`
- `.planning/v8.0-RESEARCH-RULINGS.md`, `.planning/v8.0-MILESTONE-START-RULINGS.md`, `.planning/research/v8.0/RESEARCH.md`,
  `.planning/v7.2-CLOSE-RULINGS.md:126-135`, `.planning/v4.1-DEMO1B-CONSUMPTION.json`
- Probed (read-only scripts, scratchpad, venv, outside the repo): audit-hook file list of a real `main` call; closure
  of the run-service modules; clean and mismatch runs SEALED; `.pytest-temp` is a real directory.

### Secondary / Tertiary
- none (no web research; Q6 scoped research to the codebase).

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH (stdlib only, versions probed)
- Architecture: MEDIUM (split and waves are recommendations)
- Pitfalls: HIGH (each reproduced or read at a line)

**Research date:** 2026-12-16
**Valid until:** until HEAD changes the cited files; re-measure the closure (`probe` equivalent) when the core
imports change.
