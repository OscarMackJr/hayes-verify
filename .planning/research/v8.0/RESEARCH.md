# v8.0 DEMO-6 Review Console -- codebase research

**Researched:** 2026-12-16, at HEAD 6420fd036b (branch `planning/aa4-d8-milestone`).
**Scope:** codebase only, per start ruling Q6 (`.planning/v8.0-MILESTONE-START-RULINGS.md:105-117`). No web
research, no network, no live run, no test run. One read-only helper script (a static AST import-closure walk) ran
from the session scratchpad under `./.venv/Scripts/python.exe -I`. Every figure marked "measured" comes from it or
from reading the cited file.
**Status:** agent-written and not binding. Section 8 is a recommendation, not a ruling.
**Overall confidence:** HIGH for the code map (every claim is read from source at the cited line). MEDIUM for the
designs in sections 5 and 6, which are untested proposals.

---

## 0. Findings that change the plan (read first)

1. **The run service refuses every new start in this repository.** `run_service_entry.run` calls
   `_v67_start_refusal(repository_root)` after the existing-run probe (`src/hayes_verify/run_service_entry.py:1944-1946`).
   It returns `SVC_AUTHORIZATION_EXPIRED` when a v6.7 close marker exists (`:1855-1856`). The markers are
   `.planning/v6.7-MILESTONE-AUDIT.md` or `.planning/milestones/v6.7-MILESTONE-AUDIT.md`
   (`src/hayes_verify/run_service_store.py:912-915`), and the first of those exists in the tree. The check applies to
   every authorization id (R72-E1, `run_service_entry.py:1852-1853`). So a console that passes the real repository
   root can start **no** run, fixture or otherwise.
   Every existing fixture run (tests, `tests/demo5_run_fixtures.py:11-14`) uses a throwaway **case repository root**
   built by `tests/test_run_service_entry.py:279-297`. It holds an empty `.git/`, `docs/`, `evidence/`,
   `generated/` and `.planning/`, plus byte copies of the five bound demo3 files.
   The console will have to build a sandbox root the same way, and that step **needs a developer ruling** (Open
   question OQ-1).
2. **`cli.py` cannot be edited.** `tests/test_demo0_execution_path_reconciliation.py:273-286` pins every file of the
   `evaluate` closure, `src/hayes_verify/cli.py` included, byte-identical to tag `v2.1`. The console needs its own
   `-m` module. That also keeps `pyproject.toml` unedited, as Q2 requires.
3. **A real localhost socket cannot be opened in the governed suite.** The governed shard command loads
   `-p tests.aa4_suite_netblock` (`tests/test_suite_shard_partition.py:4,37-49`), and that plugin stubs
   `socket.socket.bind` along with six other entry points (`tests/aa4_suite_netblock.py:72-80`). Any test that starts
   `http.server` on an ephemeral port therefore fails in the end suite. Console tests must drive the handler with no
   socket (section 5.4).
4. **The demo5 read model's import closure is already network-free.** So is the run service entry's (measured;
   section 1.3). A console core that imports only `run_service_entry`, `run_service_store`, `run_service_request`,
   `run_service_lifecycle` and the five `demo5_*` modules stays network-free by construction. `http.server` has to
   sit in one thin adapter module with its own pinned exception (section 6).
5. **Adding any tracked module to `src/hayes_verify/` turns at least one pinned figure red.** The check is
   `tests/test_demo1a_profile_boundaries.py:1579` (`len(outside) == 67`). The plan that adds a module must bump the
   figure and name the module in that test, and the precedent for doing so is a ruling (R80-33; `:1534-1538`).
   Section 7 lists the other checks a new module must satisfy.

---

## 1. Run service APIs and how a fixture run is started today

### 1.1 Public surface the console would call

| Function | Location | Notes |
|---|---|---|
| `run(request, authorization, *, applicability_records, fixture_directory, consumed_ids, now, hayes_code_commit, store_root, repository_root, retained_set_directory=None) -> dict` | `run_service_entry.py:1878-1890` | In-memory start. Returns the eight-key envelope (`ENVELOPE_KEYS`, `:188-197`). `now` must be a Z instant or it raises `ValueError` (`:1918-1919`). It reads no clock and no environment (`:155-158` docstring). |
| `main(argv) -> int` | `run_service_entry.py:2224-2301` | Takes seven flags plus an optional `--retained-set` (`:130-150` docstring). Checks the pinned applicability file and the five bound files under `--repository-root` before `run` (`:2264-2269`). Writes one JSON envelope line to `sys.stdout` (`:2297`). |
| `exit_code_of(envelope)` | `run_service_entry.py:2011-2041` | Exits 0 / 30 / 31 / 32 / 33 / 34 / 35 / 36 (`:198-205`). |
| `replay(run_id, ...)` | `run_service_entry.py:2044` | Read-only re-derivation; writes nothing. |
| `store.read_run(*, run_id, store_root, repository_root)` | `run_service_store.py:620` | Manifest bytes and sorted `(name, bytes)` events. |
| `store.read_sealed_files(...)` | `run_service_store.py:700` | `(package, terminal)`; each is None until it is published. |
| `store.read_journal(...)` | `run_service_store.py:635` | Rejected-request journal (exit 32 path). |
| `store.read_consumed_ids(...)` | `run_service_store.py:882` | Ledger set; `main` passes it as `consumed_ids` (`:2271-2274`). |
| `store.store_root_refusal(...)` | `run_service_store.py:332` | Pre-check. Refuses a root under `evidence/`, `generated/` or `.planning/`, the repository root itself, a link, or a repository root without `.git` (`:15-19`). |
| `request_contract.evaluate_request / check_request` | `run_service_request.py:496, 286` | Pure: no file read, no write, no network. Its closure is one module (measured). |
| `lifecycle.STATES / FINAL_STATES / LEGAL_TRANSITIONS` | `run_service_lifecycle.py:28-62` | The nine states and twelve transitions, for the Run Status screen. |

The store layout is `runs/<run_id>/manifest.json`, `events/NNNN-<STATE>.json`, `package.json`, `terminal.json`,
`journal/`, and `consumed/<authorization_id>.json` (`run_service_store.py:7-13`). The store root must already exist;
it is never created (`:15`).

A request has exactly six fields (`run_service_request.py:41-50`). Stage 2 pins:
- `profile_digest` = `APPROVED_PROFILE_DIGEST` (`:70-72`);
- the 21 `APPROVED_CONTROL_IDS` (`:73-95`);
- the EMS pin `EMS_PIN_2_0_3` (`:62-66`).

The target must match `TARGET_REPOSITORY_PATTERN` (a github.com https URL, `:54-56`) and a 40-hex commit (`:58`).
The authorization record is the closed schema `schemas/run_service_authorization.schema.json`: kind, id
`RSA-[A-Z0-9][A-Z0-9-]{2,62}`, window, and scope `{target_repository, commit_sha, profile_digest}`. It has
`additionalProperties: false`, so it has **no approver field**.

A run's identity is the sha256 of the six request fields (`run_service_request.py:20-22` docstring). The same request
and authorization id therefore answers `RUN_EXISTS` from the stored files (`run_service_entry.py:47-56`). A second
fixture run of the same target needs a new authorization id.

### 1.2 How a fixture run is started today

- **Tests only.** `tests/test_run_service_entry.py:300-315` (`_run`) calls `entry.run` with:
  - `VALID_REQUEST` and `VALID_AUTHORIZATION` (`tests/test_run_service_authorization.py:90-113`; target RiskMVP at
    42aa362c, id `RSA-PHASE41-TEST-01`);
  - `PINNED_RECORDS` from `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` (`:55-57`);
  - the committed clean corpus `tests/demo3_run_fixtures/clean` (`tests/demo3_fixture_run_corpus.py:20-22`);
  - `HAYES_COMMIT = sha1(b"phase 43 stand-in hayes commit")` (`:58`);
  - a `_case` store and repository root.

  `tests/demo5_run_fixtures.py:92-163` builds the plain, retained, BLOCKED and FAILED runs the read-model tests use.
- **Tracked corpora:** `tests/demo3_run_fixtures/clean/manifest.json` and `.../mismatch/manifest.json` (measured by
  `git ls-files`). There is no fixture corpus outside `tests/`. `scripts/demo5_real_render.py:51` already reads the
  clean corpus from `tests/`, so a src module reading it as a path is precedented. It may not *import* any `tests`
  module (section 7, item 9).
- **No driver script starts a fixture run.** `scripts/demo5_real_render.py` only reads the sealed v6.7 store
  (`:1-25`, `:45-50`). The only `-m` starter is `run_service_entry.main`.

### 1.3 Fixture-only versus network-reaching entry points (static closure, measured)

| Module | First-party closure | Network-capable stdlib in closure |
|---|---|---|
| `run_service_entry` | 17 modules | none (only `os` and `tempfile`, via the store and the package writer) |
| `run_service_store` | 4 | none |
| `demo5_read_model` / `demo5_report` / `demo5_labels` | 16 / 18 / 14 | none |
| `demo3_fixture_run` | 9 | none |
| `fixture_package_launcher` | 13 | `subprocess` via `demo1a_git_reader` (a local git read of the EMS checkout, `fixture_package_launcher.py:3-12`) |
| `riskmvp_fetch` | 13 | `urllib.request/.error/.parse` (`riskmvp_fetch.py:49-51`): **live GitHub fetch** |
| `demo1b_run` | 31 | `urllib.*` via `demo1b_github_transport` (`demo1b_github_transport.py:32-34`); `subprocess` via three git readers |
| `demo1b_retained_response_writer` | 5 | `urllib.*` via the transport |
| `demo1a_run_entrypoint` | 23 | `subprocess` via the git readers |
| `cli` | 6 | `subprocess` via `provenance` |

The console must import none of the bottom six, nor `demo1b_*live*`, `aa4_git_object_provider`,
`stream_git_object_provider`, `demo0_git_reader`, `demo1a_git_reader`, `provenance`, `pilots/*` or
`evaluator_families/github_*`. Those last modules import `subprocess` or `urllib` directly (measured).

---

## 2. The demo5 read model and report contract

| Module | Public surface | Refusal class / codes |
|---|---|---|
| `demo5_read_model` | `build_results(*, package, manifest, terminal, events, fixture_manifest, retained_set=None, consumption=None) -> dict` (`:474-589`); `results_problems` (`:249`) | `ReadModelRefused(code, detail)` (`:151-156`). Codes `READ_OUTPUT_INVALID`, `READ_RECORDS_NOT_BOUND`, `READ_CONTROL_SET_DIFFERS`, `READ_ACCOUNTING_DISAGREES`, `READ_PLACEHOLDERS_DISAGREE`, `READ_CONTROL_RESULT_ABSENT`, `READ_RECORDS_UNREADABLE` (`:130-136`). |
| `demo5_labels` | `run_label` (`:188-225`), `evidence_origins` (`:490`), `cited_record_origins` (`:479`), `placeholder_controls` (`:228`) | `LabelRefused` (`:147`); `ORIGIN_*` and `LABEL_CONSUMPTION_TARGET_DIFFERS` (`:134-141`) |
| `demo5_semantics` | `load_table` (`:50`), `lookup` (`:72`), `outcome_display` (`:83`) | `UnknownToken`, code `SEMANTICS_UNKNOWN_TOKEN` (`:31,36`) |
| `demo5_report` | `render_report(...) -> str` (Markdown, `:356-381`); `run_inputs(records)` (`:591-612`); `claim_mismatches(text, *, records, fixture_manifest, ...)` (`:615-661`) | `ReportRefused` (`:165`); `REPORT_*` (`:89-93`); a citation refusal is re-raised as `ReportRefused` (`:378-381`) |
| `demo5_citations` | `store_citation` (`:106`), `resolve_store_citation` (`:186`), `walk_pointer` (`:152`) | `CitationRefused`, `CITATION_*` (`:80-83`) |

Every refusal carries `.code`, and a message never carries a path (`demo5_read_model.py:151-152`). Inputs are
**bytes**. `build_results` reads no clock, environment or network and writes nothing (`:88-89`).

**What the screens can render from `build_results`:**
- the run section (`:529-546`): `run_id`, `target_repository`, `commit_sha`, `terminal_state`, `stopped_at`,
  `reason_code`, `cause_code`, `event_states`, `fixture_statement`, `known_limitations`,
  `synthetic_controls_label`, `run_label{case,text,...}` and `run_state{row_id,category,display}`;
- per control, in manifest order (`:432-448`, `:455-471`): outcome and display, condition codes,
  `unresolved_condition`, `mismatch_detail`, `input_problem`, `applicability_source`, `authority_gap_reason`,
  `accounting_reason_code`, `cited_records`, `category`, `accounting_state`, `evidence_origin` and
  `origin_display`.

The output is schema-checked against `docs/demo5/RESULTS.schema.json` before it is returned (`:586-588`).

**Fixture label invariant.** `run_label` returns case `fixture` with text "Fixture run: no material was retained from
the target" whenever `manifest.retained_set_sha256` is None (`demo5_labels.py:190-198`). A console run that never
passes a retained set or a consumption record always carries that label, so a test can pin it.

**Export.** `render_report` returns the full Markdown, with every value an inline claim
`**value** (source: \`citation\`)` (`demo5_report.py:14`). The limitations wording is ruled verbatim (D5LIM-01,
`:5-7`), so the console must ship these bytes unaltered. `claim_mismatches(...) == []` is the fail-closed check to run
before offering a download. The real-render battery in `scripts/demo5_real_render.py` imports `tests` helpers
(`:95-100,110`), and the console cannot reuse it.

---

## 3. The 11 read-model residue keys

Source of the list: `.planning/phases/85-suite-precheck-code-fixes/85-02-SUMMARY.md:127-133` and
`.planning/v7.2-CLOSE-RULINGS.md:112-122` (C6, "Known residual, carry").

`build_results` runs in a fixed order:
1. parse;
2. shape check `_records_shape_problem` (`:503-507`);
3. `_check_binding` (`:510-512`);
4. the run section (`:520-546`);
5. origins (`:550-554`);
6. the rows (`:564-577`).

Any key the shape check does not test is read later by `dict[key]` and escapes as an uncoded `KeyError`. Where each
key is first read:

| # | Key | First uncoded read (SEALED `plain`) | Other read sites |
|---|---|---|---|
| 1 | terminal `reason_code` | `demo5_read_model.py:522` | `:537` |
| 2 | terminal `stopped_at` | `:523` | `:536` |
| 3 | terminal `cause_code` | `:524` | `:538` |
| 4 | terminal `known_limitations` | `:541` | -- |
| 5 | accounting `accounting_state` | `:526` (all states) | `:430`, `:444`, `:453`, `:468`, `:566` |
| 6 | accounting `outcome` | `:303` (SEALED binding) | `:457` (not-evaluated row) |
| 7 | accounting `unresolved_condition` | `:304`, read only when the outcome compare at `:303` matched | `:460` |
| 8 | accounting `reason_code` | `:442` (evaluated row) | `:465` |
| 9 | package control `evaluator_output` | `:301` (SEALED binding) | `:356`, `:416` |
| 10 | package control `cited_records` | `demo5_labels.py:278` (`_cited_ids`, via `evidence_origins` at `demo5_read_model.py:554`) | `demo5_read_model.py:443`; `demo5_labels.py:400` |
| 11 | package `fixture_statement` | `:540` (only when the package is not None) | -- |

Key 10 is first raised inside `demo5_labels`, so the fix must sit in the read model's shape check, which runs before
origins. It does not belong in labels.

**The pattern to reuse (AUD71-6, e50e3cd215; 85-02-SUMMARY):**
- **Source.** One `if "<key>" not in ...: return "<fixed detail>"` per key, appended to `_records_shape_problem`
  after the existing block (`demo5_read_model.py:197-206`). Each detail is a literal string with no value or path
  (D85-08). No new code: `READ_RECORDS_UNREADABLE` is reused. Package-side checks are guarded by
  `package is not None` (`:205`). No import or constant is added: the closure is pinned by `test_demo5_purity.py`
  `CLOSURE_PINS` (`tests/test_demo5_purity.py:107-244`), so `run_service_terminal` cannot be imported for its key set.
- **Tests** (`tests/test_demo5_read_model.py`):
  - `MISSING_KEY_PLANTS` / `MISSING_TERMINAL_KEYS` / `EXPECTED_MISSING_KEY_DETAIL` (`:1501-1519`);
  - in-memory builder `_missing_key_plant` (`:1523-1541`) over the module fixture `plain` (`:132-135`);
  - parametrised `test_a_missing_run_record_key_refuses_with_a_code` (`:1553-1563`). It asserts the type, the code,
    `UNREADABLE_PREFIX` (`:1431`), that the detail is in `_source_strings()` (`:1434`), and the exact detail.
- **RED first.** Each plant must fail by its own `AssertionError` before the fix. The ruled-out shortcut is
  ImportError or KeyError at collection (85-02-SUMMARY "RED evidence").
- **Load-bearing legs, in memory, `monkeypatch` as a parameter only.**
  - `test_the_missing_key_refusals_are_load_bearing` (`:1576-1590`): it swaps `_records_shape_problem` for a no-op,
    asserts `KeyError`, calls `undo()`, then asserts the coded refusal.
  - `test_the_missing_key_details_are_load_bearing` (`:1597-1625`): the merged-detail mutant must survive only on its
    control plant.
  - Measured by reading: with the shape check disarmed, all 11 plants on `plain` reach a raw `KeyError`. Key 7 does
    so only because `plain`'s outcomes agree with the package.
- **Verify set used by 85-02:** `tests/test_demo5_read_model.py`, `tests/test_demo5_purity.py` and
  `tests/test_demo1a_profile_boundaries.py`. Keep `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`
  out of phase verify sets (D78-10; `85-RESEARCH.md:476-479`). Presence checks on keys the real records carry cannot
  change the render bytes, but only the end suite confirms that.

**Residue beyond the 11 (Q4 does not cover it; record it, do not widen):**
- `evaluator_output` sub-keys `control_result` (`:344`, `:356`), `unresolved_condition` (`:304`, `:437`),
  `mismatch_detail` (`:438`), `input_problem` (`:426`) and `applicability_source` (`:427`);
- a non-last event's `entered_state` (`:539`; only the last event uses `.get`, `:285`);
- a cited entry's `evidence_record_id` (`demo5_labels.py:278`);
- `demo5_report.run_inputs` indexing a missing manifest or terminal (`demo5_report.py:609-610`).

The console must catch every exception at each stage boundary and show a coded message. The precedent is the C7
form, `error <stage>: <ExcType>` (`.planning/v7.2-CLOSE-RULINGS.md:126-135`).

---

## 4. The eight DEMO-6 screens: what backs each, what is missing

The roadmap's DEMO-6 entry lists the screens plus "access control; validation/errors; accessibility/basic usability
tests". Its exit: the UI "does not invent outcomes or bypass approval"
(`EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md:405-415`).

| Screen | Existing backing | Missing |
|---|---|---|
| **New Review** | `run_service_request.check_request` (`:286`) for shape; `REQUEST_FIELDS` (`:41-50`) | A console workspace (store root plus sandbox repo root, OQ-1/OQ-2); a "draft review" record; corpus choice (clean or mismatch) |
| **Target / Classification** | `TARGET_REPOSITORY_PATTERN`, `COMMIT_SHA_PATTERN` (`:54-58`); `fixture_run.document_kind_of(applicability_records)` (`demo3_fixture_run.py:264`) gives the package kind | No subprocess-free target classifier exists: `demo0_external_target_criteria` and `demo1a_target_resolution` reach `subprocess` (measured). "Classification" needs a definition (OQ-5). The fixture corpus is evaluated **regardless of the target** (`run_service_entry.py:30-31`, "No request-target versus fixture-target check"), so the screen must say so. |
| **Review Plan** | `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json` (keys `approval`, `controls` with `control_id` / `collector_id` / `evaluator_id`, `ems_pin`; measured); `APPROVED_CONTROL_IDS`; `PINNED_APPLICABILITY_RECORDS.json` (keyed by control id; measured) | A read-only renderer. The plan is fixed: 21 controls, 2.0.3 pin. There is nothing to choose. |
| **Authorization** | The `RUN_SERVICE_AUTHORIZATION` schema; `check_authorization` (`run_service_request.py:488-493`); the ledger in `consumed/` | A console approval record (who and when; the schema has no approver field). An id scheme that can never equal a spent id (OQ-4). The refusal list below. |
| **Run Status** | Envelope plus `exit_code_of`; `store.read_run` events; `store.read_journal`; `lifecycle` states | Run listing: the store has **no** "list runs" reader (public readers at `run_service_store.py:620-939`), so one must be added in the console without bypassing the link checks. A single-flight lock. Run-in-thread plus polling (`run` is synchronous). |
| **Results** | `build_results` (section 2) | An HTML view and a coded-refusal view |
| **Control Detail** | The `build_results` row; `labels.cited_record_origins` (`:479`); `citations.store_citation` / `resolve_store_citation` for drill-down | An HTML view of cited records (the report's D5TRACE-02 detail is Markdown only) |
| **Export** | `render_report` Markdown plus `claim_mismatches == []`; `build_results` JSON | A download response. No file write is needed. |

**Paths the console must never call or import** (the Q5 and § Scope boundary):
- `run_service_store.publish_v67_consumption_record` (`run_service_store.py:939`);
- `run_service_entry.run` with `run_authorization_id == V67_RUN_AUTHORIZATION_ID` `"RSA-V67-RISKMVP-42AA362C"`
  (`run_service_entry.py:217`), which writes the repository record at `:1706-1708`;
- any `retained_set_directory` argument (`:1889`; a retained set is target-fetched material,
  `riskmvp_fetch.py:1-6`);
- `riskmvp_fetch` (all of it);
- `demo1b_run.main` (`demo1b_run.py:590`), which writes `.planning/v4.1-DEMO1B-CONSUMPTION.json` (`:66-69`);
- `demo1b_*` live modules, `aa4_github_app_launcher`, `aa4_live_runtime`, `fixture_package_launcher` (subprocess)
  and `demo1a_run_entrypoint`;
- `consumption=` to `build_results` or `render_report`. Passing the real v6.7 record relabels a run "Authorized run
  under ..." (`demo5_labels.py:216-221`).

The console's authorization id should also never equal the v4.1 or v6.7 ids, nor any id already present in the
store's ledger.

---

## 5. Stdlib server approach (ruling Q2)

### 5.1 Placement

Use flat modules under `src/hayes_verify/`, started as `./.venv/Scripts/python.exe -m hayes_verify.<server module>`.
This is the same shape as `run_service_entry.main` (`:2224`) and `fixture_package_launcher` (`:1-4`). It needs no
`[project.scripts]` entry (the `pyproject.toml` scripts table holds only `hayes-verify = "hayes_verify.cli:main"`) and
no `cli.py` edit (finding 2).

**Suggested split (agent pick, not a ruling):**
- `demo6_console.py`: the network-free core. Routing table, form validation, request and authorization builders,
  workspace and sandbox setup, the run call, read-model and report adapters, HTML rendering with `html.escape`.
  It takes plain dicts and returns `(status, headers, body_bytes)`.
- `demo6_console_server.py`: the thin adapter. It holds the `http.server` `BaseHTTPRequestHandler` subclass,
  `ThreadingHTTPServer` bound to `127.0.0.1`, query and form decoding with `urllib.parse`, and `main`.

Avoid a `run_service_` prefix (crash-matrix pins, section 7) and a `demo5_` prefix
(`tests/test_demo5_purity.py:370-374`). Avoid a subpackage: many sweeps use `glob("*.py")`, not `rglob`
(section 7), so a subpackage would read as evading them.

### 5.2 Calling the run service: `main` versus `run`

- **`main(argv)`** keeps every pre-run check (pinned applicability sha, bound files, ledger read; `:2251-2286`) in
  service code. It needs the request and authorization written to workspace files, plus
  `contextlib.redirect_stdout` to capture the envelope line (`:2297`). That redirect is process-global, so a lock is
  required.
- **`run(...)`** is in memory, but the console would then have to repeat `main`'s pre-checks, or let `run` seal BLOCKED
  on a bound-file drift (`:92-102` docstring).

Recommendation: `main` under a single-flight lock. The plan must still pick (OQ-10).

### 5.3 Values the run service needs that the console must source

- `now`: the console reads the clock. The run service must not (`:155-158`).
- `hayes_code_commit`: 40 hex. Reading git through `subprocess` would break the closure allowlist. Options are to
  read `.git/HEAD` and the ref file as plain files, or to use a recorded stand-in, as the tests do (OQ-3).
- Applicability records: `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`, whose sha256 must equal
  `PINNED_APPLICABILITY_SHA256` (`:229-234`).

### 5.4 Testing without sockets

Dev dependencies are `pytest>=8,<9` and `ruff` only (`pyproject.toml` `[project.optional-dependencies]`, measured
pytest 8.4.2). There is no HTTP client plugin, and none may be added. The approach:
1. **Core tests**: call the core's `handle(method, path, form) -> (status, headers, body)` directly with a `tmp_path`
   workspace. Every run goes through a sandbox repository root under `tmp_path`, never the real root. Rule (d) of the
   v6.7 sweep refuses a `run` / `main` / `replay` call with `repository_root=REPO_ROOT`
   (`tests/test_v67_consumption_record.py:700-715`).
2. **Adapter tests**: build the handler without a socket. Subclass or instantiate the `BaseHTTPRequestHandler`
   subclass with `rfile = io.BytesIO(raw_request)` and `wfile = io.BytesIO()` and a stub `server`, call
   `handle_one_request()`, then parse `wfile`. This needs no `bind` and so passes under the netblock plugin.
3. **Bind policy**: a pure function that returns the bind address (`("127.0.0.1", port)`) and refuses any other
   host, tested directly. `main` itself is never started in tests.
4. **Real-browser smoke and accessibility**: these are judgements no test settles, so they go to a
   `checkpoint:human-verify`. Per CLAUDE.md, such a checkpoint is never auto-approved and never satisfied by agent
   text.

---

## 6. The Q5 enforcement test: design options

The existing machinery to reuse (import it, never copy it, as `tests/test_demo5_purity.py:13-15` does):
- `import_closure(source, module_name) -> (tops, dynamic)` (`tests/test_aa4_launcher_purity.py:104-141`). It follows
  first-party source only and is origin-guarded against the sibling worktree (`:66-86`).
- `assert_pure` (`:144-151`) uses `ALLOWED_IMPORTS = {"__future__", "typing"}` (`:50`). That is too strict for the
  console; use `network_reach_problems` instead.
- `network_reach_problems` and `FORBIDDEN_TOPS` (`tests/test_demo2_layer_confinement.py:31-34,65-76`). The forbidden
  tops are `urllib`, `http`, `socket`, `subprocess` and `ssl`, plus `_NETWORK_CAPABLE_MODULES`
  (`tests/test_aa4_suite_offline.py:311-325`, which adds `requests`, `httpx`, `ftplib`, `telnetlib`, `smtplib`,
  `asyncio` and `importlib`).
- The pattern for pinning a closure exactly is `tests/test_demo5_purity.py` `CLOSURE_PINS` (`:107-244`) and its
  load-bearing pin test (`:429`).

**Recommended: two named tests plus a planted-control leg each.**
1. `test_console_core_closure_reaches_no_network` (static).
   - `network_reach_problems([(core, "hayes_verify.demo6_console")]) == []`, so `urllib.parse` is barred from the
     core; form decoding happens in the adapter.
   - A first-party **denylist**: the closure is disjoint from `riskmvp_fetch`, `demo1b_*`, `aa4_*`,
     `fixture_package_launcher`, `*_git_reader`, `provenance`, `cli` and `run_service_retained` (direct import).
   - An exact `CLOSURE_PINS`-style pin, so a new module entering the closure turns it red.
   - For the adapter: its own tops minus the core's equal exactly `{"http", "urllib"}`, and its only first-party
     import is the core.
2. `test_console_journey_opens_no_connection_and_starts_no_process` (runtime, in-process).
   - Drive New Review through Export over a `tmp_path` workspace.
   - Use `monkeypatch` (as a **parameter**) to replace `socket.socket.connect`, `socket.create_connection`,
     `socket.getaddrinfo`, `urllib.request.urlopen` and `subprocess.Popen` with **recorders**. Assert that every
     recorder is empty.
   - Use recorders, not raising stubs: the netblock stubs raise `NetworkAccessBlockedError(OSError)`
     (`tests/aa4_suite_netblock.py:83-86`), and a console `except OSError` would swallow them silently.
   - Do not call `install_network_block()`. It refuses a nested install when the plugin is loaded
     (`tests/aa4_suite_netblock.py:205-225`), which is exactly the governed suite.
   - Add assertions that the run label case is `fixture`, that no `retained_set_directory` reaches `run` (spy on
     `run_service_entry.run`), and that `store.v67_consumption_record_exists(repository_root=<sandbox>)` is False.

Companions (each a named test, for the threat register):
- `test_console_refuses_the_spent_authorization_ids` (`V67_RUN_AUTHORIZATION_ID`, the v4.1 id, any ledgered id);
- `test_console_binds_loopback_only`;
- `test_console_escapes_every_record_value` (planted `<script>` in a fixture value);
- `test_console_rejects_a_foreign_host_header` (DNS-rebinding guard; OQ-8).

**Test-style constraints the sweeps impose on new test files:**
- **Never bind the name `monkeypatch`** other than as a test parameter, including `with ... as monkeypatch:`. This is
  rule (u) (`tests/test_demo1b_consumption_record.py:925,1054-1056,1111-1115`), swept by
  `test_no_test_writes_the_real_consumption_record` (`:1197-1208`). Never bind `inspect` (rule (n), `:852-863`).
- **Rule (l)** (`:803-824`): in a file whose strings name `demo1b_run`, no dynamic construct is allowed (`sys.modules`,
  `globals`, `importlib`, `subprocess.`, `runpy.`, `exec` / `eval`). Express the console denylist by prefix
  (`"demo1b_"`), never by the run module's full name. Express checks on the module set statically, never through
  `sys.modules`.
- **Rule (q)** (`:669-691,890-899`): no string containing `"CONSUMPTION" + ".json"`, `"AUDIT" + ".md"` or
  `"demo1b-riskmvp-"` outside the listed homes. The `+`-fold makes fragmenting useless.
- **The v6.7 sweep** (`tests/test_v67_consumption_record.py:584-715`):
  - (a) no string, even `+`-folded, containing `v6.7-RISKMVP-CONSUMPTION` or `v6.7-MILESTONE-AUDIT`;
  - (b) no read of the fetch module's real-path constants;
  - (c) no call of `publish_v67_consumption_record`;
  - (d) no `repository_root=REPO_ROOT` in a `run` / `main` / `replay` call.

  Use `store.V67_CONSUMPTION_RECORD_NAME` and `store.v67_consumption_record_exists` against the sandbox root instead.
- **Load-bearing legs in memory**, `test_<rule>_is_load_bearing` (memory: on-disk disarms are denied by the
  classifier). RED first by `AssertionError`, never by ImportError.

---

## 7. Governance tests a new src module or test file would trip

| # | Check | File:line | What the console must do |
|---|---|---|---|
| 1 | Outside-glob module count `== 67`, and `new_since_phase_23` | `tests/test_demo1a_profile_boundaries.py:1450,1579-1581` | The same plan that commits each module bumps 67 → 67+N and names it. The precedent is ruled (R80-33). **Planner: put it in the ruling question.** |
| 2 | Outcome-literal routing: no non-docstring string constant equal to `PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP` or `NOT_APPLICABLE` | `test_demo1a_profile_boundaries.py:590-604,1093-1109` (pinned 13); `src/hayes_verify/demo1a_contracts.py:274-281` | Never spell an outcome; read it from the results. Styling keys off `category.category` or the outcome value at run time. |
| 3 | Profile-consumer sweep | `test_demo1a_profile_boundaries.py:765-791,860-919,1068` | No string containing `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE` or `DEMO_1A_PROFILE_CANDIDATE`, none equal to `DEMO1A_SUPPORTED_CONTROL_PROFILE`, none equal to `R0` / `R2` / `R2P` / `R3` / `R4` (`demo1a_profile_conditions.py:310`), and no consumer function names. |
| 4 | Crash-matrix run-service pins | `tests/test_run_service_crash_matrix.py:4809-4830,4970-4990,5422,7951,8054` | No `run_service_*.py` name. Do not import the console from any run-service module. |
| 5 | Dynamic name access pin (tracked src) | `test_run_service_crash_matrix.py:5812-5842,5861-5963,6050-6070` | No `getattr` / `setattr` / `hasattr` with a non-literal name, no `vars()`, no `locals()`, no unsubscripted `globals()`, no `__dict__`. `globals()["_x"]` with a literal key is not counted. Never name `_seal` (`:5168`). |
| 6 | Entry exit codes disjoint | `tests/test_run_service_entry_gates.py:155,680-688` | Any module-level `EXIT_* = int` must lie in {0, 2-14, 20-27}. 1 and 30-36 are barred. |
| 7 | Retained-module importers | `tests/test_run_service_retained_gates.py:219-228` | Never import `run_service_retained` directly (only `demo5_labels` is admitted). |
| 8 | Transport importers | `test_run_service_retained_gates.py:622-627` | Never import `demo1b_github_transport`. |
| 9 | Test-only names in src | `tests/test_demo3_seam_isolation.py:179-203`; `tests/test_demo3_debt_seam_and_schema.py:122-131` | Never import the `tests` package. Never spell a `tests/demo3_*.py` stem (for example `demo3_fixture_run_corpus`). The path segment `"tests"` is allowed (case 2, `:208-210`). |
| 10 | DEMO-0 discovery tokens (raw text over `src/hayes_verify/**/*.py`) | `src/hayes_verify/demo0_component_discovery.py:223-300` | No `applicability_state`, no `live_evaluat`, no defined `run_evaluation` / `EvaluatorRegistry` / `collect_repository_evidence` (memory: any string literal counts). Run `tests/test_demo0_*.py` after adding a module. |
| 11 | Activation-fact guard over every src module | `tests/test_demo0_authority_record.py:1240-1330` | No `activation_record` call sites. |
| 12 | Line length ≤ 100 on every tracked `.py` | `tests/test_lint_line_length_regression.py:555,744` | Inline HTML must wrap. No new `# noqa` (D12-08). A committed `.py` outside src / tests / scripts is red (memory: `.planning/*.py`); use `.py.txt`. |
| 13 | Credential sweep: tracked plus untracked-not-ignored, with a pinned unreadable set | `tests/test_aa4_suite_credential_sweep.py:287,351` | Keep the workspace and stores **outside** the repo. Never pass `--basetemp`. Never edit `.gitignore` (memory: a pinned population path). |
| 14 | Shard partition | `tests/test_suite_shard_partition.py:338-348,392-404` | Every new `tests/test_*.py` goes into exactly one shard of `tests/suite_shards.json` with measured counts. Otherwise the end suite goes red. |
| 15 | No naming of `ems_v2_decision_reader`, `ems_v2_run_records`, `stream_identity_authority` or the v1 negative-control token | `tests/test_ems_v2_decision_reader_purity.py:238`; `tests/test_ems_v2_run_records_purity.py:1425`; `tests/test_stream_identity_authority.py:477`; `tests/test_run_service_applicability_pin.py:319` | Do not name them. |
| 16 | `pyproject.toml` unedited; the `hayes-verify` entry point is pinned by discovery | `demo0_component_discovery.py:195` | `-m` module only. |
| 17 | AA4 import-confinement (only `aa4_` / `test_aa4_` names) | `tests/test_aa4_suite_offline.py:529-598` | Not triggered unless a file is named `aa4_*` or `test_aa4_*`. Do not use those prefixes. |

---

## 8. Suggested phase decomposition (recommendation, not a ruling)

- **Phase 87: read-model residue (Q4 first).** Eleven coded `READ_RECORDS_UNREADABLE` details in
  `_records_shape_problem`. The plan:
  - eleven plants on `plain`, RED by `AssertionError`;
  - extend `MISSING_KEY_PLANTS`, `EXPECTED_MISSING_KEY_DETAIL` and both load-bearing legs;
  - verify set as for 85-02, plus `tests/test_demo5_report*.py` and the two consumption sweeps (new test code), with
    the real-render pin kept out.
  - Residue beyond the 11 is recorded, not fixed.
- **Phase 88: console core and fixture-only boundary (no HTTP).** Blocking ruling first: OQ-1 (sandbox root) and
  OQ-4 (approval record). Then:
  - workspace layout and sandbox builder (src re-implementation of `_case`; no `tests` import);
  - request, authorization and approval builders; spent-id refusal; single-flight `main` call;
  - run listing;
  - the two Q5 tests and the companions;
  - the module-count pin bump (section 7, item 1) under its ruling;
  - shard assignment.
- **Phase 89: stdlib adapter and the preparation screens.** New Review, Target/Classification, Review Plan and
  Authorization. Loopback bind, Host and token check, escaping. Socketless handler tests.
- **Phase 90: inspection screens.** Run Status (events and journal), Results, Control Detail (citations and record
  origins) and Export (`render_report` plus `claim_mismatches == []`, results JSON). Coded-refusal views for every
  `*Refused` class plus the catch-all.
- **Phase 91: human journey checkpoint and governed end suite (Q7).** A `checkpoint:human-verify` for the full
  browser journey, accessibility and usability, performed by the developer. Then one governed six-shard suite at a
  frozen commit. The baseline is the v7.2 end suite: `FINDINGS 0`, FROZEN_R 3186ef00ca, 10117 unsharded
  (`.planning/milestones/v7.2-ROADMAP.md:288-292`).

Ordering rationale: the console reads through the read model, so 87 comes first (Q4). The boundary and its tests
come before any HTTP code, so every later phase inherits a green Q5 gate. Pin bumps sit with the module that causes
them, so no red waits for the end suite.

---

## Open questions (the planner must resolve; several need a developer ruling)

- **OQ-1 (ruling).** Starting fixture runs needs a sandbox repository root: a console-owned directory with an empty
  `.git/` and byte copies of the five bound files. With it, the run service's v6.7-close refusal (D72-04, R72-E1) does
  not fire, and the WR42-02 `.git` guard (`run_service_store.py:17-19`) is satisfied by a fake `.git`. This is what
  every test does, but in production code it reads as a bypass. The alternative is a ruled run-service change, which
  is heavy: crash-matrix, regen and byte pins. § Scope is not amended either way.
- **OQ-2.** Where the workspace lives (a developer-chosen absolute path outside the repo?), and whether it is created
  on first start.
- **OQ-3.** The source of `hayes_code_commit` without `subprocess`: read `.git` files directly, or use a recorded
  stand-in.
- **OQ-4 (ruling).** What "records an approval" means. The authorization schema is closed and has no approver. Needed:
  a console approval record (kind, fields, who), the authorization window length, an id prefix (for example
  `RSA-CONSOLE-...`), and whether approval and start may be one click.
- **OQ-5.** What "Target / Classification" classifies. No subprocess-free classifier exists. Every target is
  evaluated against the same fixture corpus.
- **OQ-6.** Offer both corpora (clean and mismatch), or clean only?
- **OQ-7.** May the console open stores it did not create, for example the sealed v6.7 store at
  `C:/temp/v67-run/store` (`scripts/demo5_real_render.py:45-49`)? Q3 says fixture stores; the recommendation is to
  refuse any store without a console marker.
- **OQ-8.** Access control: a per-launch token and a Host-header check. Which accessibility checks are automated and
  which are human?
- **OQ-9.** The number and names of new src modules. Each bumps the item 1 pin.
- **OQ-10.** `main` with file inputs and stdout capture, or `run` with re-implemented pre-checks (section 5.2).
- **OQ-11.** Whether the residue beyond the 11 (section 3) is carried by name.

## Risks and pitfalls

- **Silent live reach through an "innocent" import.** One `from hayes_verify import riskmvp_fetch` for a constant
  brings `urllib.request` in. The static closure test (section 6) is the guard. Never import `run_service_retained`
  for constants either.
- **`except OSError` swallowing the netblock.** A green runtime test can hide a reach. Use recorders (section 6).
- **Real-socket tests pass locally and fail the end suite.** `bind` is blocked under `-p tests.aa4_suite_netblock`.
- **The fixture label misleads.** Every console run evaluates the fixture corpus, whatever target is typed. The run
  label "Fixture run: no material was retained from the target" (`demo5_labels.py:91`) must show on every screen.
  Never pass `consumption=`.
- **Run-id collisions.** The same request and authorization id answers `RUN_EXISTS`. The console must explain this or
  mint a fresh id per review.
- **Concurrency.** `redirect_stdout` and the store are process-global or exclusive. Use a single-flight lock under
  `ThreadingHTTPServer`.
- **XSS and DNS rebinding.** Record values reach HTML. Escape everything (`html.escape`) and check the Host header,
  even on loopback.
- **Governance reds visible only in the end suite.** Items 1, 5, 6, 10 and 14 of section 7, and the two consumption
  sweeps, run in shards that no per-phase verify set names. Add each named node to the verify set of the plan that
  creates the file (memory: subset verification hides these).
- **Planner-pinned names colliding with sweeps.** Grep every pinned identifier and literal in a plan against
  section 7, items 2, 3, 9 and 10, before execution.
- **Protected worktree and interpreter.** Use `./.venv/Scripts/python.exe` only. Do not use `git clean`, `reset`,
  `stash` or `checkout --`. Lint only the edited files. Never pass `--basetemp`.
- **The verbatim limitations text** in the report (D5LIM-01) must not be restyled in a way that changes its words.
  Render the Markdown as preformatted text, or map structure without rewriting the text.
