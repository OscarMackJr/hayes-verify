# Phase 90: Inspection Screens - Research

**Researched:** 2026-12-17 (branch `planning/aa4-d8-milestone`, HEAD dbf39c9b45)
**Domain:** stdlib `http.server` console adapter over the Phase 88 core and the DEMO-5 read model, labels, citations and report
**Confidence:** HIGH for the code map, the refusal-code sets and the plant proofs (read from source, plants run by a read-only probe). MEDIUM for the module split and the page designs (recommendations, no ruling). Two items are genuine rulings the developer must make before the plans that touch them (Open Questions 1 and 2).

Scope: codebase only (Q6 of the v8.0 start rulings). No network, no live run, no suite. Three scratch scripts ran under `./.venv/Scripts/python.exe` from the session scratchpad (outside the repo). Each ran only fixture runs in `tempfile` workspaces and in-memory byte plants. The porcelain count was 266 before and after (this file makes it 267 until the orchestrator commits). Probe claims below are tagged `[VERIFIED: probe]`.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Every decision below is a developer selection from this discussion (2026-12-17), and every one was the Recommended
option. The binding rulings already on record are not restated as new decisions:
- Q2: stdlib server.
- Q3: all eight screens, fixture runs only.
- Q5: fixture-only, enforced by test.
- OQ-1: sandbox root.
- OQ-4: separate approval record.
- OQ-7: the default is refusal of any store without a console marker.
- OQ-9: bump the module-count pin per plan and name each module.

They are recorded in `.planning/v8.0-MILESTONE-START-RULINGS.md` and `.planning/v8.0-RESEARCH-RULINGS.md`. These still
stand:
- Phase 88's D88-01..15;
- Phase 89's D89-01..13, R89-P1/P2 and R89-C1..C3.

In particular:
- consumption= and retained_set_directory are never passed (RCBND-03);
- the adapter's extra closure tops stay exactly `{"html", "http", "urllib"}` (R89-P1). A new top is a STOP, not a pick.

#### Carried Phase 89 findings (R89-C3)
- **D90-01: CR89G-WR-01. Require same-origin on every POST, and rewrite T-89-81.**
  - Every POST must carry either `Origin` equal to the console's own origin (`http://127.0.0.1:<bound port>` or
    `http://localhost:<bound port>`, matching the Host the request used), or `Sec-Fetch-Site: same-origin`. A POST
    with neither gets a coded 403 refusal page, before routing. This closes CR89-IN-12 for browser requests.
  - Tests:
    - the reviewer's no-Origin reproduction (POST /reviews and /approve with the cookie and no Origin) is now refused;
    - a correct Origin is accepted, and so is `Sec-Fetch-Site: same-origin`;
    - a foreign Origin and `Sec-Fetch-Site: cross-site` are refused.

    Each check has an in-memory load-bearing leg.
  - T-89-81 is superseded by a Phase 90 threat row. Its rationale states what is accepted:
    - a non-browser loopback service that has received the cookie can replay it with the right Host and Origin;
    - such a service can deny service by planting a duplicate cookie.

    The row names the enforcing tests for what is mitigated. 89-06-PLAN.md is not edited.
- **D90-02: CR89G-WR-02. Add the reviewer's three cookie cases** to `test_exactly_one_exact_name_cookie_pair_counts`:
  - `(pair, "theme=dark")`, two headers with one console pair: refused;
  - the upper-cased name alone (`COOKIE_PAIR_NAME.upper() + "=" + TOKEN`): refused;
  - an upper-cased junk pair followed by the real pair: accepted (200).

  The `casefold` and `multi_header_join` mutants are proved killed in memory.
- **D90-03: CR89G-IN-02. The approver check refuses** any character whose `unicodedata.category` is `Cc` or `Cf`
  (for example zero-width space, RLO, `\x01`). The refusal is a field error beside the input. Named test, RED first.
- **D90-04: Folded Info items** (the developer selected all four groups):
  - **CR89G-IN-05.** The Target refusal page (pinned copy unreadable) gets a link back to the review and the runs
    index. It still fails closed.
  - **Server edges:**
    - CR89-IN-01: HEAD gets no 501 body;
    - CR89-IN-02: 405 carries an `Allow` header;
    - CR89-IN-03: `--port` refuses a value whose URL no browser request could pass the Host check with (the planner
      names the exact rule);
    - CR89-IN-04: a bind failure gives a coded message and non-zero exit, not a traceback.
  - **Core records:**
    - CR89-IN-07: two concurrent approvals give APPROVAL_EXISTS, not 500;
    - CR89-IN-08: `start_run` refuses the links that `read_review` refuses;
    - CR89-IN-09: `review.json` is write-once through `_write_once`;
    - CR89-IN-10: `read_review` checks that the stored id equals the requested id.
  - **Cookie Info:** CR89G-IN-01 (the `value == ""` branch is an equivalent mutant) and CR89G-IN-03 (a quoted cookie
    value is refused, which fails closed) are documented in code comments and the SUMMARY. No behaviour change.
  - Each behaviour fix has a named test, RED first.

  Still carried:
  - to the v8.0 close: CR89-IN-05, IN-06 and IN-11, and CR89G-IN-04;
  - to Phase 91: CR89-IN-13 (shard-6 re-measure), the browser journey (D89-09) and the governed suite (Q7).

  An agent pick extends the every-route security-header test to the new routes (D90-05).

#### Run addressing (RCVIEW-01)
- **D90-05: Store-backed run routes.**
  - `/runs` is the index, built from `list_runs`. A run the store refuses is listed with its code, never hidden.
  - `/runs/<run_id>`: Run Status.
  - `/runs/<run_id>/results`: Results.
  - `/runs/<run_id>/controls/<control_id>`: Control Detail.
  - `/runs/<run_id>/export`, plus the two downloads (D90-11).

  A run id and a control id are shape-checked by the route pattern before any store read. A control id must be one of
  the run's manifest controls. Every new route goes into `ROUTES`, and the every-route security-header test covers
  it. GET never changes state.
- **D90-06: A review finds its run from the store ledger.**
  - The review pages read the store's consumed record for the review's `authorization_id`, through the store reader,
    never by a raw path. The record holds the `run_id`, so the review links to Run Status.
  - There is no new console record, and no review-to-run state held in memory. This survives a restart.
  - With no ledger entry, the review shows "not started".
- **D90-07: The Phase 89 result page now redirects.**
  - When the envelope carries a run id, POST Start 303-redirects to `/runs/<run_id>`.
  - Otherwise (a refused start, or CONSOLE_ENVELOPE_MALFORMED), the minimal result page remains. It shows the code,
    the exit code and "consult the run listing", with a link to `/runs`.
  - This is the replacement D89-12 planned for.
- **D90-08: An unsealed run** (no package or terminal yet, for example after a crash mid-run):
  - Run Status shows the manifest, the events recorded so far with their lifecycle states, and a coded "run not
    sealed" notice.
  - Results, Control Detail and Export refuse it with that code.
  - There is no polling, because start blocks (D89-12).

#### Control Detail and refusals (RCVIEW-01)
- **D90-09: Control Detail resolves each citation.**
  - The page shows the `build_results` row:
    - outcome and display;
    - condition codes;
    - mismatch detail;
    - applicability source;
    - accounting state and reason;
    - origin.
  - Then, for each cited record:
    - its citation;
    - its origin from `cited_record_origins`;
    - the value it resolves to through `resolve_store_citation`.
  - A citation that fails to resolve gets its own coded row, and the rest of the page still renders.
  - **Display:** each resolved value is JSON with sorted keys, indented, in an escaped `<pre>`. It is capped at a fixed
    byte size, the planner names the figure, and a visible "truncated at N bytes" note is shown. The full value is in
    the results JSON export.
- **D90-10: The coded-refusal view shows the code and a fixed explanation** (the same form as D89-08). Every refusal
  class has a fixed, plain explanation: `READ_*`, `ORIGIN_*`, `LABEL_*`, `SEMANTICS_*`, `REPORT_*` and `CITATION_*`,
  plus the console's own codes. The view also shows:
  - the fixture-run label;
  - links to Run Status and the runs index.

  It shows no detail text, path, raw value or traceback. SC2 is proved by a planted refusal for each class, and the
  plan names the class-to-test map.

#### Export (RCVIEW-02)
- **D90-11: An Export page with two downloads.**
  - `GET /runs/<id>/export` is a page with two links.
  - `GET .../export/report.md` serves the `render_report` bytes unaltered, as `text/markdown; charset=utf-8` with
    `Content-Disposition: attachment`.
  - `GET .../export/results.json` serves the `build_results` output.
  - No file is written. A test spies on file opens for writing during both downloads.
  - The security headers apply to both downloads.
- **D90-12: A claim mismatch refuses only the report.**
  - `claim_mismatches(...)` runs before the report is served. A non-empty result refuses the report download with a
    coded view that shows the mismatch count, not the lines.
  - The results JSON is still offered, because `build_results` checked its own schema.
  - Refusal is per download.
- **D90-13: The results JSON is canonical.** The `build_results` dict is serialized as UTF-8 JSON with sorted keys, in
  the same form as the console's other records, so two downloads of one run are byte-equal. A test pins this.

### Claude's Discretion (agent picks under Q8, recorded as picks, not rulings)
- **Module split.** Whether the inspection rendering goes into `demo6_console_pages.py` or into a new module (for
  example `demo6_console_views.py`), and whether the store-reading for inspection goes into the core or into a new
  read module. Each new module is named in the plan and bumps the `tests/test_demo1a_profile_boundaries.py` pin (now
  `== 71`) in the same plan (OQ-9). Use no `run_service_`, `demo5_` or `aa4_` prefix. The RCBND-01 closure and
  denylist must still hold.
- **The plan order.** The carried-findings plan (D90-01..04) comes first, as in D89-01. The order after it is an agent
  pick.
- Test file names and shard placement (RCBND-04).
- The display cap figure (D90-09).
- The fixed explanation texts (D90-10).
- The Run Status layout of events and lifecycle states.
- How refusals are planted in tests: corrupt store bytes in a `tmp_path` workspace, or in-memory inputs, per class.
  The planner states which for each class and proves each plant reaches the intended code.
- The exact `--port` rule for CR89-IN-03 (D90-04).

### Deferred Ideas (OUT OF SCOPE)
- CR89-IN-05, IN-06 and IN-11, and CR89G-IN-04, are carried to the v8.0 close.
- To Phase 91:
  - CR89-IN-13 (the shard-6 re-measure);
  - the real-browser journey, keyboard and contrast checks (D89-09);
  - the governed suite (Q7).
- Polling or a background run thread is not planned: start blocks (D89-12).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RCVIEW-01 | Run Status, Results and Control Detail render from the store, `build_results` and the label and citation helpers, show the fixture-run label on every screen, and show a coded-refusal view for every read-model and report refusal instead of a traceback. Enforced by named socketless handler tests. | Code map (sections "Current surfaces"); per-class plant map (verified by probe); refusal-code sets; module split; unsealed-run shape; class-to-test map |
| RCVIEW-02 | Export serves the `render_report` Markdown (with `claim_mismatches == []`) and the results JSON as downloads, writing no file. Enforced by a named test. | `render_report` / `claim_mismatches` call order (mirrors `scripts/demo5_real_render.py:347-389` without importing it); canonical JSON form `records.record_bytes`; file-open spy design |
</phase_requirements>

## Summary

Phase 90 is mostly assembly. Every data source exists and was exercised by probe on a real fixture run in a temp workspace: `store.read_run` / `read_sealed_files` give the bytes, `demo5_read_model.build_results` gives the rows (21 controls, 7 events), `demo5_report.render_report` gives 68 KB of Markdown whose `claim_mismatches` is `[]`, and `demo5_citations.resolve_store_citation` resolves each of the 24 cited records to a value of at most 125 bytes. The demo5 modules add no import top to any console closure pin (measured), only first-party names. The hard parts are governance, not code: five existing tests or rulings collide with what the decisions ask for, and two of those need a developer ruling before the plan that touches them (Open Questions 1 and 2).

The collisions, all verified against source:
1. **D90-03 vs R89-P1.** `unicodedata` is a new import top. R89-P1 says a new top is a STOP. Placing the check in the core changes the core pin instead of the adapter pin, but it is still a new top. Needs a ruling (OQ-1).
2. **D90-06 vs the RCBND-03 sweep.** `store.read_consumption` is the only store reader that returns the ledger record (and so the `run_id`). `test_console_core_never_names_the_forbidden_reach` flags any identifier, attribute, alias or string constant (docstrings included) containing `consumption`, in every module of `EXPECTED_MODULES`. `read_consumption` would fail it. Needs a ruling (OQ-2). A ruling-free alternative exists and was verified equal on a real run, but it is not what D90-06 says.
3. **D90-01 vs every existing POST test.** `request_bytes` sends no Origin on POST. Once the rule lands, every `post()` and the boundary journey get 403 unless the helper adds a default Origin.
4. **D90-10 vs `test_every_console_code_renders_a_fixed_explanation`.** It asserts `set(pages.EXPLANATIONS) == set(records.RESULT_CODES) | set(pages.ADAPTER_CODES)`. The 25 demo5 codes must live in a separate table, or that test is edited.
5. **Core codes and `len(RESULT_CODES) == 23`.** Any new `CONSOLE_*` core code edits that pin (`tests/test_demo6_console_records.py:379-381`).

**Primary recommendation:** One new pure module `demo6_console_views.py` (all inspection rendering plus the 25 + STORE_* explanation tables, calling `pages.escape` so there is one escaping home), the guarded store reads and demo5 pipeline as new functions in the core `demo6_console.py` (so the workspace guard of CR88-WR-04 still covers every read), and thin routes in the server. One module bump, 71 to 72. Open with a carried-findings plan, as D89-01 did, but split it so the one STOP item (approver, OQ-1) cannot block the others.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Run id / control id shape check, routing, same-origin rule, headers, download responses | Adapter (`demo6_console_server`) | -- | Transport policy; stays pure-function testable with no socket |
| Guarded store reads, fixture-manifest read, the demo5 call pipeline, ledger lookup | Console core (`demo6_console`) | run service store, demo5 modules | CR88-WR-04: every read of the workspace goes through `_workspace_problem`; the adapter must never read the store itself (89-RESEARCH, D89-01) |
| HTML for the index, Run Status, Results, Control Detail, Export, coded-refusal view | Views module (new, pure) | pages (escape, frame) | One escaping home (D89-07); no file, clock or environment read |
| Fixed explanations for READ_*, ORIGIN_*, LABEL_*, SEMANTICS_*, REPORT_*, CITATION_*, STORE_* | Views module | -- | Keeps `pages.EXPLANATIONS` and its equality test unchanged |
| Results JSON bytes | `records.record_bytes` | core | The console's one canonical form (`demo6_console_records.py:324-328`) |
| Report Markdown | `demo5_report.render_report` | core | Served unaltered; never re-rendered, never re-flowed |
| Review-to-run link | store ledger via the core | views (link text) | D90-06; no console record, no memory |

## Standard Stack

Stdlib only. No package is installed and no `pyproject.toml` edit (RCSRV-01). Python 3.12.10 in `.venv`. `pytest>=8,<9` is the only test dependency. [VERIFIED: probe, 89-RESEARCH]

| Module | Use | New closure top? |
|--------|-----|------------------|
| `json` | results JSON, citation display, event parse | No. In every pin already. [VERIFIED: tests/test_demo6_console_boundary.py:94-218] |
| `html` | escaping, through `pages.escape` | No. R89-P1 already admits it |
| `re` | route patterns, control-id shape | No |
| `unicodedata` | D90-03 category check | **Yes. STOP per R89-P1. See OQ-1** |
| `demo5_read_model`, `demo5_report`, `demo5_citations`, `demo5_semantics`, `demo5_labels` | the read pipeline | No new tops (measured below); new first-party names in the pins |

Measured tops of the demo5 modules (probe over `measured_closure`): `demo5_read_model` and `demo5_report` are `{__future__, collections, datetime, errno, hashlib, hayes_verify, json, jsonschema, os, pathlib, re, referencing, tempfile, typing}`; `demo5_citations` is `{__future__, collections, json, re, typing}`; `demo5_semantics` is `{__future__, json, pathlib, re, typing}`. Each is a subset of the core's pinned tops. [VERIFIED: probe]

**Package Legitimacy Audit:** No external package is recommended, so there is nothing to slopcheck. Packages removed: none. Flagged: none. Installation: none.

## Current surfaces (verified against source, cite file:line)

### Server `src/hayes_verify/demo6_console_server.py`
- `SECURITY_HEADERS` `:58-64`: CSP, X-Frame-Options, Cache-Control no-store, nosniff, Referrer-Policy. Appended once by `end_headers` `:259-262`, so any response through `_respond` carries them. `STATUS_OF` `:109-120`, default 409 `:121`.
- `_respond(status, body, content_type, extra)` `:284-297`; `_refuse(code, status, exit_code)` `:299-302`; `_redirect` `:304-308`; module-level `_html(handler, status, page)` `:462-463`.
- `match_route(path) -> (key, id) | None` `:219-230`; `route_path(key, review_id)` `:233-248` (falls back to `"/"` for any unknown key, which is also what the `?token=` redirect uses, `:386-387`). `ROUTES: {(method, key): fn}` `:595-605`, handler signature `(handler, review_id, form)`. Dispatch `:410-422`: unknown path 404; known key, wrong method 405 (`:419-421`, no `Allow`); else 404.
- `_handle` order `:364-422`: HTTP/0.9, Host (`host_allowed` `:135-139`, exact `127.0.0.1:<port>` or `localhost:<port>`), path, GET `?token=` redirect with Set-Cookie, cookie token (`cookie_token` `:154-173`, `token_matches` `:142-146`), then for POST: `?` refused, `_origin_allowed` `:355-362` (**returns True when no Origin header**, `:357-358`), `_read_form` `:316-353`, then route.
- `_post_start` `:567-582` stores `(code, exit_code, run_id)` in `state.results` (capped `RESULTS_LIMIT = 64`, `:65`) and redirects to the result route. `_run_id_of` `:559-564` accepts **any** `str`. `_get_result` `:585-592`.
- `send_error` `:264-273` routes stdlib errors (including the 501 for HEAD and PUT) through `_refuse`, which writes a body. There is no `do_HEAD`.
- `parse_arguments` `:187-208`: `--port` must match `[0-9]{1,5}` and be `<= 65535`; 80 and `00080` pass. `main` `:617-640`: `ThreadingHTTPServer(address, ...)` at `:630` is outside any `try`; `open_workspace` has already run (`:625`).
- Server source bans, enforced by `test_the_server_module_defines_main_and_a_main_guard` (`tests/test_demo6_console_server.py:505-554`) over the **whole module**: no call of `print`, `open`, `getattr`, `setattr`, `hasattr`, `vars`, `locals`, `globals`; no import of `argparse`, `hmac`, `os`, `socket`, `subprocess`; exactly one `sys.stdout.write`, inside `main`. Use `Path.read_bytes()` (an attribute call) where bytes must be read.

### Pages `src/hayes_verify/demo6_console_pages.py`
- `EXPLANATIONS` `:79-142` keyed by `records.RESULT_CODES` plus the eight `ADAPTER_CODES` `:39-57`; `_explanation` `:430-433`; `render_refusal(code, *, exit_code)` `:465-476` (heading, code, explanation, fixed fallback text for an unknown code); `render_result` `:436-462`; `render_continue` `:479-481`.
- `_page(title, body)` `:178-191` always prints `FIXTURE_LABEL` (`= labels.RUN_LABEL_FIXTURE`, `:30`) first. So **every page built through `_page` already shows the fixture-run label**. `escape` `:152-154` is the one escaping home. Private helpers `_heading`, `_definitions`, `_link`, `_sentence`, `_notice` `:198-250`.
- Explanation texts must hold none of `\ / { } < >` or `Traceback` (`tests/test_demo6_console_pages.py:263-276`).

### Core `src/hayes_verify/demo6_console.py`
- `_workspace_problem` `:299-315` is the guard (type, layout, marker, sandbox). Every public entry calls it first.
- `approve_review` `:506-542`; approver check is `re.search(r"\S", approver)` at `:525`; an existing approval gives `CONSOLE_APPROVAL_EXISTS` at `:527-529`; `_write_once` at `:539`, whose `FileExistsError` falls into the broad `except` and becomes `CONSOLE_STAGE_ERROR` (CR89-IN-07).
- `create_review` writes `review.json` with `write_bytes` at `:500` (CR89-IN-09). `_start_checked` `:567-638` follows links for the approval (`:586-588`) and writes `request.json` and `authorization.json` with `write_bytes` (`:608-611`) (CR89-IN-08).
- `list_runs` `:659-694`: rows are `{"run_id", "manifest", "event_count"}` or `{"run_id", "refusal"}`, where `refusal` is a `STORE_*` code **or the fixed text `"the directory name is not a run id"`** (`:98`, `:683`), which is not a code.
- `read_review` `:697-732` does not compare the stored id with the requested one (CR89-IN-10).
- The fixture directory for a run is `real_root.joinpath("tests", "demo3_run_fixtures", review["corpus"])` (`:618`).

### Records `src/hayes_verify/demo6_console_records.py`
- `RESULT_CODES` `:60-84` (23, pinned `== 23` at `tests/test_demo6_console_records.py:379-381`); `STAGES` `:87`; `record_bytes` `:324-328`: `json.dumps(record, sort_keys=True, indent=2, ensure_ascii=True) + "\n"`, encoded ASCII. Results of the real run: `isascii() == True`, deterministic across two builds. [VERIFIED: probe]

### Store `run_service_store.py`
- `read_run(*, run_id, store_root, repository_root) -> (manifest_bytes, events)` `:620-632`. `ValueError` for a malformed run id (`:417-421`); `StoreRefusedError(code)` for `STORE_RUN_ABSENT`, `STORE_LOG_NOT_INTACT`, `STORE_ROOT_IS_A_LINK` and the five `ROOT_REFUSAL_CODES` (`:77-90`). It checks only that the manifest names the run; it does **not** verify the event chain.
- `read_journal(*, store_root, repository_root)` `:635-644`: `STORE_JOURNAL_NOT_INTACT`. By design no service code consumes it (`:640`). Not needed by any Phase 90 screen.
- `read_sealed_files(*, run_id, store_root, repository_root) -> (package|None, terminal|None)` `:700-716`.
- `read_consumption(*, authorization_id, store_root, repository_root) -> bytes | None` `:857-879` (`None` when never consumed; `STORE_LEDGER_NOT_INTACT` for a non-canonical record). The record holds `authorization_id`, `run_id`, `manifest_sha256`, `consumed_at_utc`, `record_kind`, `schema_version` (`run_service_chain.py:594-640`). `read_consumed_ids(*, store_root, repository_root) -> frozenset[str]` `:882-904`.
- The ledger record is written at the CONSUMED step (event 4 of 7), **after** the input checks (`run_service_entry.py:1691-1722`). A run BLOCKED by an input check, before consumption, has a manifest and no ledger entry. [VERIFIED: codebase read]

### demo5 modules
- `build_results(*, package, manifest, terminal, events, fixture_manifest, retained_set=None, consumption=None, _table=None, _schema=None) -> dict` `demo5_read_model.py:496-611`. Inputs are bytes. `terminal` must be bytes (not `None`). It validates the output against `docs/demo5/RESULTS.schema.json` (`READ_OUTPUT_INVALID`). A BLOCKED or FAILED run has a terminal and **no package**, and still builds.
- `render_report(*, package, manifest, terminal, events, fixture_manifest, retained_set=None, consumption=None) -> str` `demo5_report.py:356-381`; a `CitationRefused` inside it is re-raised as `ReportRefused` with the same code (`:380-381`).
- `run_inputs(records) -> {package, manifest, terminal, events}` `:591-612` (no retained or consumption key). `claim_mismatches(text, *, records, fixture_manifest, retained_set=None, consumption=None) -> list[str]` `:615-661` **never raises**: every exception becomes a line.
- `labels.cited_record_origins(package_dict, manifest_dict, fixture_dict) -> {control_id: (origin, ...)}` `demo5_labels.py:479-487`; `labels.run_label(manifest, sha, consumption)` `:188-225`; `fixture_manifest_bound` `:260-262`.
- `citations.store_citation(run_id, file_name, *segments)` `demo5_citations.py:106-119`; `resolve_store_citation(citation, records)` `:186-199`; RUN_ID_PATTERN `SVC-[0-9a-f]{64}` `:74`.
- The refusal classes are five exception types, not four: `ReportRefused`, `ReadModelRefused`, `LabelRefused`, `CitationRefused` **and `demo5_semantics.UnknownToken`** (`demo5_semantics.py:36-47`, class attribute `code`). `scripts/demo5_real_render.py:78-83` omits `UnknownToken` (it lands in its generic `Exception` arm). The console must catch all five plus a final generic arm that gives `CONSOLE_STAGE_ERROR` in the C7 form.

### Mirror of `scripts/demo5_real_render.py:347-389` (call order, not imported)
`build_results` -> `render_report` (twice there for byte equality; the console renders once, because byte determinism is pinned by `tests/test_demo5_report_hygiene.py`) -> `claim_mismatches`. Refusals are returned as a code, never raised. That module imports `tests` helpers (`:95-100`), so the console must not import it.

## Refusal codes per class (complete sets, 25 demo5 codes) and how each is planted

All plants below were run against a real clean-corpus run in a `tempfile` workspace (bytes edited in memory, `package_sha256` in the terminal recomputed where the package changed). Column "Reach" is what `build_results` / `render_report` returned. [VERIFIED: probe `probe2.py`]

| Class | Code | Plant (store corruption in a `tmp_path` workspace after a real run) | Reach |
|-------|------|-----------------------------------------------------------------------|-------|
| READ | `READ_RECORDS_UNREADABLE` | overwrite `terminal.json` with `b"not json"` (or the manifest) | both calls |
| READ | `READ_RECORDS_NOT_BOUND` | terminal `manifest_sha256` set to 64 zeros; or delete the last event file (`0007-SEALED.json`) while keeping `terminal.json`; or another corpus's fixture manifest | both |
| READ | `READ_CONTROL_SET_DIFFERS` | `terminal.control_accounting.pop()` | both |
| READ | `READ_ACCOUNTING_DISAGREES` | `control_accounting[0].outcome = "XX"` | both |
| READ | `READ_PLACEHOLDERS_DISAGREE` | `terminal.synthetic_controls_label = "none"` (clean corpus has four placeholders: EMS-CTRL-030, -052, -062, -075) | both |
| READ | `READ_CONTROL_RESULT_ABSENT` | package control 0 `control_result = null` and `control_accounting[0].outcome = null`, digest recomputed | both |
| READ | `READ_OUTPUT_INVALID` | `terminal.known_limitations = [1]` | both |
| ORIGIN | `ORIGIN_NO_EVIDENCE_CITED` | package control 0 `cited_records = []`, digest recomputed | both |
| ORIGIN | `ORIGIN_RECORD_UNKNOWN` | package control 0 first cited `content_sha256 = "xyz"`, digest recomputed | both |
| ORIGIN | `ORIGIN_FIXTURE_NOT_BOUND` | **not reachable through `build_results`**: another corpus gives `READ_RECORDS_NOT_BOUND` first. Direct `cited_record_origins(pkg, manifest, other_fixture)` raises it. In the Control Detail path only an in-memory injection reaches it | injection only |
| ORIGIN | `ORIGIN_SOURCE_NOT_SYNTHETIC` | needs a fixture manifest with a non-synthetic source, which changes its corpus digest and trips `READ_RECORDS_NOT_BOUND` first | injection only |
| ORIGIN | `ORIGIN_RETAINED_WITHOUT_DIGEST`, `ORIGIN_RETAINED_NOT_BOUND`, `ORIGIN_RETAINED_DISAGREES` | need a retained set, which the console never passes | unreachable by construction (explanation sweep only) |
| LABEL | `LABEL_CONSUMPTION_TARGET_DIFFERS` | needs a `consumption` argument, which the console never passes | injection only |
| SEMANTICS | `SEMANTICS_UNKNOWN_TOKEN` | package control 0 `evaluator_output.applicability_source = "BOGUS_SOURCE"`, digest recomputed | both |
| REPORT | `REPORT_VALUE_UNSAFE` | package `fixture_statement` holding a backtick or `**`, digest recomputed. `build_results` is OK, `render_report` refuses: a per-download plant for D90-12 | report only |
| REPORT | `REPORT_DISPLAY_UNFILLED`, `REPORT_DERIVATION_UNKNOWN`, `REPORT_RECORDS_NOT_ONE_RUN` | internal to the renderer or the semantics file | injection only |
| REPORT | `REPORT_RETAINED_DIGEST_DIFFERS` | needs a retained set | unreachable by construction |
| CITATION | `CITATION_POINTER_INVALID`, `CITATION_NOT_IN_RUN_RECORDS`, `CITATION_RECORD_UNREADABLE`, `CITATION_FORM_INVALID` | direct `resolve_store_citation` with an out-of-range pointer, a records map lacking the file, a non-JSON record, a citation with no `#`. Through the page the citations are built by the console from the package, so only a stub of `citations.resolve_store_citation` reaches them | injection (the direct calls are the reach proof) |

**Plant discipline for the plan** (so "proves each plant reaches the intended code" is a test, not prose): every store plant uses a helper `plant_and_assert(code, mutate)` that (a) builds the mutated bytes, (b) calls the real demo5 function directly and asserts the exception's `.code == code`, and (c) only then drives the handler and asserts the body holds the code and its fixed explanation. Every injection plant monkeypatches the demo5 attribute (`monkeypatch.setattr(read_model, "build_results", raiser)`) with a stub that raises the **real exception class** built from the **real constant**, and the test labels it `injection`. A sweep test enumerates `vars(module)` for each demo5 module and asserts every constant matching `^(READ|ORIGIN|LABEL|SEMANTICS|REPORT|CITATION)_[A-Z_]+$` is a key of the explanation table, so a future code cannot ship without text.

The store-side refusals are a **seventh class the decisions did not name**. `list_runs` and the run pages surface `STORE_RUN_ABSENT`, `STORE_LOG_NOT_INTACT`, `STORE_ROOT_IS_A_LINK`, the five `ROOT_REFUSAL_CODES` and (for the ledger) `STORE_LEDGER_NOT_INTACT`, plus the non-code text `"the directory name is not a run id"`. D90-05 says a store-refused run is "listed with its code", so each needs a fixed explanation too. Recommended as an agent pick (Q8): a `STORE_*` table in the same views module; the non-code text is rendered as a fixed "not a run directory" row **without echoing the directory name** (a name that is not a run id is also not linked). Plant: `mkdir runs/SVC-<64 a>` (gives `STORE_RUN_ABSENT`) and `mkdir runs/junk-dir`. [VERIFIED: probe]

## Architecture Patterns

### Request flow

```
browser GET /runs/<id>/export/report.md
  -> ThreadingHTTPServer -> ConsoleHandler._handle
       host check -> token cookie -> (POST only: same-origin rule, form limits)
       -> match_route (regex fullmatch: run id SVC-<64hex>, control id EMS-CTRL-<3 digits>)   [shape check BEFORE any read]
       -> ROUTES[("GET","report_download")]
            -> core.read_run_records(workspace, run_id)          [guard, store.read_run, read_sealed_files, fixture manifest]
                 terminal is None -> CONSOLE_RUN_NOT_SEALED (coded view, 409)
            -> core.build_report(records)                       [render_report once, claim_mismatches]
                 refusal (5 classes)  -> views.render_coded_refusal(code, run_id)  (409)
                 mismatches != []     -> views.render_coded_refusal(CONSOLE_REPORT_MISMATCH, count)
                 ok                   -> _respond(200, text.encode("utf-8"), "text/markdown; charset=utf-8",
                                                  extra=(("Content-Disposition", "attachment; filename=..."),))
       end_headers appends SECURITY_HEADERS once
```

The Results, Run Status, Control Detail and Export pages follow the same spine and end in `views.render_*` then `_html(handler, 200, page)`. The results download is `records.record_bytes(results)` with `Content-Disposition: attachment`.

### Recommended structure (one new module)

```
src/hayes_verify/
  demo6_console.py          # + read_run_records, build_results_view, build_control_view, build_report_download, review_run_id (ledger)
  demo6_console_records.py  # + new CONSOLE_* codes (RESULT_CODES pin edit), "inspection" stage
  demo6_console_pages.py    # unchanged except small public aliases for the frame helpers; one escaping home stays
  demo6_console_views.py    # NEW, pure: render_runs_index, render_run_status, render_results, render_control_detail,
                            #            render_export, render_coded_refusal, explanation tables
  demo6_console_server.py   # + routes, same-origin rule, HEAD/Allow/port/bind edges
tests/
  test_demo6_console_views.py        # NEW (pure render, structure, escaping, explanation sweep)
  test_demo6_console_inspection.py   # NEW (socketless handler tests, plants, export, spy)
  (edits) test_demo6_console_server.py, _core.py, _records.py, _boundary.py, test_demo1a_profile_boundaries.py, suite_shards.json
```

**Module-split costing (the discretion item).**

| Option | New modules | Pin bumps | Cost | Verdict |
|--------|------------|-----------|------|---------|
| A. Everything in `pages` + server | 0 | 0 | `pages` grows about 450 lines; `tests/test_demo6_console_pages.py` `PAGES`/`PAGE_IDS` bloat; server also does store reads, which D89-01 forbids (adapter must not read the workspace) unless it calls core functions anyway | Acceptable only if the developer wants zero bumps |
| **B. One views module, reads in the core** | **1** | **71 to 72** | New-module touchpoints below; keeps the guard on every read | **Recommended** |
| C. Views module plus a new read module | 2 | 71 to 73 | A read module outside the core must call the private `_workspace_problem` or skip the guard | Not recommended |

Touchpoints for one new module (all verified): (1) the module file and the pin bump land in the **same commit**, because `_tracked_module_names()` counts modules tracked at HEAD (`tests/test_demo1a_profile_boundaries.py:525-543`), so a plan that adds the file in the working tree but commits the bump later is red between commits; (2) `len(outside) == 71` at `:1600` becomes 72, a Phase 90 docstring paragraph is added after `:1554`, and `"demo6_console_views.py"` joins `new_since_phase_23` (`:1593-1596`); `len(outside - new_since_phase_23) == 35` stays; (3) `tests/test_demo6_console_boundary.py`: add to `CORE_MODULES` (`:59-63`) and `CLOSURE_PINS` (`:94-218`); `EXPECTED_MODULES` and `test_the_demo6_module_set_is_the_expected_one` (`:954-956`) follow; (4) the new module is automatically swept by `test_console_core_never_names_the_forbidden_reach` (`:884-887`), the environment sweep (`:914-925`) and the network sweep (`:502-518`); (5) a tests file in `tests/suite_shards.json` shard-6.

**Closure-pin deltas** (no new tops anywhere unless OQ-1 is ruled in):
- `demo6_console` first_party gains `demo5_citations, demo5_labels, demo5_read_model, demo5_report, demo5_semantics` (labels is not in `_RUN_SERVICE_FIRST_PARTY`, `:72-93`).
- `demo6_console_server` first_party gains `demo5_citations, demo5_read_model, demo5_report, demo5_semantics` (labels is already there, `:209`).
- `demo6_console_pages` first_party is unchanged if pages does not import the demo5 modules. The views module's pin is pages' pin plus the demo5 modules it imports for the code constants plus itself; its tops are a subset of pages' tops.
- A skeleton-first RED commit is the established pattern (89-03, 89-04): a stub module whose functions return `""` or `None`, so RED fails by `AssertionError`, never `ImportError`. [VERIFIED: git log `24a9e7cc32`, `85959bb0b3`]

### Route shapes

New keys, GET only, all in `ROUTES` (D90-05):

| Key | Path regex (full match) |
|-----|------------------------|
| `runs` | `/runs` |
| `run_status` | `/runs/(SVC-[0-9a-f]{64})` |
| `run_results` | `/runs/(SVC-[0-9a-f]{64})/results` |
| `control_detail` | `/runs/(SVC-[0-9a-f]{64})/controls/(EMS-CTRL-[0-9]{3})` |
| `run_export` | `/runs/(SVC-[0-9a-f]{64})/export` |
| `report_download` | `/runs/(SVC-[0-9a-f]{64})/export/report\.md` |
| `results_download` | `/runs/(SVC-[0-9a-f]{64})/export/results\.json` |

Use `demo5_citations.RUN_ID_PATTERN` (or `run_service_chain.RUN_ID_PATTERN`) and `run_service_request.CONTROL_ID_PATTERN` (`"EMS-CTRL-[0-9]{3}"`, `run_service_request.py:62`); do not retype them. **Signature impact:** `match_route` returns `(key, id)` and handlers take `(handler, review_id, form)`; the control route has two ids. Smallest change: the second element becomes a `subject` that is a `str` for one-id routes and a `(run_id, control_id)` tuple for `control_detail`; `route_path` accepts the same; handlers type it as `object`. `route_path` must learn every new key, or the `?token=` redirect for a `/runs/...` path falls back to `"/"` (`:386-387`). `tests/test_demo6_console_server.py:1105` (`set(CASE_KEYS) == set(server.ROUTES)`) and `:1121` (`server.route_path(key[1], review_id)`) are edited in the same plan.

### Run Status and the unsealed run (D90-08)

Define "sealed" as **`read_sealed_files(...)[1] is not None`** (a terminal exists), not `terminal_state == SEALED`: a BLOCKED or FAILED run has a terminal and no package and still builds results and a report. An unsealed run (probe: delete `terminal.json`, `package.json` and `events/0007-SEALED.json` in a `tmp_path` store) reads as: `read_run` returns 6 events named `0001-RECEIVED.json .. 0006-EVALUATING.json`; `read_sealed_files` returns `(None, None)`; `list_runs` gives `event_count 6`; the ledger entry still exists. [VERIFIED: probe]

- Pass `terminal` to `build_results` only when it is not `None`; `build_results(terminal=b"")` gives `READ_RECORDS_UNREADABLE`, not "not sealed".
- Event states come from the file names (`re.fullmatch(r"([0-9]{4})-([A-Z_]+)\.json", name)`); parsing each event's JSON for `entered_at_utc` is optional. `read_run` does not verify the chain, so do not present the list as verified.
- A new core code `CONSOLE_RUN_NOT_SEALED` (409) and `CONSOLE_RUN_UNKNOWN` (404, a well-formed id the store reports `STORE_RUN_ABSENT`) and `CONSOLE_CONTROL_UNKNOWN` (404) are needed. They extend `RESULT_CODES` (pin `== 23` edit) or live as adapter codes in `ADAPTER_CODES`; either way each needs an explanation, and `STATUS_OF` entries.
- During an in-flight start the threaded server can answer a GET for the same run; it will show as unsealed. This is correct and needs no lock.

### Control Detail citation resolution (D90-09)

For control `c` at package index `k` (look it up by `control_id`, as `demo5_report.py:414-421` does, never by manifest position) and cited entry `m`, the citation is `store_citation(run_id, "package.json", "controls", k, "cited_records", m)` and it resolves to `{"content_sha256", "evidence_record_id"}`. The records map is `{store_citation(run_id, name).split("#",1)[0]: bytes}` for `manifest.json`, `terminal.json`, `package.json` (when present) and `events/<name>`, exactly as `tests/demo5_report_support.py:68-94` builds it (that file is a test helper; reimplement the six lines in the core). Origins come from `labels.cited_record_origins(package, manifest, fixture)` (a tuple per control, in `cited_records` order). A BLOCKED or FAILED run has no package: its rows have `cited_records == []` and the page states "No evidence record is cited" (the report's `NO_EVIDENCE_CITED` text is `demo5_report.py:106`; reuse by import, do not retype).

Measured on a real run: 21 controls; 24 cited records; every resolved value 125 bytes or less (sorted, indent 2); the largest whole `evaluator_output` is 1,026 bytes (clean) and 1,108 bytes (mismatch). [VERIFIED: probe]

### Display cap (D90-09), recommended figure

**4,096 bytes** of the `json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)` text, with a visible note "truncated at 4096 bytes; the full value is in the results JSON export". Rationale: 32 times the largest measured cited-record value (125) and about four times the largest measured `evaluator_output` (1,108), so a real run never truncates and a planted 10,000-byte value always does. Because `ensure_ascii=True`, bytes equal characters and a cut never splits a multi-byte character. Pre-registered figures for the plan: `cap == 4096`; the planted value is 10,000 bytes; the rendered `<pre>` holds exactly 4,096 characters of it (`escape` may lengthen the escaped text, so assert on the text before escaping, then that no `<script>` survives). [ASSUMED: figure is an agent pick, no source gives a number]

### Same-origin rule (D90-01), recommended exact form

Replace `_origin_allowed` (`:355-362`) with a rule used for every POST, evaluated at the same place (`:403`), before `_read_form` and routing:
1. If `Origin` is present: exactly one header, equal to `"http://" + <the one Host header value>`. (Host was already validated as `127.0.0.1:<port>` or `localhost:<port>`, so this also enforces "matching the Host the request used".) Anything else is refused, **even if `Sec-Fetch-Site: same-origin` is also present**.
2. If `Origin` is absent: exactly one `Sec-Fetch-Site` header equal to `same-origin` is accepted; anything else (absent, `cross-site`, `same-site`, `none`, duplicates) is refused.
3. Neither: 403 `CONSOLE_ORIGIN_REFUSED`.

"Origin wins" is an agent pick (D90-01's text reads as "either"); it is the stricter reading and loses no real request, because a browser form POST sends both. `Sec-Fetch-Site` is a forbidden request header (scripts cannot set it) and is sent to potentially trustworthy URLs, which per the Secure Contexts spec include loopback. [CITED: developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site; the loopback inference is the spec's, not MDN's] The reviewer's own text says modern browsers send it on form POSTs (89-REVIEW CR89-IN-12).

### `--port` rule (CR89-IN-03)

Refuse `--port` whose integer value is `80`. Browsers omit the default port from `Host` for `http`, so a request to `127.0.0.1:80` carries `Host: 127.0.0.1` and `host_allowed(["127.0.0.1"], 80)` is False (`:135-139`), giving every request a 400 (89-REVIEW CR89-IN-03, probe P10). MDN confirms the port is optional and implied when it is the default. [CITED: developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host] No other port needs refusing: the Host check builds `f"127.0.0.1:{port}"` from the integer, so `08080` already works. Implementation: `if port > 65535 or port == 80: return None` at `:202`. Test: `parse_arguments(["--workspace","a","--port","80"]) is None` and the `00080` spelling; add the two to the refused list of `test_the_launch_arguments_line_and_token` (`tests/test_demo6_console_server.py:567-577`).

### Bind failure (CR89-IN-04)

Wrap `ThreadingHTTPServer(address, make_handler(state))` (`:630`) in `try/except OSError`, write one fixed line `console refused: CONSOLE_BIND_FAILED` to stderr and return 2 (matches the agent pick 10 form at `:626-628`). Test: because the whole-file AST test bans nothing about `try`, the simplest executable check is to call `main` with `monkeypatch.setattr(server, "ThreadingHTTPServer", raiser)` where `raiser` raises `OSError`: nothing binds and nothing serves (`serve_forever` is never reached), `open_workspace` runs against a `tempfile` workspace passed as `--workspace`. This amends agent pick 9 ("main is never called in tests"), which is an agent pick, not a ruling; disclose it. Fallback if the planner will not amend pick 9: an AST assertion that the constructor call sits inside an `ast.Try` whose handler names `OSError` and whose body returns the constant 2. Add the code to `pages.ADAPTER_CODES` with an explanation, or keep it a server-local constant that is never rendered.

### HEAD and Allow (CR89-IN-01, -02)

`do_HEAD` is absent, so HEAD reaches `send_error(501)` and gets a body. Fix in `_respond`: skip `self.wfile.write(body)` when `self.command == "HEAD"` (keep the headers, including `Content-Length`, which RFC 9110 permits). For 405, `_handle` already knows the key (`:419-421`); build `Allow` from `sorted(method for method, known in ROUTES if known == key)` and pass it through `_respond(extra=...)`. Tests: `HEAD /` gives status 501, no body, security headers once; `GET /reviews` gives 405 with `Allow: POST`; `POST /reviews/<id>/plan` gives 405 with `Allow: GET`.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| Results JSON bytes | a second serializer | `records.record_bytes(results)` | The console's one canonical form; ASCII, sorted, indent 2, trailing LF; byte-stable across builds [VERIFIED: probe] |
| Run id / control id shape | new regex strings | `citations.RUN_ID_PATTERN`, `request_contract.CONTROL_ID_PATTERN` | Single-sourced; a retyped copy drifts |
| Records map for citations | a path joiner | `citations.store_citation(run_id, name).split("#", 1)[0]` | The grammar refuses a malformed run id; no store root ever appears |
| Report validity | your own claim re-check | `report.claim_mismatches(text, records=..., fixture_manifest=...)` | The checker re-runs the read model and the registry |
| Origin of a cited record | re-deriving it | `labels.cited_record_origins` | The report itself never re-derives (`demo5_report.py:44-52`) |
| Fixture label text | a string literal | `labels.RUN_LABEL_FIXTURE` (already `pages.FIXTURE_LABEL`) | D89-10; a retyped label also trips the `retained` needle |
| Escaping | `html.escape` in the new module | `pages.escape`, called as `pages.escape(...)` at call time | One escaping home; `test_the_escaping_is_load_bearing` disarms it by `monkeypatch.setattr(pages, "escape", str)` and a second home would survive the disarm |
| Refusal classes | a `Refusal` base class guess | the tuple `(ReportRefused, ReadModelRefused, LabelRefused, CitationRefused, UnknownToken)` | Five unrelated `ValueError` subclasses, each with `.code` |

**Key insight:** every printed value on every new screen is a record or a demo5 output. The risk is never computation; it is echoing something the store or a plant controls (a directory name, a detail string, a citation) without escaping, or letting a refusal's text carry a path.

## Common Pitfalls

### Pitfall 1: `read_consumption` trips the RCBND-03 sweep (OQ-2)
**What goes wrong:** the new core function that looks up the ledger fails `test_console_core_never_names_the_forbidden_reach`.
**Why:** `forbidden_reach_problems` (`tests/test_demo6_console_boundary.py:379-388`) flags every `Name`, `Attribute`, `arg`, `keyword`, `alias`, definition name and **string constant** (so docstrings) containing a needle; the needles are `retained`, `consumption`, `publish_v67`, `install_network_block` (`:251-256`). The sweep runs over every `EXPECTED_MODULES` source. Today no `demo6_*.py` file contains `consumption` or `retained` even in a docstring. [VERIFIED: grep]
**How to avoid:** do not paper over it with an alias or a `getattr` of an assembled name (that is evasion, and the dynamic-name pin in `test_run_service_crash_matrix.py` bans non-literal `getattr`). Rule OQ-2 first. Also never spell the key `"retained_set_sha256"` as a string literal when showing the manifest; iterate the manifest's items generically or show named fields only. Keep new docstrings free of both words (use "ledger entry" and "replay set").
**Warning signs:** `consumption`, `retained` or `publish_v67` in any new line, comment excluded (comments are not AST) but docstrings included.

### Pitfall 2: every existing POST test breaks on D90-01
**What goes wrong:** `request_bytes` (`tests/test_demo6_console_server.py:131-155`) adds no Origin, so after the rule lands `post()`, the journey in `tests/test_demo6_console_boundary.py:668-706` (which imports `request_bytes`) and about thirty server tests get 403.
**How to avoid:** change `request_bytes` once: for `POST`, when `headers` holds neither `Origin` nor `Sec-Fetch-Site`, add `Origin: http://<host>` (and nothing when `host is None`); add an `origin` keyword to opt out. `test_a_post_from_a_foreign_origin_is_refused` (`:458-469`) passes an explicit `Origin` header and must not get a second one (two Origins are refused). The RED-first order is: edit the helper and add the new tests in the RED commit, with the helper default **off** until the green commit, or write the new tests to pass `origin=None` explicitly. Pick one and state it in the plan.

### Pitfall 3: the explanation-equality test
**What goes wrong:** adding the 25 demo5 codes (and STORE_* and the new `CONSOLE_*` inspection codes) to `pages.EXPLANATIONS` breaks `test_every_console_code_renders_a_fixed_explanation` (`tests/test_demo6_console_pages.py:263-276`).
**How to avoid:** a separate table in `demo6_console_views` for the demo5 and STORE codes; new `CONSOLE_*` codes go to `records.RESULT_CODES` (edit the `== 23` pin at `tests/test_demo6_console_records.py:379-381`) or `pages.ADAPTER_CODES`, with a `pages.EXPLANATIONS` entry. Apply the same banned-character rule (`\ / { } < >`, `Traceback`) to the new table.

### Pitfall 4: the fixture-manifest corpus is not recorded on the run
**What goes wrong:** `build_results` needs the fixture manifest bytes the run bound, and the store keeps only `fixture_corpus_sha256`.
**How to avoid:** read `real_root/tests/demo3_run_fixtures/<corpus>/manifest.json` for each name in `records.CORPUS_NAMES` and choose the one for which `labels.fixture_manifest_bound(manifest_dict, fixture_dict)` is true; if none is, pass the first and let the read model refuse `READ_RECORDS_NOT_BOUND` (an honest code). Do not map run to review to corpus: the review may have been deleted.

### Pitfall 5: `list_runs` rows are not all codes
**What goes wrong:** the `refusal` value is `"the directory name is not a run id"` for a non-run directory (`demo6_console.py:98,683`). Rendering it as a code, or echoing the directory name, leaks text the store did not coin.
**How to avoid:** the views module maps the two forms: a `STORE_*` code gets its explanation; the fixed text gets a fixed "not a run directory" row; the directory name of such a row is neither echoed nor linked. A name that matches the run-id pattern and carries a code is linked.

### Pitfall 6: the run id from the start envelope is unchecked
**What goes wrong:** `_run_id_of` (`:559-564`) returns any `str`. D90-07 now builds a `Location` header from it.
**How to avoid:** re-validate with `re.fullmatch(citations.RUN_ID_PATTERN, run_id)` before the redirect; fall back to the minimal result page when it fails. The existing stub envelope has `run_id: None`, which keeps `test_approve_and_start_are_separate_posts` on the old path.

### Pitfall 7: the closure and denylist after the new imports
**What goes wrong:** the core pin, the server pin and the views pin are exact sets (`closure_pin_problems`); a missing first-party name is "missing", an extra is "added".
**How to avoid:** pre-register the deltas listed under "Closure-pin deltas", measure once with `measured_closure`, and treat any difference as a STOP. Do not import `run_service_retained` (importers gate), `demo5_real_render` or anything from `tests`.

### Pitfall 8: outcome literals and the other source tripwires
**What goes wrong:** a view that styles by outcome spells `PASS`, `FAIL`, `AUTHORITY_GAP` or `NOT_APPLICABLE`. The routing sweep pins those constants at 13 (`tests/test_demo1a_profile_boundaries.py:1093-1109`).
**How to avoid:** render `row["outcome"]` and `row["outcome_display"]` verbatim; style by `row["category"]["category"]` or not at all. Also: no `run_service_*` module name; no `getattr`/`hasattr` with a non-literal; no module-level `EXIT_* = int` outside {0, 2-14, 20-27}; no string `applicability_state` or `live_evaluat`; no line over 100 characters (inline HTML must wrap); no new `# noqa`. Run `tests/test_demo0_*` after the new module (memory: discovery tokens count string literals).

### Pitfall 9: ruff and the protected worktree
Lint only the files each task edits, never `--fix`, never repo-wide; run `tests/test_lint_line_length_regression.py` (shard-6) because plain ruff-clean is not the lint contract. Never `git clean`, `reset`, `stash`, `checkout --`, `restore --`, or `--basetemp`.

### Pitfall 10: shard accounting
Each plan that adds tests edits the shard-6 row and `unsharded_collected` by the same delta (`tests/suite_shards.json:4,378`; `tests/test_suite_shard_partition.py:181-190` requires the shard counts to sum to `unsharded_collected` and to be at least the AST floor). The pin is already stale by about 20 (CR89-IN-13, re-measured at Phase 91); add exactly the measured `--collect-only` delta of the new tests and do not "fix" the base. Each new test file belongs in exactly one shard (shard-6, beside the other `test_demo6_*`).

## Code Examples

### The demo5 pipeline in the core (call order mirrors `scripts/demo5_real_render.py:347-389`)

```python
# Source: scripts/demo5_real_render.py:347-389 (shape only); src/hayes_verify/demo5_report.py:356-381, 615-661
_REFUSALS = (
    report.ReportRefused,
    read_model.ReadModelRefused,
    labels.LabelRefused,
    citations.CitationRefused,
    semantics.UnknownToken,
)

def build_report(inputs: dict, records_map: dict, fixture: bytes) -> ConsoleResult:
    try:
        text = report.render_report(           # module attribute, so an in-memory disarm reaches it
            package=inputs["package"], manifest=inputs["manifest"], terminal=inputs["terminal"],
            events=inputs["events"], fixture_manifest=fixture,
        )
        mismatches = report.claim_mismatches(text, records=records_map, fixture_manifest=fixture)
    except _REFUSALS as refused:
        return ConsoleResult(refused.code, "", None)          # the code only; never str(refused)
    except Exception as error:                                # noqa-free: no BLE001 in the core's pattern? see below
        return _refused(CONSOLE_STAGE_ERROR, stage_error("inspection", error))
    if mismatches:
        return ConsoleResult(CONSOLE_REPORT_MISMATCH, "", len(mismatches))
    return ConsoleResult(CONSOLE_OK, "", text)
```

The core's existing broad arms carry `# noqa: BLE001 -- D88-07` (`demo6_console.py:387,502,541,653,693,731,750`), so a new broad arm in the core follows that precedent; the server module must stay at zero noqa (`89-06-PLAN` item 3). The refusal tuple is built from module attributes, not from the names `consumption` or `retained`. `build_results` and `render_report` are called with explicit keywords, never `**inputs`, so the two forbidden keywords are never in the source.

### Canonical results download

```python
# Source: src/hayes_verify/demo6_console_records.py:324-328
body = records.record_bytes(results)       # ASCII, sorted keys, indent 2, one trailing LF
handler._respond(200, body, "application/json; charset=utf-8",
                 (("Content-Disposition", 'attachment; filename="' + run_id + '-results.json"'),))
```

`run_id` here is only ever the route-matched `SVC-<64 hex>` string, so the header value cannot carry a quote, CR or LF. The Markdown download uses `text.encode("utf-8")` of the unaltered `render_report` text (68,386 characters, ASCII, for the clean fixture run) and `text/markdown; charset=utf-8`. [VERIFIED: probe]

### File-open-for-writing spy (D90-11)

```python
# Source: this research; pattern after tests/test_demo6_console_boundary.py:343-351 (recorders installed first)
import builtins, io, os

WRITE_MODES = ("w", "a", "x", "+")
WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_APPEND | os.O_TRUNC

def install_write_spy(monkeypatch) -> list:
    writes: list = []
    real_open, real_io_open, real_os_open, real_fileio = builtins.open, io.open, os.open, io.FileIO

    def spy_open(target, mode="r", *a, **k):
        if any(ch in str(mode) for ch in WRITE_MODES):
            writes.append(("open", str(mode)))
        return real_open(target, mode, *a, **k)

    def spy_os_open(target, flags, *a, **k):
        if flags & WRITE_FLAGS:
            writes.append(("os.open", flags))
        return real_os_open(target, flags, *a, **k)

    class SpyFileIO(real_fileio):
        def __init__(self, target, mode="r", *a, **k):
            if any(ch in str(mode) for ch in WRITE_MODES):
                writes.append(("FileIO", str(mode)))
            super().__init__(target, mode, *a, **k)

    monkeypatch.setattr(builtins, "open", spy_open)
    monkeypatch.setattr(io, "open", spy_open)       # pathlib's read_bytes/write_bytes go through io.open
    monkeypatch.setattr(os, "open", spy_os_open)
    monkeypatch.setattr(io, "FileIO", SpyFileIO)     # the core's _open_exclusive uses io.FileIO
    return writes
```

Install it **after** the run exists and **before** the two downloads, then assert `writes == []`. Belt and braces, also assert a before/after listing and sha256 of every file under the workspace root is equal (the `listing(ws)` helper already exists, `tests/test_demo6_console_server.py:648-650`; extend it with digests). Load-bearing leg (in memory only): monkeypatch the report builder to a stub that does `Path(tmp / "x").write_bytes(b"x")`; with the spy installed `writes != []`, so `assert writes == []` raises `AssertionError`; print the `RED` line; undo; the armed assertion passes. Note: `tempfile.mkstemp` reaches `os.open` through the module attribute, and C-level `FileIO` opens do not, which is why four spies and the digest comparison are all listed. [ASSUMED: the exact set of Python-level hooks catches every write path used here; the digest comparison is the backstop]

### Control id must belong to the manifest

```python
# route regex proves the shape; the manifest proves membership; neither echoes the input
manifest_dict = json.loads(records_bytes["manifest"])
if control_id not in manifest_dict["control_ids"]:
    handler._refuse(CONSOLE_CONTROL_UNKNOWN)      # fixed page, no id echoed
```

## State of the Art

| Old | Current | When | Impact |
|-----|---------|------|--------|
| Phase 89 minimal result page after Start | 303 redirect to `/runs/<run_id>` (D90-07) | Phase 90 | `_post_start` branches on a validated run id; the minimal page stays for refused or malformed starts |
| "No start result is held in this launch" after a restart | review looks up the ledger (D90-06) | Phase 90 | `test_the_result_page_after_a_restart_says_no_result_in_this_launch` (`tests/test_demo6_console_server.py:834-845`) is edited |
| POST with no Origin accepted (CR89-IN-12) | same-origin required on every POST (D90-01) | Phase 90 | `request_bytes` default (Pitfall 2) |

**Deprecated here:** T-89-81 as written (its enforcing test does not enforce its claim, CR89G-WR-01). Superseded by the row in "Security Domain"; `89-06-PLAN.md` is not edited.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The display cap should be 4,096 bytes | Display cap | Cosmetic. Any figure of at least 1,108 and a few thousand passes the same tests. Planner may substitute |
| A2 | One new module `demo6_console_views.py` is the right split (Option B) | Architecture | If the developer wants zero bumps the work moves into `pages` and the server (Option A); same decisions, different files |
| A3 | "Origin wins when both Origin and Sec-Fetch-Site are present" | Same-origin rule | A stricter reading than D90-01's "either"; a real browser form POST sends both and is unaffected |
| A4 | Refusing exactly port 80 satisfies "a value whose URL no browser request could pass the Host check with" | `--port` rule | If the developer reads the clause as also covering ports that need privileges, the rule widens; no Host-check reason exists for that |
| A5 | Status codes for the new coded views: run or control unknown 404, not sealed and claim mismatch and every demo5 or STORE code 409 | Route shapes | Cosmetic; the default for unlisted codes is already 409 (`:121`) |
| A6 | The write spy's four hooks plus the digest comparison catch every write path in the downloads | File-open spy | A missed path would let a write pass the spy; the before/after digest comparison is the backstop |
| A7 | Run Status shows a refusal from the results step as an inline coded notice beside the manifest and events, while Results, Control Detail and Export show a whole-page coded view | Run Status | If the developer wants the whole page replaced everywhere, a one-line change |
| A8 | Calling `main` with a monkeypatched `ThreadingHTTPServer` that raises `OSError` is safe in tests | Bind failure | It amends agent pick 9 (an agent pick); AST-only is the fallback |
| A9 | Loopback requests carry `Sec-Fetch-Site` in browsers | Same-origin rule | The spec lists loopback as potentially trustworthy; real-browser confirmation is the Phase 91 human checkpoint, not a test here |

## Open Questions

1. **D90-03 needs `unicodedata`, which is a new import top (developer ruling required; STOP).**
   - What we know: D90-03 names `unicodedata.category` explicitly. No `src` file imports `unicodedata` today (grep). R89-P1 pins the adapter's extra tops to exactly `{html, http, urllib}` and CONTEXT says "A new top is a STOP, not a pick". `unicodedata` is not in `FORBIDDEN_TOPS` (`tests/test_aa4_suite_offline.py:311-325`), so it is not a network concern.
   - Placement changes which pin moves, not whether one moves. In the adapter (server or pages): the adapter's extra tops become `{html, http, urllib, unicodedata}`, which violates R89-P1 literally. In the core (`approve_review`, `demo6_console.py:525`) or the records module: the adapter's extra tops stay exactly three (the check is `tops - core's pinned tops`, `tests/test_demo6_console_boundary.py:482-488`), but the core's pinned tops gain `unicodedata`, and so do the pins of every module whose closure includes the core or records.
   - A zero-import alternative exists: `str.isprintable()` refuses `Cc` and `Cf` but also `Zs` (except a plain space), `Zl`, `Zp`, `Co`, `Cs` and `Cn`. It is stricter than D90-03 (it would refuse a no-break space), so it is not what was ruled.
   - Recommendation: ask the developer, in the R89-P1 form, to choose among: (a) admit `unicodedata` as a top in the core and re-pin (the check lives in `approve_review`, so R89-P1 is untouched); (b) admit it as a fourth adapter-extra top; (c) accept `isprintable` as the check. The planner must put the D90-03 task behind that answer and keep every other carried finding independent of it. Do not resolve it by editing a pin.

2. **D90-06 needs `store.read_consumption`, which the RCBND-03 sweep forbids (developer ruling required).**
   - What we know: `read_consumed_ids` returns ids only, so it cannot give the run id. `read_consumption` (`run_service_store.py:857`) is the only public reader of the ledger record that holds `run_id`; the only other route is the private `_records_in`, which D90-06 forbids ("never by a raw path"). The name contains `consumption`, and `forbidden_reach_problems` flags an attribute, keyword, alias or string containing it in any of `EXPECTED_MODULES`.
   - A ruling-free alternative, verified equal on a real run: `run_service_request.run_id_for(records.build_request(review))` gives the same run id as both the start envelope and the ledger record (probe: `derived == envelope: True`, `ledger run_id == envelope: True`), `store.read_consumed_ids` confirms the ledger entry, and `store.read_run` confirms the run exists. It differs from D90-06's text (the record does not supply the run id) and would also link a run BLOCKED before consumption, which D90-06's "no ledger entry means not started" does not.
   - Related observation (no ruling needed beyond the above): a run BLOCKED by an input check has a manifest and no ledger record (`run_service_entry.py:1691-1722`), so under D90-06 as written its review shows "not started" even though a run exists. The POST Start redirect (D90-07) still reaches it through the envelope.
   - Recommendation: the developer rules either (a) narrow the needle in `FORBIDDEN_REACH_NEEDLES` to exempt exactly the identifier `read_consumption`, with a named test that its only call site passes `authorization_id`, `store_root` and `repository_root` and nothing else, or (b) amend D90-06 to the derived-run-id form. Do not alias or assemble the name.

3. **Where does the D90-06 link appear?** CONTEXT says "the review pages". Recommended agent pick: the Authorization screen and the result route show "Run: not started" or a link to `/runs/<run_id>`; Target and Plan do not (they are pre-approval). Low risk; record it as a pick.

4. **CR89G-IN-05's "link back to the review".** The refused Target page is the review's landing page, so a link to itself is useless. Recommended pick: link to that review's Plan and Authorization screens (both still answer 200 with a corrupt pinned copy, `89-REVIEW-GAPS.md` IN-05) and to `/runs`. Record it as a pick.

5. **STORE_* explanations.** D90-10 names six classes plus the console's own codes; D90-05 requires a store-refused run to be listed "with its code". The seventh class needs fixed text too (see "Refusal codes per class"). Recommended pick, no ruling needed unless the developer objects.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | every command | yes | 3.12.10 | none (bare `python` is denied by the guard hook, T-1-28) |
| pytest with `-p tests.aa4_suite_netblock` | every test | yes | 8.4.2 (from the `.pyc` names) | none |
| `jsonschema` | `build_results` schema check | yes (already in every closure) | -- | none |
| `tests/demo3_run_fixtures/{clean,mismatch}/manifest.json` | fixture manifest for each run | yes | -- | none |
| `docs/demo5/RESULTS.schema.json`, `docs/demo5/SEMANTICS_TABLE.json` | read model | yes (used by the probes) | -- | none |
| A network, a browser, GitHub | nothing in this phase | not used | -- | real-browser checks are the Phase 91 human checkpoint |

**Missing dependencies with no fallback:** none. **With fallback:** none.

## Validation Architecture

Nyquist validation is enabled: `.planning/config.json` has no `workflow.nyquist_validation` key.

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.x |
| Config file | none beyond `pyproject.toml`; the workflow `test_command` is `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` (`.planning/config.json`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo6_console_inspection.py tests/test_demo6_console_views.py` |
| Phase battery | the six existing demo6 files plus the two new ones, in the foreground, one invocation, never `--basetemp`, never the full suite |
| Full suite | not run here (hours; Phase 91) |

Each socketless test builds a real clean-corpus run in a `tempfile.TemporaryDirectory()` workspace outside the repo (a real fixture run took well under a second per run in the probes). The pure view tests need no workspace.

### Phase Requirements to Test Map (names are agent picks)

| Req / Decision | Behavior | Test type | Automated command | File |
|----------------|----------|-----------|-------------------|------|
| RCVIEW-01 / SC1 | Run Status, Results, Control Detail, index render over a fixture run, each shows the fixture-run label | handler | `... tests/test_demo6_console_inspection.py::test_every_inspection_screen_shows_the_fixture_label` | new, Wave 0 |
| RCVIEW-01 / SC1 | the label shown equals the run's own `run_label` and the case is `fixture` (a non-fixture case is refused) | handler + in-memory | `::test_a_non_fixture_run_label_is_refused` | new |
| RCVIEW-01 / SC2 | one planted refusal per class renders the coded view with the code and fixed text, no path, detail or traceback | handler, parametrized by the plant table | `::test_every_planted_refusal_renders_the_coded_view` | new |
| RCVIEW-01 / SC2 | every demo5 code constant has a fixed explanation | pure sweep | `tests/test_demo6_console_views.py::test_every_demo5_refusal_code_has_a_fixed_explanation` | new |
| RCVIEW-01 | each store plant reaches its code at the demo5 function | direct | `::test_each_store_plant_reaches_its_intended_code` | new |
| RCVIEW-01 | refusal views carry no store root, no exception name, no `Traceback` | handler | `::test_the_coded_view_echoes_nothing_from_the_store` | new |
| D90-05 | run and control ids shape-checked before any store read | handler + spy on `store.read_run` | `::test_a_malformed_run_or_control_id_never_reaches_the_store` | new |
| D90-05 | control id not in the manifest is refused without echo | handler | `::test_a_control_id_outside_the_manifest_is_refused` | new |
| D90-05 | every new route carries the security headers exactly once | handler | `tests/test_demo6_console_server.py::test_every_route_response_carries_the_security_headers` | edit |
| D90-05 | no inspection GET changes the workspace | handler + digest | `::test_no_inspection_get_changes_state` | new |
| D90-06 | after a restart a review links to its run, an unstarted review says "not started" (gated on OQ-2) | handler | `::test_a_review_finds_its_run_from_the_ledger_after_a_restart` | new |
| D90-07 | Start redirects to `/runs/<id>` when the envelope carries a valid run id; otherwise the minimal page | handler | `::test_start_redirects_to_run_status_and_falls_back_to_the_result_page` | new |
| D90-08 | unsealed run: status shows manifest, events, coded notice; the other three refuse with `CONSOLE_RUN_NOT_SEALED` | handler | `::test_an_unsealed_run_shows_status_and_refuses_the_rest` | new |
| D90-09 | Control Detail shows the row, each citation, its origin, its value; a failing citation gets its own coded row | handler | `::test_control_detail_resolves_each_citation` and `::test_a_citation_that_fails_to_resolve_gets_its_own_row` | new |
| D90-09 | a value over the cap is truncated with a visible note | pure + handler | `tests/test_demo6_console_views.py::test_a_value_over_the_cap_is_truncated_with_a_note` | new |
| RCVIEW-02 / SC3 | report download is `render_report` bytes unaltered, `text/markdown; charset=utf-8`, `Content-Disposition: attachment`, with `claim_mismatches == []` | handler | `::test_the_report_download_is_the_render_report_text_unaltered` | new |
| D90-12 | a mismatch refuses only the report, shows the count not the lines, results JSON still served | handler + in-memory | `::test_a_claim_mismatch_refuses_only_the_report_download` | new |
| D90-12 | the claim check is load-bearing | in-memory | `::test_the_claim_check_is_load_bearing` | new |
| D90-13 | two results downloads are byte-equal and equal `records.record_bytes(build_results(...))` | handler | `::test_the_results_json_is_canonical_and_byte_equal` | new |
| RCVIEW-02 / D90-11 | neither download opens a file for writing | handler + spy | `::test_export_writes_no_file` and its in-memory leg | new |
| RCBND-03 | the inspection path passes no retained set and no consumption (recorders on `build_results`, `render_report`, `claim_mismatches`) | handler | `tests/test_demo6_console_boundary.py::test_console_inspection_passes_no_retained_set_and_no_consumption` | new in an existing file |
| D90-01 | POST with neither Origin nor Sec-Fetch-Site refused (the reviewer's reproduction); correct Origin and `same-origin` accepted; foreign Origin and `cross-site` refused; in-memory legs | handler | `tests/test_demo6_console_server.py::test_a_post_needs_a_same_origin_signal` (+ three siblings) | new in an existing file |
| D90-02 | the three cookie cases; the `casefold` and `multi_header_join` mutants die in memory | handler + in-memory | `::test_exactly_one_exact_name_cookie_pair_counts` (edit) and `::test_the_cookie_parser_mutants_are_killed` | edit + new |
| D90-03 | approver with a `Cc` or `Cf` character refused with a field error beside the input (gated on OQ-1) | core + handler | `tests/test_demo6_console_core.py::test_an_approver_with_a_control_or_format_character_is_refused` | new |
| D90-04 | Target refusal page links onward and still fails closed | handler | `::test_the_target_refusal_page_links_onward` | new |
| D90-04 | HEAD no body; 405 `Allow`; port 80 refused; bind failure coded and non-zero | handler / pure / main | `::test_head_gets_no_body`, `::test_405_carries_allow`, `::test_port_80_is_refused`, `::test_a_bind_failure_is_coded` | new |
| D90-04 | concurrent approvals give `CONSOLE_APPROVAL_EXISTS`; `start_run` refuses linked approval and output files; `review.json` write-once; stored id must equal requested id | core | four named tests in `tests/test_demo6_console_core.py` | new |
| RCBND-01, RCBND-04 | closure, tops, module set, forbidden-reach and environment sweeps include the new module; module pin 72 | static | `tests/test_demo6_console_boundary.py` (six tests) and `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | edit |

### Sampling Rate
- **Per task commit:** the single test file the task edits, plus `tests/test_demo6_console_boundary.py` when any import changed.
- **Per plan merge:** the eight demo6 files plus `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set`, then `tests/test_lint_line_length_regression.py`, `tests/test_suite_shard_partition.py`, and the tripwire files in Pitfall 8 (`tests/test_run_service_crash_matrix.py` dynamic-name and run-service pins are in a very long file; run only the named tests) each in the foreground. Lint only edited files.
- **Phase gate:** the battery above green, the port-80 and write-spy tests green, then `/gsd-verify-work`. The governed suite is Phase 91.

### Wave 0 Gaps
- [ ] `tests/test_demo6_console_views.py`, `tests/test_demo6_console_inspection.py`: new, each added to shard-6 in `tests/suite_shards.json` with the measured `--collect-only` delta.
- [ ] `src/hayes_verify/demo6_console_views.py` skeleton whose functions return `""` or `None`, committed with the RED tests, the pin bump and the shard row (RED must fail by `AssertionError`, never `ImportError`).
- [ ] Shared plant helpers (build a real run in a temp workspace; `plant_and_assert`; `unseal`; the write spy) in the inspection test file, not in `tests/` support modules the sources could import.
- [ ] `request_bytes` Origin default (Pitfall 2).
- [ ] No framework install needed.

### Pre-registered figures (measure once, then a mismatch is a STOP)
From the real clean run (probe): 7 events (`RECEIVED, VALIDATED, AUTHORIZED, CONSUMED, ACQUIRING, EVALUATING, SEALED`), 21 controls, 24 cited records, 4 placeholder controls (EMS-CTRL-030, -052, -062, -075), run label case `fixture` with text "Fixture run: no material was retained from the target", `claim_mismatches == []`, report 68,386 characters, results `record_bytes` 23,910 bytes (clean) and 24,078 (mismatch), largest cited-record value 125 bytes, largest `evaluator_output` 1,026 bytes (clean) and 1,108 (mismatch). Unsealed shape: 6 events, `(None, None)`. Pin 71 to 72. Do not pin the byte sizes in tests (they vary with the corpus); pin the structural figures. [VERIFIED: probe]

## Security Domain

Required: `security_enforcement` is absent from `.planning/config.json`, so it is enabled.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | yes (inherited) | per-launch token, strict cookie, `secrets.compare_digest` (R89-P2); unchanged |
| V3 Session Management | yes | cookie `hv_console_token_<port>`, `HttpOnly; SameSite=Strict`; unchanged |
| V4 Access Control | yes | Host check, token, same-origin rule on POST (D90-01), shape-checked ids; no new role |
| V5 Input Validation | yes | route regexes before any read; control id must be a manifest control; approver Cc/Cf check (D90-03) |
| V6 Cryptography | no | no new crypto; digests are the existing sha256 |
| V7 Error handling and logging | yes | coded refusals only; access log writes a status number only (`:275-282`) |
| V10 Output encoding | yes | `pages.escape` for every value; strict CSP `default-src 'none'`; no JavaScript |
| V12 Files | yes | no file written on any inspection route (D90-11) |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Cross-site or cross-port form POST | Spoofing, Tampering | same-origin rule (D90-01) |
| Non-browser loopback service replays the cookie | Elevation of privilege | accepted (row below) |
| A store plant echoes text into a page | Information disclosure, XSS | `pages.escape`; fixed explanations; no detail field rendered |
| Path or id injection through a route | Tampering | regex full match before any store read |
| Header injection through the run id in `Location` or `Content-Disposition` | Tampering | re-validate the id against the run-id pattern before use |
| Oversized rendered value | Denial of service | the 4,096-byte display cap |
| Report served that does not re-resolve | Repudiation, Tampering | `claim_mismatches` before the download (D90-12) |
| Run relabelled as retained or authorized | Spoofing | the console never passes a retained set or a consumption record; label case asserted `fixture` |

### Candidate threat register inputs

Per CLAUDE.md every `mitigate` row must name an executable check, either an existing test or one a task **in the same plan** creates. All test names below are proposals from the table above; none exists in the tree yet, so each row must say which task creates it. Rows that cannot name one carry `accept`.

| Candidate | Category | Disposition | Enforcing check (to be created) |
|-----------|----------|-------------|--------------------------------|
| POST with no same-origin signal accepted | Spoofing / Tampering | mitigate | `test_a_post_needs_a_same_origin_signal` plus its in-memory disarm of the origin predicate |
| A non-browser loopback service that received the cookie replays it with the right Host and Origin; the same service can plant a duplicate cookie and lock the reviewer out (supersedes T-89-81) | Elevation of privilege / Denial of service | **accept** | Rationale: browsers scope cookies by host and path, not port (RFC 6265 section 8.5, as T-89-81 already says); the token is per launch and in memory only; the services run on the reviewer's own machine. Names what is mitigated: browser-mediated cross-origin POSTs by the same-origin test above, a second console clobbering the first by `test_two_consoles_on_different_ports_keep_separate_cookies` |
| Cookie parser mutants (`casefold`, `multi_header_join`) survive | Spoofing | mitigate | extended `test_exactly_one_exact_name_cookie_pair_counts` plus `test_the_cookie_parser_mutants_are_killed` |
| A route echoes or traverses a run or control id | Tampering | mitigate | `test_a_malformed_run_or_control_id_never_reaches_the_store`, `test_a_control_id_outside_the_manifest_is_refused` |
| A refusal view leaks a path, detail or traceback | Information disclosure | mitigate | `test_the_coded_view_echoes_nothing_from_the_store` over every plant |
| A record value reaches a page unescaped | Tampering (XSS) | mitigate | `test_every_new_renderer_escapes_its_values` (planted `<script>` through every view) and `test_the_escaping_is_load_bearing` extended to the views |
| The report is served although a claim does not resolve | Repudiation | mitigate | `test_a_claim_mismatch_refuses_only_the_report_download` and `test_the_claim_check_is_load_bearing` |
| An export or an inspection GET writes a file | Tampering | mitigate | `test_export_writes_no_file` (spy plus digest) and `test_no_inspection_get_changes_state`, each with an in-memory leg |
| The inspection path passes a retained set or a consumption record | Spoofing (relabelling) | mitigate | `test_console_inspection_passes_no_retained_set_and_no_consumption` plus the existing forbidden-reach sweep over the new module |
| A screen lacks the fixture-run label | Repudiation | mitigate | `test_every_inspection_screen_shows_the_fixture_label`; `test_a_non_fixture_run_label_is_refused` |
| An unsealed run served as results | Tampering | mitigate | `test_an_unsealed_run_shows_status_and_refuses_the_rest` |
| A start envelope run id forges a `Location` | Tampering | mitigate | `test_start_redirects_to_run_status_and_falls_back_to_the_result_page` (planted bad id falls back) |
| Resolved value floods the page | Denial of service | mitigate | `test_a_value_over_the_cap_is_truncated_with_a_note` |
| A new module or import widens the closure | Elevation of privilege | mitigate | `test_console_adapter_closure_is_confined`, `test_console_core_closure_matches_its_pin`, `test_console_adapter_extra_tops_pin_is_load_bearing`, `test_the_demo6_module_set_is_the_expected_one` |
| Approver spoofed with an invisible or bidi-control character | Spoofing / Repudiation | mitigate (gated on OQ-1) | `test_an_approver_with_a_control_or_format_character_is_refused` plus an in-memory leg |
| Two approvals race to a 500 | Denial of service | mitigate | `test_two_concurrent_approvals_give_approval_exists` (plant the file between the check and the create by monkeypatching `_write_once`) |
| Browser-side behavior (keyboard, contrast, real Origin and Sec-Fetch headers) | -- | `checkpoint:human-verify` at Phase 91; never agent-authored or auto-approved | not in this phase |

## Sources

### Primary (HIGH confidence, read in this session)
- `src/hayes_verify/demo6_console_server.py`, `demo6_console_pages.py`, `demo6_console.py`, `demo6_console_records.py` (full reads)
- `src/hayes_verify/run_service_store.py:1-980`, `run_service_chain.py:140-270,560-682`, `run_service_entry.py:1640-1770`, `run_service_request.py:62,308-352`
- `src/hayes_verify/demo5_read_model.py`, `demo5_report.py`, `demo5_labels.py`, `demo5_citations.py`, `demo5_semantics.py`
- `scripts/demo5_real_render.py:1-389`; `tests/demo5_report_support.py:1-94`
- `tests/test_demo6_console_boundary.py` (full), `tests/test_demo6_console_server.py:1-1147` (full read of structure), `tests/test_demo6_console_pages.py:160-350`, `tests/test_demo6_console_records.py:305-387`, `tests/test_demo1a_profile_boundaries.py:525-543,1515-1605`, `tests/suite_shards.json`, `tests/test_suite_shard_partition.py`
- `.planning/phases/89-server-preparation-screens/89-REVIEW.md`, `89-REVIEW-GAPS.md`, `89-06-PLAN.md` (T-89-81..89), `89-CHECKPOINT-PLAN-RULINGS.md`, `89-CHECKPOINT-CLOSE.md`, `89-RESEARCH.md` (format precedent), `.planning/research/v8.0/RESEARCH.md` sections 2, 4, 7
- Probes (this session, scratchpad, read-only on the repo): `measure.py` (closure tops), `probe1.py` (real runs, sizes), `probe2.py` (plants, citations, unsealed shape, listing), `probe3.py` (run id derivation and ledger record) [VERIFIED: probe]

### Secondary (MEDIUM confidence)
- MDN, Sec-Fetch-Site: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Sec-Fetch-Site (values, forbidden header name, trustworthy-URLs-only, Baseline widely available since March 2023)
- MDN, Host: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Host (port optional, default implied)

### Tertiary (LOW confidence)
- The claim that loopback `http://127.0.0.1` counts as potentially trustworthy for `Sec-Fetch-Site` is the Secure Contexts spec's, relayed by the fetch tool, not stated on the MDN page. Real-browser confirmation belongs to the Phase 91 checkpoint.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH. Stdlib only; closure tops measured.
- Architecture: MEDIUM. The module split is a recommendation; the call order and the plants are verified.
- Pitfalls: HIGH. Each was found by reading the test or source that would trip, and the plant outcomes were run.

**Research date:** 2026-12-17
**Valid until:** about 30 days, or until Phase 90 plans commit; the pin figures (71, 1904, 10308) move with every plan.

## Project Constraints (from CLAUDE.md)

- **Threat models:** every STRIDE row's Mitigation Plan names the executable check (test function name, schema constraint, or runnable command) or carries `accept` with a rationale. A gate the plan describes must be created by a task in that same plan. A `checkpoint:human-verify` is valid only for judgements no test can settle, is never agent-authored and never auto-approvable. The plan-checker reports a `mitigate` row with no named check, and checks that named tests exist or are created in the plan.
- **Interpreter binding:** always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). The guard hook denies violations. When a workflow step emits `python -m ...`, substitute the venv path.
- **Protected worktree:** never `git clean`, `git reset`, `git stash`, `git checkout --`; never `ruff check --fix` or repo-wide `ruff check src tests`; lint only files the task edits (T-1-11). Never pass `--basetemp`.
- **Scope:** no live run, live evidence acquisition, result persistence, GitHub App use against a target, workflow dispatch, push, merge or binding activation. Every success criterion must be checkable by fixture test, code inspection or written record. Every run in this phase evaluates the fixture corpus. The v4.1 and v6.7 one-run amendments are consumed or expired and not extended by Phase 90.
- **Critical anti-patterns:** substitute the venv interpreter for any workflow-emitted `python`; scope the code-review file list explicitly (the commit-message fallback returns vendored history); use absolute paths in verification commands because `cd` persists across calls.
- **Memory-derived project rules that bear on planning (not in CLAUDE.md):** RED must fail by `AssertionError`, not `ImportError`; a plan's own pre-registered figures are never edited to fit a measurement; a new `.py` under `.planning/` breaks the lint gate; shard-6 counts move by the measured delta only; executors must be told the forbidden git verbs and the hand-revert path; threat audits must exclude the threat block when scanning plan text; the plan-checker samples threat rows, so demand a scripted every-row audit.

## RESEARCH COMPLETE
